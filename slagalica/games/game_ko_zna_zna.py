import re, cv2 as cv, numpy as np
from ..geometry import BoxPos
from ..ocr.reader import ImageReader
from .score import Score
from cv2.typing import MatLike
from dataclasses import dataclass, field
from .base import BaseGame

@dataclass(kw_only=True)
class GameKoZnaZna(BaseGame):
    imreader: ImageReader
    score: Score = field(init=False)
    answer_box = BoxPos(min_x=280, max_x=380, min_y=220, max_y=262)
    blue_score_box=BoxPos(min_x=280, max_x=380, min_y=220, max_y=262)
    red_score_box=BoxPos(min_x=474, max_x=572, min_y=220, max_y=262)
        
    def detect_board(self, img: MatLike) -> bool:
        if not self.score.check_presence(img):
            return False
        return True

    def score_boxes(self):
        return self.blue_score_box, self.red_score_box