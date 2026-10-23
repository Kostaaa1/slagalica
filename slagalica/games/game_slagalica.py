import cv2 as cv, numpy as np
from cv2.typing import MatLike
from ..geometry import BoxPos
from ..ocr.reader import ImageReader
from dataclasses import dataclass
from typing import Any
from .base import BaseGame

white_px_range = (np.array([200, 200, 200]), np.array([255,255,255]))

@dataclass(kw_only=True)
class GameSlagalica(BaseGame):
    imreader: ImageReader
    player_answer_box = BoxPos(min_x=64, max_x=790, min_y=340, max_y=374)
    host_answer_box = BoxPos(min_x=64, max_x=790, min_y=390, max_y=424)
    _blue_box = BoxPos(min_x=280, max_x=380, min_y=220, max_y=260)
    _red_box = BoxPos(min_x=474, max_x=572, min_y=220, max_y=260)
    host_answer: str | None = None
    player_answer: str | None = None
    letters: list[str] | None = None
    name = "Slagalica"

    def player_answer_box_white_px_share(self, img: MatLike) -> float:
        crop = self.player_answer_box.crop(img)
        range = cv.inRange(crop, white_px_range[0], white_px_range[1])
        return cv.countNonZero(range) / range.size

    def host_answer_box_white_px_share(self, img: MatLike) -> float:
        crop = self.host_answer_box.crop(img)
        range = cv.inRange(crop, white_px_range[0], white_px_range[1])
        return cv.countNonZero(range) / range.size

    def host_answered(self, img: MatLike) -> bool:
        return self.host_answer_box_white_px_share(img) > 0.0

    def player_answered(self, img: MatLike) -> bool:
        return self.player_answer_box_white_px_share(img) > 0.0

    def is_board_cleared(self, img: MatLike) -> bool:
        return self.player_answer_box_white_px_share(img) == 0

    def score_boxes(self):
        return self._blue_box, self._red_box

    def detect_board(self, img: MatLike) -> bool:
        return True

    def round_ended(self, img: MatLike) -> bool:
        return self.player_answered(img) and self.host_answered(img)

    def extract(self, img: MatLike):
        host = self.host_answer_box.crop(img)
        player = self.player_answer_box.crop(img)
        self.host_answer = self.imreader.read_line(host)
        self.player_answer = self.imreader.read_line(player)
        self.letters = ["", "", "", ""]

    def serialize(self) -> dict[str, Any]:
        return {
            "letters": self.letters,
            "answers": {
                "player": self.player_answer,
                "host": self.host_answer,
            },
        }