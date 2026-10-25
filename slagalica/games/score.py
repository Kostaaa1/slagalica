from dataclasses import dataclass
import cv2 as cv, numpy as np
from ..geometry import BoxPos
from ..ocr.reader import ImageReader
from cv2.typing import MatLike

BLUE_SCORE_HSV_RANGE = [np.array([90, 120, 120]), np.array([110, 255, 255])]
RED_SCORE_LOW_HSV_RANGE = [np.array([0, 120, 120]), np.array([10, 255, 255])]
RED_SCORE_HIGH_HSV_RANGE = [np.array([170, 120, 120]), np.array([179, 255, 255])]
BLUE_SHARE_THRESHOLD = 0.35
RED_SHARE_THRESHOLD = 0.35

@dataclass
class Score:
    imreader: ImageReader
    _blue_score_box: BoxPos | None = None
    _red_score_box: BoxPos | None = None
    _blue: int = 0
    _red: int = 0
    _init_read: bool = False

    def set_boxes(self, blue: BoxPos, red: BoxPos):
        self._blue_score_box = blue
        self._red_score_box = red

    def is_mostly_blue(self, cropped: MatLike) -> bool:
        assert self._blue_score_box, "blue score box isn't set"
        hsv = cv.cvtColor(cropped, cv.COLOR_BGR2HSV)
        mask = cv.inRange(hsv, BLUE_SCORE_HSV_RANGE[0], BLUE_SCORE_HSV_RANGE[1])
        blue_share = cv.countNonZero(mask) / mask.size 
        return blue_share > BLUE_SHARE_THRESHOLD

    def is_mostly_red(self, cropped: MatLike) -> bool:
        assert self._red_score_box, "red score box isn't set"
        hsv = cv.cvtColor(cropped, cv.COLOR_BGR2HSV)
        low_mask = cv.inRange(hsv, RED_SCORE_LOW_HSV_RANGE[0], RED_SCORE_LOW_HSV_RANGE[1])
        high_mask = cv.inRange(hsv, RED_SCORE_HIGH_HSV_RANGE[0], RED_SCORE_HIGH_HSV_RANGE[1])
        mask = cv.bitwise_or(low_mask, high_mask) 
        red_share = cv.countNonZero(mask) / mask.size
        return red_share > RED_SHARE_THRESHOLD

    def values(self): 
        return (self._blue, self._red)

    def update_cropped(self, blue_score: MatLike, red_score: MatLike):
        self._blue = self.imreader.read_decimal(blue_score)
        self._red = self.imreader.read_decimal(red_score)

    def read_from_frame(self, img: MatLike):
        assert self._blue_score_box, "blue score box isn't set"
        assert self._red_score_box, "red score box isn't set"
        self._blue = self.imreader.read_decimal(self._blue_score_box.crop(img))
        self._red = self.imreader.read_decimal(self._red_score_box.crop(img))

    def in_frame(self, img: MatLike) -> bool:
        assert self._blue_score_box, "blue score box isn't set"
        assert self._red_score_box, "red score box isn't set"

        blue_score = self._blue_score_box.crop(img)
        if not self.is_mostly_blue(blue_score):
            return False

        red_score = self._red_score_box.crop(img)
        if not self.is_mostly_red(red_score):
            return False

        if not self._init_read:
            self.update_cropped(blue_score, red_score)
            self._init_read = True

        return True
