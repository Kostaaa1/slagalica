import cv2 as cv
from ..geometry import BoxPos
from ..ocr.reader import ImageReader
from .score import Score
from cv2.typing import MatLike
from dataclasses import dataclass, field
from .base import BaseGame
from typing import Any
from .vars import WHITE_PX_RANGE

@dataclass(kw_only=True)
class GameKoZnaZna(BaseGame):
    imreader: ImageReader
    score: Score = field(init=False)
    question_box = BoxPos(min_x=92, max_x=762, min_y=290, max_y=396)
    answer_box = BoxPos(min_x=92, max_x=762, min_y=398, max_y=431)
    blue_score_box = BoxPos(min_x=280, max_x=380, min_y=220, max_y=262)
    red_score_box = BoxPos(min_x=474, max_x=572, min_y=220, max_y=262)
    data: list[dict[str, str]] = field(default_factory=list[dict[str,str]])
    name = "Ko zna zna"
    max_rounds: int = 10

    def question_box_text_share(self, img: MatLike) -> float:
        crop = self.question_box.crop(img)
        range = cv.inRange(crop, WHITE_PX_RANGE[0], WHITE_PX_RANGE[1])
        return cv.countNonZero(range) / range.size

    def answer_box_text_share(self, img: MatLike) -> float:
        crop = self.answer_box.crop(img)
        range = cv.inRange(crop, WHITE_PX_RANGE[0], WHITE_PX_RANGE[1])
        return cv.countNonZero(range) / range.size

    def detect_board(self, img: MatLike) -> bool:
        return True

    def score_boxes(self):
        return self.blue_score_box, self.red_score_box

    def is_round_end_frame(self, img: MatLike) -> bool:
        return self.question_box_text_share(img) > 0.0 and self.answer_box_text_share(img) > 0.0

    def read_from_frame(self, img: MatLike):
        return

    def serialize(self) -> dict[str, Any]:
        return {}