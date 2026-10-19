import cv2 as cv, numpy as np
from cv2.typing import MatLike
from ..geometry import BoxPos 
from ..ocr.reader import ImageReader
from .score import Score 
from dataclasses import dataclass, field
from .base import BaseGame

@dataclass(kw_only=True)
class GameSkocko(BaseGame):
    image_reader: ImageReader
    name = "Skočko"
    score: Score = field(init=False)
    answer_box = BoxPos(min_x=198, max_x=656, min_y=400, max_y=440)

    def __post_init__(self):
        self.score = Score(
            blue_score_box=BoxPos(min_x=670, max_x=768, min_y=230, max_y=270),
            red_score_box=BoxPos(min_x=670, max_x=768, min_y=284, max_y=324),
            image_reader=self.image_reader,
        )

    def detect_board(self, img: MatLike) -> bool:
        if not self.score.check_presence(img):
            return False

        return True