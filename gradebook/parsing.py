from models import TraineeRecord
from errors import RecordFormatError, ScoreRangeError

def parse_line(raw:str)->TraineeRecord:
    try:
        data = raw.strip().split(',')

        name = data[0].strip()
        score = int(data[1].strip())

        return TraineeRecord(name, score)
    
    except (IndexError,ValueError) as e:
        raise RecordFormatError("Invalid Trainee record format") from e
    

# trainee = parse_line("   Sung Jinwoo,99    ")
# print(trainee)

# trainee = parse_line("   Sung Jinwoo")
# print(trainee)

# trainee = parse_line("   Sung Jinwoo","abc")
# print(trainee)

    

