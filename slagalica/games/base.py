from dataclasses import dataclass, field
from typing import Protocol, Any
from cv2.typing import MatLike
from .player import PlayerColor
from ..geometry import BoxPos

class GameInterface(Protocol):
    def detect_board(self, img: MatLike) -> (bool): ...
    def score_boxes(self) -> tuple[BoxPos, BoxPos]: ...
    def is_round_end_frame(self, img: MatLike) -> bool: ...
    def read_from_frame(self, img: MatLike): ...
    def serialize(self) -> dict[str, Any]: ...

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

    def finished(self) -> bool:
        return (
            self.end_ms is not None
            and self.end_score is not None
            and self.winner is not None
        )

    def started(self) -> bool:
        return self.start_ms is not None and self.start_score is not None

    def start(self, start_ms: float, start_score: tuple[int, int]):
        if self.started(): return;
        self.start_ms = start_ms
        self.start_score = start_score 

    def finish(self, winner: PlayerColor | None, end_score: tuple[int, int], end_ms: float, game_data: Any):
        self.winner = winner
        self.end_ms = end_ms
        self.end_score = end_score
        self.game_data = game_data

@dataclass(kw_only=True)
class BaseGame(GameInterface):
    name: str = field(default="", init=False)
    max_rounds: int = 2
    _round_id: int = 0
    _rounds: list[Round] = field(default_factory=list[Round])

    def __post_init__(self):
        for _ in range(self.max_rounds): self._rounds.append(Round())
        print(self.name, len(self._rounds), self.max_rounds)

    def round(self) -> Round: 
        return self._rounds[self._round_id]

    def ended(self) -> bool: 
        return all(r.finished() for r in self._rounds)

    def advance_round(self):
        if self._round_id + 1 >= len(self._rounds): return
        self._round_id +=  1

    def collect(self) -> dict[str, dict[str, Any]]:
        return {
            f"round_{i}": r.serialize()
            for i, r in enumerate(self._rounds, start=1)
        }