from dataclasses import dataclass
import cv2 as cv
from ..geometry import BoxPos
from ..ocr.reader import ImageReader
from cv2.typing import MatLike
from .vars import RED_SHARE_THRESHOLD, BLUE_SHARE_THRESHOLD, RED_SCORE_LOW_HSV_RANGE,RED_SCORE_HIGH_HSV_RANGE, BLUE_SCORE_HSV_RANGE
from ..utils.util import imshow

@dataclass
class Score:
    imreader: ImageReader
    _blue_box: BoxPos | None = None
    _red_box: BoxPos | None = None
    _memo_blue_box: MatLike | None = None
    _memo_red_box: MatLike | None = None
    _init_read: bool = False
    _blue: int = 0
    _red: int = 0

    def _has_box_changed(self, new_frame: MatLike, memo_frame: MatLike, ):
        match = cv.matchTemplate(new_frame, memo_frame, cv.TM_CCOEFF_NORMED)
        _, diff, _, _ = cv.minMaxLoc(match)
        return diff < 0.9

    def has_changed(self, img: MatLike) -> bool:
        assert self._blue_box, "blue score box isn't set"
        assert self._red_box, "red score box isn't set"

        new_blue_frame, new_red_frame = self.crop_frames(img)

        if self._memo_blue_box is None or self._memo_red_box is None:
            self._memo_blue_box = new_blue_frame
            self._memo_red_box = new_red_frame
            return True

        has_changed = False

        if self._has_box_changed(new_blue_frame, self._memo_blue_box):
            has_changed = True
            self._memo_blue_box = new_blue_frame

        if self._has_box_changed(new_red_frame, self._memo_red_box):
            has_changed = True
            self._memo_red_box = new_red_frame

        return has_changed

    def crop_frames(self, img: MatLike) -> tuple[MatLike, MatLike]:
        assert self._blue_box, "blue score box isn't set"
        assert self._red_box, "red score box isn't set"
        return (self._blue_box.crop(img), self._red_box.crop(img))

    def set_boxes(self, blue: BoxPos, red: BoxPos):
        self._blue_box = blue
        self._red_box = red

    def blue_box_px_share(self, cropped: MatLike) -> float:
        assert self._blue_box, "blue score box isn't set"
        hsv = cv.cvtColor(cropped, cv.COLOR_BGR2HSV)
        range = cv.inRange(hsv, BLUE_SCORE_HSV_RANGE[0], BLUE_SCORE_HSV_RANGE[1])
        return cv.countNonZero(range) / range.size 

    def red_box_px_share(self, cropped: MatLike) -> float:
        assert self._red_box, "red score box isn't set"
        hsv = cv.cvtColor(cropped, cv.COLOR_BGR2HSV)
        low_range = cv.inRange(hsv, RED_SCORE_LOW_HSV_RANGE[0], RED_SCORE_LOW_HSV_RANGE[1])
        high_range = cv.inRange(hsv, RED_SCORE_HIGH_HSV_RANGE[0], RED_SCORE_HIGH_HSV_RANGE[1])
        range = cv.bitwise_or(low_range, high_range) 
        return cv.countNonZero(range) / range.size

    def values(self): 
        return (self._blue, self._red)

    # def _read_values(self, blue: MatLike, red: MatLike):
    #     if self._memo_blue_box is None or self._memo_red_box is None:
    #         self._memo_blue_box = blue
    #         self._memo_red_box = red

    #     blue_v = self.imreader.read_decimal(blue)
    #     red_v = self.imreader.read_decimal(red)

    #     print(f"SCORE: blue={blue_v} red={red_v}")

    #     if blue_v:
    #         if blue_v.startswith(("+", "-")):
    #             self._blue += int(blue_v)
    #         else:
    #             self._blue = int(blue_v)

    #     if red_v:
    #         if red_v.startswith(("+", "-")):
    #             self._red += int(red_v)
    #         else: 
    #             self._red = int(red_v)

    # ignore frames that start with + or -, sadly we must read them...
    def _read_values(self, blue: MatLike, red: MatLike) -> bool:
        blue_v = self.imreader.read_decimal(blue)
        red_v = self.imreader.read_decimal(red)

        print(f"READ SCORE: blue={blue_v} red={red_v}")

        if blue_v and not blue_v.startswith(("+", "-")):
            self._blue = int(blue_v)

        if red_v and not red_v.startswith(("+", "-")): 
            self._red = int(red_v)

        if not red_v.startswith(("+", "-")) and not blue_v.startswith(("+", "-")):
            self._memo_blue_box = blue
            self._memo_red_box = red
            return True

        return False

    def read_from_frame(self, img: MatLike) -> bool:
        assert self._blue_box, "blue score box isn't set"
        assert self._red_box, "red score box isn't set"
        return self._read_values(self._blue_box.crop(img), self._red_box.crop(img))

    def is_mostly_blue(self, cropped: MatLike) -> bool:
        return self.blue_box_px_share(cropped) > BLUE_SHARE_THRESHOLD

    def is_mostly_red(self, cropped: MatLike) -> bool: 
        return self.red_box_px_share(cropped) > RED_SHARE_THRESHOLD

    def in_frame(self, img: MatLike) -> bool:
        assert self._blue_box, "blue score box isn't set"
        assert self._red_box, "red score box isn't set"

        blue_score_crop = self._blue_box.crop(img)
        if not self.is_mostly_blue(blue_score_crop): return False

        red_score_crop = self._red_box.crop(img)
        if not self.is_mostly_red(red_score_crop): return False

        if not self._init_read:
            self._init_read = True
            self._read_values(blue_score_crop, red_score_crop)

        return True
