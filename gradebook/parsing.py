from .models import TraineeRecord
from .errors import RecordFormatError, ScoreRangeError
from pathlib import Path
import logging

# temp_path = "trainee.txt"

def parse_line(raw: str) -> TraineeRecord:

    try:
        data = raw.strip().split(',')

        name = data[0].strip()
        score = int(data[1].strip())

        return TraineeRecord(name, score)
    
    except (IndexError,ValueError) as e:
        raise RecordFormatError("Invalid Trainee record format") from e

def load_file(path:str) -> list[TraineeRecord]:
    
    file_path = Path(path)
    with file_path.open('r') as file:
        content = file.read().splitlines()
        # print(content)

        trainees: list[TraineeRecord] = []

        for line_number, data in enumerate(content, start=1):
            try:
                obj = parse_line(data)
                trainees.append(obj)

            except (RecordFormatError,ScoreRangeError) as e:
                logging.warning("Skipping malformed line %d: %s", line_number, e)
                continue

        return trainees
    

# trainee = parse_line("   Sung Jinwoo,99    ")
# print(trainee)

# trainee = parse_line("   Sung Jinwoo")
# print(trainee)

# trainee = parse_line("   Sung Jinwoo","abc")
# print(trainee)

# t = load_file(temp_path)
# print(t)
