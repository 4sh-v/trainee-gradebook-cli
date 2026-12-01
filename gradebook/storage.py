import json
import logging
from pathlib import Path

from .models import TraineeRecord


def save(records: list[TraineeRecord], path: str) -> None:

    file_path = Path(path)

    data = [record.to_dict() for record in records]

    with file_path.open('w') as file:
        json.dump(data, file, indent=4)

    logging.info("Saved %d trainee records", len(records))


def load(path: str) -> list[TraineeRecord]:

    file_path = Path(path)

    with file_path.open('r') as file:
        data = json.load(file)

    records = [TraineeRecord.from_dict(item) for item in data]

    logging.info("Loaded %d trainee records", len(records))

    return records
