from dataclasses import dataclass
import cv2, numpy as np, sys
from slagalica import BoxPos, TextReader

BLUE_MASK_HSV_TRSH = [np.array([90, 120, 120]), np.array([110, 255, 255])]
RED_MASK_LOW_HSV_TRSH = [np.array([0, 120, 120]), np.array([10, 255, 255])]
RED_MASK_HIGH_HSV_TRSH = [np.array([170, 120, 120]), np.array([179, 255, 255])]
BLUE_SHARE_THRESHOLD = 0.35
RED_SHARE_THRESHOLD = 0.35

@dataclass
class Score:
    blue_box_pos: BoxPos
    red_box_pos: BoxPos
    image_reader: TextReader
    blue_player_name: str = ""
    red_player_name: str = ""

    def blue_box_pixel_share(self, frame: cv2.typing.MatLike) -> float:
        hsv = cv2.cvtColor(self.blue_box_pos.crop(frame), cv2.COLOR_BGR2HSV)
        print("Blue median:", np.median(hsv))
        filtered = cv2.inRange(hsv, BLUE_MASK_HSV_TRSH[0], BLUE_MASK_HSV_TRSH[1])
        return cv2.countNonZero(filtered) / filtered.size 

    def red_box_pixel_share(self, frame: cv2.typing.MatLike) -> float:
        frame = self.red_box_pos.crop(frame)
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        low_mask = cv2.inRange(hsv, RED_MASK_LOW_HSV_TRSH[0], RED_MASK_LOW_HSV_TRSH[1])
        high_mask = cv2.inRange(hsv, RED_MASK_HIGH_HSV_TRSH[0], RED_MASK_HIGH_HSV_TRSH[1])
        mask = cv2.bitwise_or(low_mask, high_mask) 
        return cv2.countNonZero(mask) / mask.size

    def check_presence(self, frame: cv2.typing.MatLike):
        blue_share = self.blue_box_pixel_share(frame)
        blue_present = blue_share > BLUE_SHARE_THRESHOLD
        print("BLUE PRESENT:", blue_present, blue_share)

        red_share = self.red_box_pixel_share(frame)
        red_present = red_share > RED_SHARE_THRESHOLD
        print("RED PRESENT:", red_present, red_share)

        return blue_present and red_present 

    def read(self, blue_score: cv2.typing.MatLike, red_score: cv2.typing.MatLike):
        blue = self.image_reader.read_decimal(blue_score)
        red = self.image_reader.read_decimal(red_score)
        return blue, red

# 1st round
# BOARD NOT PRESENT
# BLUE HSV
# H min=119 max=121 median=120.0 mean=119.98293172690764
# S min=138 max=210 median=160.0 mean=161.72925033467203
# V min=119 max=230 median=221.0 mean=215.60107095046854
# RED HSV
# H min=119 max=120 median=120.0 mean=119.69084967320262
# S min=165 max=182 median=173.0 mean=173.38888888888889
# V min=190 max=212 median=199.0 mean=199.08333333333334

# BLUE HSV
# H min=119 max=121 median=120.0 mean=119.97824631860776
# S min=137 max=210 median=160.0 mean=161.6141231593039
# V min=117 max=230 median=221.0 mean=215.4983266398929
# RED HSV
# H min=119 max=120 median=120.0 mean=119.6702614379085
# S min=165 max=182 median=174.0 mean=173.60359477124183
# V min=190 max=212 median=199.0 mean=199.09477124183007

## BOARD PRESENT:
# BLUE HSV
# H min=0 max=170 median=100.0 mean=98.58868808567604
# S min=0 max=255 median=201.0 mean=149.86311914323963
# V min=83 max=255 median=253.0 mean=233.1546184738956
# RED HSV
# H min=0 max=179 median=176.0 mean=125.26013071895424
# S min=0 max=255 median=202.0 mean=136.45098039215685
# V min=61 max=255 median=251.0 mean=226.35816993464053
# is board present: True

# 2nd round

## NOT PRESENT
# BLUE HSV
# H min=104 max=146 median=115.0 mean=115.81526104417671
# S min=5 max=255 median=85.0 mean=75.16867469879519
# V min=20 max=255 median=59.0 mean=116.809906291834
# RED HSV
# H min=0 max=179 median=132.0 mean=141.29183006535948
# S min=0 max=244 median=39.0 mean=68.87156862745098
# V min=30 max=230 median=153.0 mean=136.1921568627451
# is board present: True

# BLUE HSV
# H min=103 max=146 median=115.0 mean=115.75602409638554
# S min=6 max=255 median=85.0 mean=75.40829986613119
# V min=22 max=255 median=59.0 mean=116.30321285140562
# RED HSV
# H min=0 max=179 median=132.0 mean=141.28660130718956
# S min=0 max=238 median=39.5 mean=69.03333333333333
# V min=30 max=230 median=153.0 mean=136.39640522875817
# is board present: True

## BOARD PRESENT
# BLUE HSV
# H min=0 max=173 median=100.0 mean=93.37215528781793
# S min=0 max=255 median=191.0 mean=137.85140562248995
# V min=74 max=255 median=251.0 mean=229.92101740294513
# RED HSV
# H min=0 max=179 median=176.0 mean=118.49673202614379
# S min=0 max=255 median=199.0 mean=137.2718954248366
# V min=68 max=255 median=253.0 mean=226.31339869281047