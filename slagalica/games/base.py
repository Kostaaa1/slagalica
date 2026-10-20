from dataclasses import dataclass, field
from typing import Protocol, Any
from cv2.typing import MatLike
from .player import PlayerColor
from ..geometry import BoxPos

class GameInterface(Protocol):
    def detect_board(self, img: MatLike) -> bool: ...
    def score_boxes(self) -> tuple[BoxPos, BoxPos]: ...
    def round_ended(self, img: MatLike) -> bool: ...
    def extract(self, img: MatLike): ...
    def serialize(self) -> dict[str, Any]: ...

@dataclass
class Round():
    start_ms: float | None = None
    end_ms: float | None = None
    winner: PlayerColor | None = None
    end_score: tuple[int, int] | None = None
    start_score: tuple[int, int] | None = None
    game_data: Any | None = None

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

    def start(self, pos_ms: float, blue_score: int, red_score: int):
        self.start_ms = pos_ms
        self.start_score = (blue_score, red_score)

    def finish(self, winner: PlayerColor, end_score: tuple[int, int], end_ms: float, game_data: Any):
        self.end_ms = end_ms
        self.winner = winner
        self.end_score = end_score
        self.game_data = game_data

@dataclass()
class BaseGame(GameInterface, Protocol):
    current_round: Round = field(init=False)
    _round_1: Round = field(default_factory=Round, init=False)
    _round_2: Round = field(default_factory=Round, init=False)

    def __post_init__(self):
        self.current_round: Round = self._round_1

    def ended(self) -> bool: 
        return (
            self._round_1.winner is not None
            and self._round_2.winner is not None
        )

    def next_round(self):
        if self.current_round is self._round_1:
            self.current_round = self._round_2

    def collect(self) -> dict[str, dict[str, Any]]:
        return {
            "round_1": self._round_1.serialize(),
            "round_2": self._round_2.serialize(),
        }