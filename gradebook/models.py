from dataclasses import dataclass, field
from .errors import ScoreRangeError

@dataclass
class TraineeRecord:
    name: str
    score: int
    tags: list[str] = field(default_factory=list)
    grade: str = field(init=False)

    def __post_init__(self):

        if not 0<=self.score<=100:
            raise ScoreRangeError(self.score)

        if self.score >= 90:
            self.grade = 'A'
        elif self.score >= 80:
            self.grade = 'B'
        elif self.score >= 70:
            self.grade = 'C'
        elif self.score >= 60:
            self.grade = 'D'
        else:
            self.grade = 'F'

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "score": self.score,
            "tags": self.tags,
            "grade": self.grade
        }

    @classmethod
    def from_dict(cls, data: dict) -> "TraineeRecord":
        return cls(
            name=data["name"],
            score=data["score"],
            tags=data.get("tags", [])
        )

# trainee = TraineeRecord("Test User", -50, ['python'])
# print(trainee)
# trainee = TraineeRecord("Test User", 85, ['python'])
# print(trainee)

# trainee1 = TraineeRecord("Alice", 85)
# trainee2 = TraineeRecord("Bob", 90)

# trainee1.tags.append("python")

# print(trainee1.tags)
# print(trainee2.tags)