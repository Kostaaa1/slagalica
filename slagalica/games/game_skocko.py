import cv2 as cv
from cv2.typing import MatLike
from ..geometry import BoxPos 
from ..ocr.reader import ImageReader
from dataclasses import dataclass
from .base import BaseGame
from typing import Any
from ..games.vars import BLUE_SKOCKO_HSV_RANGE

@dataclass(kw_only=True)
class GameSkocko(BaseGame):
    imreader: ImageReader
    answer_box = BoxPos(min_x=198, max_x=656, min_y=400, max_y=440)
    blue_score_box=BoxPos(min_x=670, max_x=768, min_y=230, max_y=270)
    red_score_box=BoxPos(min_x=670, max_x=768, min_y=284, max_y=324)
    name = "Skočko"
    answer = [
       BoxPos(min_x=97, max_x=137, min_y=403, max_y=433),
    ]

    def detect_board(self, img: MatLike) -> bool:
        return True

    def score_boxes(self):
        return self.blue_score_box, self.red_score_box

    def is_round_end_frame(self, img: MatLike) -> bool:
        crop = self.answer[0].crop(img)
        crop = cv.cvtColor(crop, cv.COLOR_BGR2HSV)
        range = cv.inRange(crop, BLUE_SKOCKO_HSV_RANGE[0], BLUE_SKOCKO_HSV_RANGE[1])
        share = cv.countNonZero(range) / range.size
        return share < 0.8

    def read_from_frame(self, img: MatLike):
        return

    def serialize(self) -> dict[str, Any]:
        return {
            "combination": {"some combination"}
        }