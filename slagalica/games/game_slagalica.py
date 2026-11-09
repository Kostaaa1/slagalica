import cv2 as cv
from cv2.typing import MatLike
from ..geometry import BoxPos
from ..ocr.reader import ImageReader
from dataclasses import dataclass
from typing import Any
from .base import BaseGame
from .vars import WHITE_TEXT_PX_RANGE

@dataclass(kw_only=True)
class GameSlagalica(BaseGame):
    imreader: ImageReader
    player_answer_box = BoxPos(min_x=64, max_x=790, min_y=340, max_y=374)
    host_answer_box = BoxPos(min_x=64, max_x=790, min_y=390, max_y=424)
    letter_boxes = [
        BoxPos(min_x=64, max_x=109, min_y=284, max_y=321),
        BoxPos(min_x=126, max_x=171, min_y=284, max_y=321),
        BoxPos(min_x=188, max_x=233, min_y=284, max_y=321),
        BoxPos(min_x=250, max_x=295, min_y=284, max_y=321),
        BoxPos(min_x=312, max_x=357, min_y=284, max_y=321),
        BoxPos(min_x=374, max_x=419, min_y=284, max_y=321),
        BoxPos(min_x=436, max_x=481, min_y=284, max_y=321),
        BoxPos(min_x=498, max_x=543, min_y=284, max_y=321),
        BoxPos(min_x=560, max_x=605, min_y=284, max_y=321),
        BoxPos(min_x=622, max_x=667, min_y=284, max_y=321),
        BoxPos(min_x=684, max_x=729, min_y=284, max_y=321),
        BoxPos(min_x=746, max_x=791, min_y=284, max_y=321),
    ]
    _blue_score_box = BoxPos(min_x=280, max_x=380, min_y=220, max_y=260)
    _red_score_box = BoxPos(min_x=474, max_x=572, min_y=220, max_y=260)
    host_answer: str | None = None
    player_answer: str | None = None
    name = "Slagalica"

    def player_answer_box_white_px_share(self, img: MatLike) -> float:
        crop = self.player_answer_box.crop(img)
        range = cv.inRange(crop, WHITE_TEXT_PX_RANGE[0], WHITE_TEXT_PX_RANGE[1])
        return cv.countNonZero(range) / range.size

    def host_answer_box_white_px_share(self, img: MatLike) -> float:
        crop = self.host_answer_box.crop(img)
        range = cv.inRange(crop, WHITE_TEXT_PX_RANGE[0], WHITE_TEXT_PX_RANGE[1])
        return cv.countNonZero(range) / range.size

    def host_answered(self, img: MatLike) -> bool:
        return self.host_answer_box_white_px_share(img) > 0.0

    def player_answered(self, img: MatLike) -> bool:
        return self.player_answer_box_white_px_share(img) > 0.0

    def score_boxes(self):
        return self._blue_score_box, self._red_score_box

    def detect_board(self, img: MatLike) -> bool:
        return True

    def is_round_end_frame(self, img: MatLike) -> bool:
        return self.player_answered(img) and self.host_answered(img)

    def read_from_frame(self, img: MatLike):
        host = self.host_answer_box.crop(img)
        player = self.player_answer_box.crop(img)
        self.host_answer = self.imreader.read_line(host)
        self.player_answer = self.imreader.read_line(player)

    def serialize(self) -> dict[str, Any]:
        return {
            # "letters": self.letters,
            "answers": {
                "player": self.player_answer,
                "host": self.host_answer,
            },
        }