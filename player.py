from dataclasses import dataclass, field
from enum import Enum

class PlayerColor(Enum):
    COLOR_RED = 1
    COLOR_BLUE = 2

@dataclass
class Player:
   name: str 
   color: PlayerColor
   won_rounds: list[str] = field(default_factory=list)
   score: int = 0