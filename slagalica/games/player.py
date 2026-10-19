from dataclasses import dataclass, field
from enum import Enum
from ..geometry import BoxPos
from cv2.typing import MatLike
from ..utils.util import is_mostly_white

class PlayerColor(Enum):
    COLOR_RED = 1
    COLOR_BLUE = 2

@dataclass
class Host:
    name: str | None = None
    name_box = BoxPos(min_x=156,max_x=694,min_y=362,max_y=420)
    detect_box = BoxPos(min_y=425, max_y=430, min_x=155, max_x=700)

    def can_read_name(self, img: MatLike) -> bool:
        return is_mostly_white(self.detect_box.crop(img))

    def name_box_frame(self, img: MatLike) -> MatLike: 
        return self.name_box.crop(img)

@dataclass
class Player:
    color: PlayerColor 
    name: str | None = None
    name_box = BoxPos(min_y=100, max_y=100, min_x=100, max_x=100)
    detect_box = BoxPos(min_y=100, max_y=100, min_x=100, max_x=100)
    won_rounds: list[str] = field(default_factory=list)
    score: int = 0

    def can_read_name(self, img: MatLike) -> bool:
        return False

    def name_box_frame(self, img: MatLike) -> MatLike: 
        return self.name_box.crop(img)