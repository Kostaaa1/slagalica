from cv2.typing import MatLike
from ..geometry import BoxPos
from ..ocr.reader import ImageReader
from dataclasses import dataclass
from .base import BaseGame
from typing import Any

@dataclass
class WordBox:
    box: BoxPos
    word: str | None = None

@dataclass(kw_only=True)
class GameSpojnice(BaseGame):
    imreader: ImageReader
    answer_box = BoxPos(min_x=198, max_x=656, min_y=400, max_y=440)
    blue_score_box = BoxPos(min_x=100, max_x=180, min_y=40, max_y=75)
    red_score_box = BoxPos(min_x=672, max_x=752, min_y=40, max_y=75)
    description_box = BoxPos(min_x=200, max_x=650, min_y=35, max_y=76)
    left_column_boxes = [
        BoxPos(min_x=101, max_x=401, min_y=91,  max_y=120),
        BoxPos(min_x=101, max_x=401, min_y=124, max_y=154),
        BoxPos(min_x=101, max_x=401, min_y=158, max_y=190),
        BoxPos(min_x=101, max_x=401, min_y=194, max_y=224),
        BoxPos(min_x=101, max_x=401, min_y=227, max_y=258),
        BoxPos(min_x=101, max_x=401, min_y=262, max_y=292),
        BoxPos(min_x=101, max_x=401, min_y=298, max_y=328),
        BoxPos(min_x=101, max_x=401, min_y=332, max_y=362),
        BoxPos(min_x=101, max_x=401, min_y=367, max_y=397),
        BoxPos(min_x=101, max_x=401, min_y=401, max_y=430),
    ]
    right_column_boxes = [
        BoxPos(min_x=452, max_x=750, min_y=91,  max_y=120),
        BoxPos(min_x=452, max_x=750, min_y=124, max_y=154),
        BoxPos(min_x=452, max_x=750, min_y=158, max_y=190),
        BoxPos(min_x=452, max_x=750, min_y=194, max_y=224),
        BoxPos(min_x=452, max_x=750, min_y=227, max_y=258),
        BoxPos(min_x=452, max_x=750, min_y=262, max_y=292),
        BoxPos(min_x=452, max_x=750, min_y=298, max_y=328),
        BoxPos(min_x=452, max_x=750, min_y=332, max_y=362),
        BoxPos(min_x=452, max_x=750, min_y=367, max_y=397),
        BoxPos(min_x=452, max_x=750, min_y=401, max_y=430),
    ] 
    name = "Spojnice"

    def score_boxes(self):
        return self.blue_score_box, self.red_score_box

    def detect_board(self, img: MatLike) -> bool:
        return True

    def is_round_end_frame(self, img: MatLike) -> bool:
        return False

    def read_from_frame(self, img: MatLike):
        return

    def serialize(self) -> dict[str, Any]:
        return {}
