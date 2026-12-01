# Trainee Gradebook CLI

A Python command-line application for managing trainee records, validating scores, calculating grades, generating reports, and saving gradebook data.

## Features

- Load trainee records from a CSV-style text file.
- Add individual trainee records with score validation.
- List records in descending order of scores.
- Filter records to show passing trainees.
- Generate gradebook statistics and grade distributions.
- Fetch supplementary trainee information from a public API.
- Save and restore gradebook state using JSON.
- Handle malformed records and API failures gracefully.

## Project Structure

```text
cli-task/
├── gradebook/
│   ├── __init__.py
│   ├── models.py
│   ├── errors.py
│   ├── parsing.py
│   ├── reports.py
│   ├── storage.py
│   └── services.py
├── tests/
│   └── test_gradebook.py
├── cli.py
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.13+
- pip

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd cli-task
```

Create and activate a virtual environment:

```bash
python3 -m venv .env
source .env/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Input File Format

The input file contains one trainee per line, using the following format:

```text
Alice,85
Bob,92
Charlie,76
David,58
```

Each record contains a trainee name and score separated by a comma.

## Usage

Display available commands:

```bash
python3 cli.py --help
```

Load records from a file:

```bash
python3 cli.py load trainees.txt
```

Add a trainee:

```bash
python3 cli.py add Eve 88
```

List all trainees:

```bash
python3 cli.py list
```

List passing trainees only:

```bash
python3 cli.py list --passing
```

Generate a gradebook report:

```bash
python3 cli.py report
```

Fetch supplementary trainee information:

```bash
python3 cli.py fetch 3
```

Save gradebook state:

```bash
python3 cli.py save
```

Restore previously saved state:

```bash
python3 cli.py load-state
```

## Grade Classification

| Score | Grade |
|---|---|
| 90–100 | A |
| 80–89 | B |
| 70–79 | C |
| 60–69 | D |
| 0–59 | F |

Scores outside the range of 0–100 are rejected.

## Testing and Quality Checks

Run the test suite:

```bash
python3 -m pytest
```

Run tests with coverage:

```bash
python3 -m pytest --cov=gradebook --cov-report=term-missing
```

Run static type checking:

```bash
python3 -m mypy gradebook/ cli.py
```

## Technologies

- Python
- argparse
- dataclasses
- pathlib
- JSON
- Requests
- pytest
- pytest-cov
- mypy

## Project Objective

This project was developed as part of the Day-15 assignment in Sprint-1. It applies Python fundamentals, object-oriented programming, exception handling, file handling, API integration, testing, and Git workflow practices.