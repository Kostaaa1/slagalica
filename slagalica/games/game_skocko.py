import cv2 as cv, numpy as np
from cv2.typing import MatLike
from ..geometry import BoxPos 
from ..ocr.reader import ImageReader
from .score import Score 
from dataclasses import dataclass, field
from .base import BaseGame
from typing import Any

@dataclass(kw_only=True)
class GameSkocko(BaseGame):
    imreader: ImageReader
    answer_box = BoxPos(min_x=198, max_x=656, min_y=400, max_y=440)
    blue_score_box=BoxPos(min_x=670, max_x=768, min_y=230, max_y=270)
    red_score_box=BoxPos(min_x=670, max_x=768, min_y=284, max_y=324)
    name = "Skočko"

    def detect_board(self, img: MatLike) -> bool:
        return True

    def score_boxes(self):
        return self.blue_score_box, self.red_score_box

    def is_round_end_frame(self, img: MatLike) -> bool:
        return False

    def read_from_frame(self, img: MatLike):
        return

    def serialize(self) -> dict[str, Any]:
        return {}

