from dataclasses import dataclass, field

@dataclass
class TraineeRecord:
    name: str
    score: int
    tags: list[str] = field(default_factory=list)
    grade: str = field(init=False)

    def __post_init__(self):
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

# trainee = TraineeRecord("Test User", 90, ['python'])
# print(trainee)