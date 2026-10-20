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
    blue_box: BoxPos | None = None
    red_box: BoxPos | None = None
    blue: int = 0
    red: int = 0
    init_read: bool = False

    def set_boxes(self, blue: BoxPos, red: BoxPos):
        self.blue_box = blue
        self.red_box = red

    def is_mostly_blue(self, cropped: MatLike) -> bool:
        assert self.blue_box, "blue score box isn't set"
        hsv = cv.cvtColor(cropped, cv.COLOR_BGR2HSV)
        mask = cv.inRange(hsv, BLUE_SCORE_HSV_RANGE[0], BLUE_SCORE_HSV_RANGE[1])
        red = cv.countNonZero(mask) / mask.size 
        return red > RED_SHARE_THRESHOLD

    def is_mostly_white(self, cropped: MatLike) -> bool:
        assert self.red_box, "red score box isn't set"
        hsv = cv.cvtColor(cropped, cv.COLOR_BGR2HSV)
        low_mask = cv.inRange(hsv, RED_SCORE_LOW_HSV_RANGE[0], RED_SCORE_LOW_HSV_RANGE[1])
        high_mask = cv.inRange(hsv, RED_SCORE_HIGH_HSV_RANGE[0], RED_SCORE_HIGH_HSV_RANGE[1])
        mask = cv.bitwise_or(low_mask, high_mask) 
        share = cv.countNonZero(mask) / mask.size
        return share > BLUE_SHARE_THRESHOLD

    def update_cropped(self, blue_score: MatLike, red_score: MatLike):
        self.blue = self.imreader.read_decimal(blue_score)
        self.red = self.imreader.read_decimal(red_score)

    def update(self, img: MatLike):
        assert self.blue_box, "blue score box isn't set"
        assert self.red_box, "red score box isn't set"
        self.blue = self.imreader.read_decimal(self.blue_box.crop(img))
        self.red = self.imreader.read_decimal(self.red_box.crop(img))

    def in_frame(self, img: MatLike) -> bool:
        assert self.blue_box, "blue score box isn't set"
        assert self.red_box, "red score box isn't set"

        blue_score = self.blue_box.crop(img)
        if not self.is_mostly_blue(blue_score):
            return False

        red_score = self.red_box.crop(img)
        if not self.is_mostly_white(red_score):
            return False

        if not self.init_read:
            self.update_cropped(blue_score, red_score)
            self.init_read = True
            # self.started

        return True
