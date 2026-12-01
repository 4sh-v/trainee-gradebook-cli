from pathlib import Path
from unittest.mock import Mock, patch
import pytest
import requests
from gradebook.errors import RecordFormatError, ScoreRangeError
from gradebook.models import TraineeRecord
from gradebook.parsing import parse_line,load_file
from gradebook.services import fetch
from gradebook.storage import load, save
from gradebook.reports import list_records,summarise


#Parsing tests

def test_parse_valid_record() -> None:
    record = parse_line("Alice,85")

    assert record.name == "Alice"
    assert record.score == 85
    assert record.grade == "B"


@pytest.mark.parametrize(
    "raw",
    [
        "Alice",
        "Alice,abc",
        "Alice,150",
    ],
)
def test_parse_invalid_record(raw: str) -> None:
    with pytest.raises((RecordFormatError, ValueError, ScoreRangeError)):
        parse_line(raw)


#Model tests

@pytest.mark.parametrize(
    ("score", "expected_grade"),
    [
        (100, "A"),
        (90, "A"),
        (89, "B"),
        (80, "B"),
        (79, "C"),
        (70, "C"),
        (69, "D"),
        (60, "D"),
        (59, "F"),
        (0, "F"),
    ],
)
def test_grade_boundaries(score: int, expected_grade: str) -> None:
    record = TraineeRecord("Alice", score)

    assert record.grade == expected_grade


#Storage tests

def test_save_load_round_trip(tmp_path: Path) -> None:
    records = [
        TraineeRecord("Alice", 85),
        TraineeRecord("Bob", 92, tags=["Python"]),
    ]

    file_path = tmp_path / "gradebook.json"

    save(records, str(file_path))
    loaded_records = load(str(file_path))

    assert loaded_records == records


#Service tests

@patch("gradebook.services.requests.get")
def test_fetch_success(mock_get: Mock) -> None:
    mock_response = Mock()
    mock_response.json.return_value = {"id": 3, "name": "Alice"}
    mock_get.return_value = mock_response

    result = fetch(3)

    assert result == {"id": 3, "name": "Alice"}
    mock_get.assert_called_once()


@patch("gradebook.services.requests.get")
def test_fetch_timeout(mock_get: Mock) -> None:
    mock_get.side_effect = requests.exceptions.Timeout

    result = fetch(3)

    assert result is None
    mock_get.assert_called_once()


@patch("gradebook.services.requests.get")
def test_fetch_connection_error(mock_get: Mock) -> None:
    mock_get.side_effect = requests.exceptions.ConnectionError

    result = fetch(3)

    assert result is None
    mock_get.assert_called_once()

@patch("gradebook.services.requests.get")
def test_fetch_http_error(mock_get: Mock) -> None:
    mock_response = Mock()
    mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError
    mock_get.return_value = mock_response

    result = fetch(3)

    assert result is None
    mock_get.assert_called_once()

@patch("gradebook.services.requests.get")
def test_fetch_request_exception(mock_get: Mock) -> None:
    mock_get.side_effect = requests.exceptions.RequestException

    result = fetch(3)

    assert result is None
    mock_get.assert_called_once()

#Loadfile tests

def test_load_file_valid_records(tmp_path: Path) -> None:
    file_path = tmp_path / "trainees.txt"
    file_path.write_text(
        "Alice,85\nBob,92\nCharlie,67\n",
        encoding="utf-8",
    )

    records = load_file(str(file_path))

    assert len(records) == 3
    assert records[0].name == "Alice"
    assert records[1].score == 92


def test_load_file_skips_malformed_records(tmp_path: Path) -> None:
    file_path = tmp_path / "trainees.txt"
    file_path.write_text(
        "Alice,85\nInvalidRecord\nBob,150\nCharlie,67\n",
        encoding="utf-8",
    )

    records = load_file(str(file_path))

    assert len(records) == 2
    assert [record.name for record in records] == [
        "Alice",
        "Charlie",
    ]

#Report tests

def test_list_records_sorted() -> None:
    records = [
        TraineeRecord("Alice", 85),
        TraineeRecord("Bob", 45),
        TraineeRecord("Charlie", 92),
    ]

    result = list_records(records)

    assert [record.name for record in result] == [
        "Charlie",
        "Alice",
        "Bob",
    ]


def test_list_records_passing_only() -> None:
    records = [
        TraineeRecord("Alice", 85),
        TraineeRecord("Bob", 45),
        TraineeRecord("Charlie", 92),
    ]

    result = list_records(records, passing_only=True)

    assert [record.name for record in result] == [
        "Charlie",
        "Alice",
    ]


def test_summarise_records() -> None:
    records = [
        TraineeRecord("Alice", 85),
        TraineeRecord("Bob", 45),
        TraineeRecord("Charlie", 95),
    ]

    result = summarise(records)

    assert result == {
        "count": 3,
        "mean": 75.0,
        "min": 45,
        "max": 95,
        "grade_distribution": {
            "B": 1,
            "F": 1,
            "A": 1,
        },
    }


def test_summarise_empty_records() -> None:
    result = summarise([])

    assert result == {
        "count": 0,
        "mean": 0,
        "min": None,
        "max": None,
        "grade_distribution": {},
    }
