from dataclasses import dataclass, field
from typing import Protocol
from cv2.typing import MatLike
from player import PlayerColor

class GameInterface(Protocol):
    def is_board_present(self, img: MatLike) -> bool: ...

@dataclass()
class GameState():
    name: str
    classname: type[GameInterface]
    winner_round_1: PlayerColor | None = None
    winner_round_2: PlayerColor | None = None
    current_round: int = 0
    final_score: dict[str, int] = field(default_factory=lambda:{
        "blue": 0, 
        "red": 0,
    })