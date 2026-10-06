class Round:
    def __init__(self):
        self.started_at_msec: int | None = None
        self.ended_at_msec: int | None = None
        self.winner: str | None = None
        self.data: str | None = None
        self.clues: list = list()
        # self.blue_score: int | None = None
        # self.red_score: int | None = None

    def is_complete(self) -> bool:
        return False

