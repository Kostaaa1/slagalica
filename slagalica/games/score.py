from dataclasses import dataclass
import cv2 as cv
from ..geometry import BoxPos
from ..ocr.reader import ImageReader
from cv2.typing import MatLike
from .vars import RED_SHARE_THRESHOLD, BLUE_SHARE_THRESHOLD, RED_SCORE_LOW_HSV_RANGE,RED_SCORE_HIGH_HSV_RANGE, BLUE_SCORE_HSV_RANGE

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

    def blue_box_px_share(self, cropped: MatLike) -> float:
        assert self._blue_score_box, "blue score box isn't set"
        hsv = cv.cvtColor(cropped, cv.COLOR_BGR2HSV)
        range = cv.inRange(hsv, BLUE_SCORE_HSV_RANGE[0], BLUE_SCORE_HSV_RANGE[1])
        return cv.countNonZero(range) / range.size 

    def red_box_px_share(self, cropped: MatLike) -> float:
        assert self._red_score_box, "red score box isn't set"
        hsv = cv.cvtColor(cropped, cv.COLOR_BGR2HSV)
        low_range = cv.inRange(hsv, RED_SCORE_LOW_HSV_RANGE[0], RED_SCORE_LOW_HSV_RANGE[1])
        high_range = cv.inRange(hsv, RED_SCORE_HIGH_HSV_RANGE[0], RED_SCORE_HIGH_HSV_RANGE[1])
        range = cv.bitwise_or(low_range, high_range) 
        return cv.countNonZero(range) / range.size

    def values(self): return (self._blue, self._red)

    def _read_values(self, blue: MatLike, red: MatLike):
        blue_v = self.imreader.read_decimal(blue)
        red_v = self.imreader.read_decimal(red)

        print(red_v, blue_v)

        if blue_v:
            if blue_v.startswith(("+", "-")):
                self._blue += int(blue_v)
            else:
                self._blue = int(blue_v)

        if red_v:
            if red_v.startswith(("+", "-")):
                self._red += int(red_v)
            else: 
                self._red = int(red_v)

    def read_from_frame(self, img: MatLike):
        assert self._blue_score_box, "blue score box isn't set"
        assert self._red_score_box, "red score box isn't set"
        self._read_values(self._blue_score_box.crop(img), self._red_score_box.crop(img))

    def is_mostly_blue(self, cropped: MatLike) -> bool:
        return self.blue_box_px_share(cropped) > BLUE_SHARE_THRESHOLD

    def is_mostly_red(self, cropped: MatLike) -> bool: 
        return self.red_box_px_share(cropped) > RED_SHARE_THRESHOLD

    def in_frame(self, img: MatLike) -> bool:
        assert self._blue_score_box, "blue score box isn't set"
        assert self._red_score_box, "red score box isn't set"

        blue_score_crop = self._blue_score_box.crop(img)
        if not self.is_mostly_blue(blue_score_crop): return False

        red_score_crop = self._red_score_box.crop(img)
        if not self.is_mostly_red(red_score_crop): return False

        if not self._init_read:
            self._init_read = True
            self._read_values(blue_score_crop, red_score_crop)

        return True
