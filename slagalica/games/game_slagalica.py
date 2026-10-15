import re, cv2 as cv, numpy as np
from cv2.typing import MatLike
from ..geometry import BoxPos
from ..ocr.reader import ImageReader
from .score import Score

class GameSlagalica():
    def __init__(self, image_reader: ImageReader):
        self.score = self.score = Score(
            blue_score_box=BoxPos(min_x=280, max_x=380, min_y=220, max_y=260),
            red_score_box=BoxPos(min_x=474, max_x=572, min_y=220, max_y=260),
            image_reader=image_reader
        )
        self.current_round = 0
        self.blue_player_answer: str | None = None
        self.red_player_answer: str | None = None
        self.host_answer: str | None = None
        self.player_answer_box = BoxPos(min_x=64, max_x=790, min_y=340, max_y=374)
        self.host_answer_box = BoxPos(min_x=64, max_x=790, min_y=390, max_y=424)
           
    def detect_board(self, img: MatLike) -> bool:
        if not self.score.check_presence(img):
            return False

        return True