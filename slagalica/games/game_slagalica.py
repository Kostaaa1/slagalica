import re, cv2 as cv, numpy as np
from cv2.typing import MatLike
from ..geometry import BoxPos
from ..ocr.reader import ImageReader
from .score import Score
from dataclasses import dataclass, field
from .base import BaseGame, GameInterface, PlayerColor

@dataclass(kw_only=True)
class GameSlagalica(BaseGame):
    imreader: ImageReader
    player_answer_box = BoxPos(min_x=64, max_x=790, min_y=340, max_y=374)
    host_answer_box = BoxPos(min_x=64, max_x=790, min_y=390, max_y=424)
    blue_box = BoxPos(min_x=280, max_x=380, min_y=220, max_y=260)
    red_box = BoxPos(min_x=474, max_x=572, min_y=220, max_y=260)

    def __post_init__(self):
        self.name = "Slagalica"

    def score_boxes(self):
        return self.blue_box, self.red_box

    def detect_board(self, img: MatLike) -> bool:
        return True

    def player_box_share(self, img: MatLike):
        hsv = cv.cvtColor(self.player_answer_box.crop(img), cv.COLOR_BGR2HSV)
        blue_mask = cv.inRange(hsv, np.array([114, 233, 114]), np.array([115, 237, 116]))
        return cv.countNonZero(blue_mask) / blue_mask.size

    def host_box_share(self, img: MatLike):
        hsv = cv.cvtColor(self.host_answer_box.crop(img), cv.COLOR_BGR2HSV)
        blue_mask = cv.inRange(hsv, np.array([114, 233, 114]), np.array([115, 237, 116]))
        return cv.countNonZero(blue_mask) / blue_mask.size

    def round_ended(self, img: MatLike) -> bool:
        hsv = cv.cvtColor(self.player_answer_box.crop(img), cv.COLOR_BGR2HSV)
        blue_mask = cv.inRange(hsv, np.array([114, 233, 114]), np.array([115, 237, 116]))
        share = cv.countNonZero(blue_mask) / blue_mask.size

        if share == 0.0:
            player_answer = self.imreader.read_line(self.player_answer_box.crop(img))
            print("player answer", player_answer)
            if player_answer:
                share = self.host_box_share(img)
                print(share)

        return False