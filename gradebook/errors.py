class GradebookError(Exception):
    """
    Base exception
    """

class RecordFormatError(GradebookError):
    pass

class ScoreRangeError(GradebookError):
    
    def __init__(self, payload:int):
        self.payload = payload
        super().__init__(f"Score must be between 0-100, got {payload}")

# temp = ScoreRangeError(110)
# print(temp)