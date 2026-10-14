from dataclasses import dataclass
import cv2, numpy as np
from slagalica import BoxPos, ImageReader

BLUE_MASK_HSV_THRESH = [np.array([90, 120, 120]), np.array([110, 255, 255])]
RED_MASK_LOW_HSV_THRESH = [np.array([0, 120, 120]), np.array([10, 255, 255])]
RED_MASK_HIGH_HSV_THRESH = [np.array([170, 120, 120]), np.array([179, 255, 255])]
BLUE_SHARE_THRESHOLD = 0.35
RED_SHARE_THRESHOLD = 0.35

@dataclass
class Score:
    blue_score_box: BoxPos
    red_score_box: BoxPos
    image_reader: ImageReader

    def blue_box_pixel_share(self, frame: cv2.typing.MatLike) -> float:
        crop = self.blue_score_box.crop(frame)
        hsv = cv2.cvtColor(crop, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, BLUE_MASK_HSV_THRESH[0], BLUE_MASK_HSV_THRESH[1])
        return cv2.countNonZero(mask) / mask.size 

    def red_box_pixel_share(self, frame: cv2.typing.MatLike) -> float:
        crop = self.red_score_box.crop(frame)
        hsv = cv2.cvtColor(crop, cv2.COLOR_BGR2HSV)
        low_mask = cv2.inRange(hsv, RED_MASK_LOW_HSV_THRESH[0], RED_MASK_LOW_HSV_THRESH[1])
        high_mask = cv2.inRange(hsv, RED_MASK_HIGH_HSV_THRESH[0], RED_MASK_HIGH_HSV_THRESH[1])
        mask = cv2.bitwise_or(low_mask, high_mask) 
        return cv2.countNonZero(mask) / mask.size

    def check_presence(self, frame: cv2.typing.MatLike):
        blue_share = self.blue_box_pixel_share(frame)
        blue_present = blue_share > BLUE_SHARE_THRESHOLD
        if not blue_present:
            return False

        red_share = self.red_box_pixel_share(frame)
        red_present = red_share > RED_SHARE_THRESHOLD
        if not red_present:
            return False

        return True

    def read(self, frame: cv2.typing.MatLike):
        blue = self.image_reader.read_decimal(self.blue_score_box.crop(frame))
        red = self.image_reader.read_decimal(self.red_score_box.crop(frame))
        return int(blue), int(red)