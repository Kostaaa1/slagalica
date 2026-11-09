import cv2 as cv
from cv2.typing import MatLike
from typing import Any
from dataclasses import dataclass
from .base import BaseGame
from ..geometry import BoxPos
from ..ocr.reader import ImageReader
from .vars import YELLOW_TEXT_HSV_RANGE

@dataclass(kw_only=True)
class GameMojBroj(BaseGame):
    imreader: ImageReader
    target_boxes = {
        "digit_1": BoxPos(min_x=348, max_x=388, min_y=278, max_y=308),
        "digit_2": BoxPos(min_x=408, max_x=448, min_y=278, max_y=308),
        "digit_3": BoxPos(min_x=468, max_x=508, min_y=278, max_y=308),
    }
    game_value_boxes = {
        "digit_1": BoxPos(min_x=104, max_x=140, min_y=322, max_y=352),
        "digit_2": BoxPos(min_x=164, max_x=200, min_y=322, max_y=352),
        "digit_3": BoxPos(min_x=224, max_x=260, min_y=322, max_y=352),
        "digit_4": BoxPos(min_x=284, max_x=320, min_y=322, max_y=352),
        "digit_5": BoxPos(min_x=424, max_x=510, min_y=322, max_y=352),
        "digit_6": BoxPos(min_x=624, max_x=750, min_y=322, max_y=352),
    }
    player_answer_box = BoxPos(min_x=75, max_x=776, min_y=370, max_y=414)
    host_answer_box = BoxPos(min_x=188, max_x=664, min_y=414, max_y=462)
    blue_score_box=BoxPos(min_x=105, max_x=188, min_y=228, max_y=264)
    red_score_box=BoxPos(min_x=665, max_x=750, min_y=228, max_y=264)
    host_answer: str | None = None
    player_answer: str | None = None
    no_options: list[int] | None = None
    target_no: int | None = None
    name = "Moj broj"

    def host_answer_box_text_px_share(self, img: MatLike):
        crop = self.host_answer_box.crop(img)
        crop = cv.cvtColor(crop, cv.COLOR_BGR2HSV)
        range = cv.inRange(crop, YELLOW_TEXT_HSV_RANGE[0], YELLOW_TEXT_HSV_RANGE[1])
        share = cv.countNonZero(range) / range.size
        return share

    def detect_host_answer(self, img: MatLike) -> bool:
        return self.host_answer_box_text_px_share(img) > 0.0

    def is_round_end_frame(self, img: MatLike) -> bool:
        return self.detect_host_answer(img)

    def detect_board(self, img: MatLike) -> bool:
        return True

    def score_boxes(self):
        return self.blue_score_box, self.red_score_box

    def read_from_frame(self, img: MatLike):
        transformed = self.imreader.transform_image(self.host_answer_box.crop(img), hsv_range=YELLOW_TEXT_HSV_RANGE)
        self.host_answer = self.imreader.read_math_expression(transformed, transform=False)
        self.player_answer = self.imreader.read_math_expression(self.player_answer_box.crop(img))

    def serialize(self) -> dict[str, Any]:
        return {
            "target_no": self.target_no,
            "options": self.no_options,
            "answers": {
                "host": self.host_answer,
                "player": self.player_answer,
            }
        }