from dataclasses import dataclass
import cv2 as cv, numpy as np
from ..geometry import BoxPos
from ..ocr.reader import ImageReader
from cv2.typing import MatLike

BLUE_MASK_HSV_THRESH = [np.array([90, 120, 120]), np.array([110, 255, 255])]
RED_MASK_LOW_HSV_THRESH = [np.array([0, 120, 120]), np.array([10, 255, 255])]
RED_MASK_HIGH_HSV_THRESH = [np.array([170, 120, 120]), np.array([179, 255, 255])]
BLUE_SHARE_THRESHOLD = 0.35
RED_SHARE_THRESHOLD = 0.35

@dataclass
class Score:
    imreader: ImageReader
    blue_score_box: BoxPos | None = None
    red_score_box: BoxPos | None = None

    def set_boxes(self, blue: BoxPos, red: BoxPos):
        self.blue_score_box = blue
        self.redscore_box = red

    def blue_box_pixel_share(self, frame: MatLike) -> float:
        assert self.blue_score_box, "blue score box isn't set"
        crop = self.blue_score_box.crop(frame)
        hsv = cv.cvtColor(crop, cv.COLOR_BGR2HSV)
        mask = cv.inRange(hsv, BLUE_MASK_HSV_THRESH[0], BLUE_MASK_HSV_THRESH[1])
        return cv.countNonZero(mask) / mask.size 

    def red_box_pixel_share(self, frame: MatLike) -> float:
        assert self.red_score_box, "red score box isn't set"
        crop = self.red_score_box.crop(frame)
        hsv = cv.cvtColor(crop, cv.COLOR_BGR2HSV)
        low_mask = cv.inRange(hsv, RED_MASK_LOW_HSV_THRESH[0], RED_MASK_LOW_HSV_THRESH[1])
        high_mask = cv.inRange(hsv, RED_MASK_HIGH_HSV_THRESH[0], RED_MASK_HIGH_HSV_THRESH[1])
        mask = cv.bitwise_or(low_mask, high_mask) 
        return cv.countNonZero(mask) / mask.size

    def check_presence(self, frame: MatLike):
        blue_share = self.blue_box_pixel_share(frame)
        blue_present = blue_share > BLUE_SHARE_THRESHOLD
        if not blue_present:
            return False

        red_share = self.red_box_pixel_share(frame)
        red_present = red_share > RED_SHARE_THRESHOLD
        if not red_present:
            return False

        return True

    def read(self, frame: MatLike):
        assert self.blue_score_box, "blue score box isn't set"
        assert self.red_score_box, "red score box isn't set"
        blue = self.imreader.read_decimal(self.blue_score_box.crop(frame))
        red = self.imreader.read_decimal(self.red_score_box.crop(frame))
        return int(blue), int(red)