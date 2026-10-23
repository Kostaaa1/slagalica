from dataclasses import dataclass, field
from typing import Protocol, Any
from cv2.typing import MatLike
from .player import PlayerColor
from ..geometry import BoxPos

class GameInterface(Protocol):
    def detect_board(self, img: MatLike) -> (bool): ...
    def score_boxes(self) -> tuple[BoxPos, BoxPos]: ...
    def round_ended(self, img: MatLike) -> bool: ...
    def extract(self, img: MatLike): ...
    def serialize(self) -> dict[str, Any]: ...
    def is_board_cleared(self, img: MatLike) -> bool: ...

@dataclass
class Round():
    start_ms: float | None = None
    end_ms: float | None = None
    winner: PlayerColor | None = None
    game_data: Any | None = None
    # answers the question who won the round
    start_score: tuple[int, int] | None = None
    end_score: tuple[int, int] | None = None

    def serialize(self) -> dict[str, Any]:
        print(self)
        if (
            self.start_ms is None
            or self.end_ms is None
            or self.winner is None
            or self.end_score is None
            or self.start_score is None
            or self.game_data is None
        ):
            raise ValueError("Cannot serialize an incomplete round")

        return {
            "start_ms": self.start_ms,
            "end_ms": self.end_ms,
            "winner": self.winner.name if self.winner else None,
            "blue_score": self.end_score[0],
            "end_score": list(self.end_score) if self.end_score else None,
            "start_score": list(self.start_score) if self.start_score else None,
            "game_data": self.game_data,
        }

    def start(self, pos_ms: float, start_score: tuple[int, int]):
        self.start_ms = pos_ms
        self.start_score = start_score 

    def finish(self, winner: PlayerColor, end_score: tuple[int, int], end_ms: float, game_data: Any):
        self.end_ms = end_ms
        self.winner = winner
        self.end_score = end_score
        self.game_data = game_data

@dataclass(kw_only=True)
class BaseGame(GameInterface):
    name: str = field(default="", init=False)
    _current_round_id: int = 0
    _rounds: list[Round] = field(default_factory=lambda: [
        Round(),
        Round(),
    ])

    def current_round(self) -> Round: 
        return self._rounds[self._current_round_id]

    def ended(self) -> bool: 
        return all(r.winner is not None for r in self._rounds)

    def advance_round(self):
        # if self._current_round_id is None:
        #     self._current_round_id = 0
        # elif self._current_round_id is 0:
        #     self._current_round_id = 1
        # else:
            # raise ValueError("Valueerror: shouldn't reach the point")

        if self._current_round_id is 0:
            self._current_round_id = 1
        else: 
            raise ValueError("Valueerror: shouldn't reach the point")

    def collect(self) -> dict[str, dict[str, Any]]:
        return {
            f"round_{i}": r.serialize()
            for i, r in enumerate(self._rounds, start=1)
        }