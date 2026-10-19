from dataclasses import dataclass
from typing import Protocol
from cv2.typing import MatLike
from .player import PlayerColor
from ..geometry import BoxPos

class GameInterface(Protocol):
    def detect_board(self, img: MatLike) -> bool: ...
    def score_boxes(self) -> tuple[BoxPos, BoxPos]: ...
    def round_ended(self, img: MatLike) -> bool: ...

@dataclass()
class BaseGame(GameInterface, Protocol):
    name: str | None = None
    winner_round_1: PlayerColor | None = None
    winner_round_2: PlayerColor | None = None
    current_round: int = 0
    round_1_end_ms: int | None = None
    round_1_start_ms: int | None = None
    round_2_start_ms: int | None = None
    round_2_end_ms: int | None = None
    end_score: tuple[int, int] | None = None

    def end_round(self, winner: int, time_ms: int):
        return