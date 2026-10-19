import re, cv2 as cv, numpy as np
from cv2.typing import MatLike
from ..geometry import BoxPos
from ..ocr.reader import ImageReader
from .score import Score
from dataclasses import dataclass, field
from .base import BaseGame, GameInterface, PlayerColor

@dataclass(kw_only=True)
class GameSlagalica(BaseGame):
    image_reader: ImageReader
    name = "Slagalica"
    score: Score = field(init=False)
    player_answer_box = BoxPos(min_x=64, max_x=790, min_y=340, max_y=374)
    host_answer_box = BoxPos(min_x=64, max_x=790, min_y=390, max_y=424)
    blue_score_box=BoxPos(min_x=280, max_x=380, min_y=220, max_y=260),
    red_score_box=BoxPos(min_x=474, max_x=572, min_y=220, max_y=260),

    def __post_init__(self):
        self.score = Score(
            blue_score_box=BoxPos(min_x=280, max_x=380, min_y=220, max_y=260),
            red_score_box=BoxPos(min_x=474, max_x=572, min_y=220, max_y=260),
            image_reader=self.image_reader
        )

    def detect_board(self, img: MatLike) -> bool:
        if not self.score.check_presence(img):
            return False

        return True

    def init(self, img: MatLike):
        blue, red = self.score.read(img)