import numpy as np
from cv2.typing import MatLike
from ..geometry import BoxPos
from ..ocr.reader import ImageReader
from .score import Score
from dataclasses import dataclass, field
from .base import BaseGame
from typing import Any

@dataclass(kw_only=True)
class GameAsocijacije(BaseGame):
    imreader: ImageReader
    name = "Asocijacije"
    col1_answer_box = BoxPos(min_x=245, max_x=418, min_y=194, max_y=216)
    col2_answer_box = BoxPos(min_x=435, max_x=610, min_y=194, max_y=216)
    col3_answer_box = BoxPos(min_x=244, max_x=418, min_y=265, max_y=290)
    col4_answer_box = BoxPos(min_x=435, max_x=610, min_y=266, max_y=290)
    answer_box = BoxPos(min_x=281, max_x=574, min_y=230, max_y=255)
    blue_score_box=BoxPos(min_x=327, max_x=411, min_y=46, max_y=81)
    red_score_box=BoxPos(min_x=443, max_x=528, min_y=46, max_y=81)
    name = "Asocijacije"

    def detect_board(self, img: MatLike) -> bool:
        return True

    def score_boxes(self):
        return self.blue_score_box, self.red_score_box

    def is_game_end_frame(self, img: MatLike) -> bool:
        return False

    def read_from_frame(self, img: MatLike):
        return

    def serialize(self) -> dict[str, Any]:
        return {}