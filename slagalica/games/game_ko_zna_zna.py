import re, cv2 as cv, numpy as np
from ..geometry import BoxPos
from ..ocr.reader import ImageReader
from .score import Score
from cv2.typing import MatLike
from dataclasses import dataclass, field
from .base import BaseGame
from typing import Any

@dataclass(kw_only=True)
class GameKoZnaZna(BaseGame):
    imreader: ImageReader
    score: Score = field(init=False)
    answer_box = BoxPos(min_x=280, max_x=380, min_y=220, max_y=262)
    blue_box=BoxPos(min_x=280, max_x=380, min_y=220, max_y=262)
    red_box=BoxPos(min_x=474, max_x=572, min_y=220, max_y=262)
    name = "Ko zna zna"
        
    def detect_board(self, img: MatLike) -> bool:
        return True

    def score_boxes(self):
        return self.blue_box, self.red_box

    def round_ended(self, img: MatLike) -> bool:
        return False

    def extract(self, img: MatLike):
        return

    def serialize(self) -> dict[str, Any]:
        return {}