import cv2 as cv, pytesseract, re, shlex
from cv2.typing import MatLike
from dataclasses import dataclass
from typing import Any
import numpy as np
from ..games.vars import WHITE_TEXT_HSV_RANGE
import sys
from ..utils.util import imshow

np.set_printoptions(threshold=sys.maxsize)

SRP_WHITELIST = "АБВГДЂЕЖЗИЈКЛЉМНЊОПРСТЋУФХЦЧЏШабвгдђежзијклљмнњопрстћуфхцчџш0123456789 .,?!:;\"'()-„“”…–"
SRP_WHITELIST_CONFIG = f"-c tessedit_char_whitelist={shlex.quote(SRP_WHITELIST)}"

@dataclass
class PytesseractReader:
    debug_mode: bool 

    ### TODO: should flag low confident words so we can revisit
    def parse_tesseract_data(self, data: dict[str, list[Any]]) -> tuple[str, bool]:
        conf = data["conf"]
        letters: list[str] = []

        low_conf: bool = False
        for i, letter in enumerate(data["text"]):
            if conf[i] == -1: continue
            if conf[i] < 80: 
                print("Low conf", data)
                low_conf = True
            letters.append(letter)

        return (" ".join(letters).upper(), low_conf)

    def normalize_tesseract_data(self, text: str) -> str:
        return re.sub(r"[\x00-\x1f\x7f]", "", text).strip()

    def compute_target_scale(self, img: MatLike) -> float:
        num_labels, _, stats, _ = cv.connectedComponentsWithStats(img, connectivity=8)

        min_h, min_area = 6, 8
        px_ceil = 36
        heights: list[int] = []

        for i in range(1, num_labels):
            height = stats[i, cv.CC_STAT_HEIGHT]
            area = stats[i, cv.CC_STAT_AREA]
            if height > min_h and area > min_area: heights.append(height)

        scale = px_ceil / np.median(heights)
        return scale if scale > 1.0 else 1.0

    def transform_image(self, img: MatLike, hsv_range: tuple[np.ndarray, np.ndarray] = WHITE_TEXT_HSV_RANGE, erode: bool = False):
        hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)
        mask = cv.inRange(hsv, hsv_range[0], hsv_range[1])
        scale = self.compute_target_scale(mask)
        # scale = 2.0

        img = cv.resize(hsv, None, fx=scale, fy=scale, interpolation=cv.INTER_CUBIC)
        img = cv.inRange(img, hsv_range[0], hsv_range[1])
        _, img = cv.threshold(img, 0, 255, cv.THRESH_BINARY_INV)
        img = cv.copyMakeBorder(img, 20, 20, 20, 20, cv.BORDER_CONSTANT, value=255)

        if erode:
            kernel = cv.getStructuringElement(cv.MORPH_ELLIPSE, (2, 2))
            img = cv.erode(img, kernel, iterations=2)

        return img

    def read_decimal(self, img: MatLike, transform: bool = True) -> str:
        if transform: img = self.transform_image(img)
        string = pytesseract.image_to_string(
            image=img,
            lang="eng",
            config="--psm 6 -c tessedit_char_whitelist=0123456789+-",
            timeout=5,
        )
        return self.normalize_tesseract_data(string)

    def read_math_expression(self, img: MatLike, transform: bool = True) -> str:
        if transform: img = self.transform_image(img)
        string = pytesseract.image_to_string(
            image=img,
            lang="eng",
            config="--psm 6 -c tessedit_char_whitelist=0123456789/*+-()=",
            timeout=5,
        )
        # string, low_conf = self.parse_tesseract_data(data)
        return self.normalize_tesseract_data(string)

    def read_word(self, img: MatLike, transform: bool = True) -> str:
        if transform: img = self.transform_image(img)
        data = pytesseract.image_to_data(
            image=img, 
            lang="srp", 
            config=f"--psm 8 {SRP_WHITELIST_CONFIG}", 
            timeout=5,
            output_type=pytesseract.Output.DICT,
        )
        string, low_conf = self.parse_tesseract_data(data)
        string = self.normalize_tesseract_data(string)
        return string 

    def read_line(self, img: MatLike, transform: bool = True) -> str:
        if transform: img = self.transform_image(img)
        data = pytesseract.image_to_data(
            image=img, 
            lang="srp", 
            config=f"--psm 6 {SRP_WHITELIST_CONFIG}", 
            timeout=5,
            output_type=pytesseract.Output.DICT,
        )
        string, low_conf = self.parse_tesseract_data(data)
        string = self.normalize_tesseract_data(string)
        return string 

    def read_block(self, img: MatLike, transform: bool = True) -> str:
        if transform: img = self.transform_image(img)
        data = pytesseract.image_to_data(
            image=img, 
            lang="srp", 
            config=f"--psm 6 {SRP_WHITELIST_CONFIG}", 
            timeout=5,
            output_type=pytesseract.Output.DICT,
        )
        string, low_conf = self.parse_tesseract_data(data)
        string = self.normalize_tesseract_data(string)
        return string

    # def prep_plain_text(self, img: MatLike, dark_v = 100, white_v = 150, max_sat = 90) -> MatLike:
    #     big = cv.resize(img, None, fx=2, fy=2, interpolation=cv.INTER_CUBIC)
    #     hsv = cv.cvtColor(big, cv.COLOR_BGR2HSV)
    #     S, V = hsv[..., 1], hsv[..., 2]

    #     # 1. outline = dark, hue/saturation ignored; 1px seal closes compression gaps
    #     k3 = np.ones((3, 3), np.uint8)
    #     dark = cv.dilate((V < dark_v).astype(np.uint8), kernel=k3)

    #     # 2. flood from the border through non-dark pixels; whatever stays unreached is enclosed by outline
    #     free = cv.copyMakeBorder(1 - dark, 1, 1, 1, 1, cv.BORDER_CONSTANT, value=1)
    #     ff = np.zeros((free.shape[0] + 2, free.shape[1] + 2), np.uint8)
    #     cv.floodFill(free, ff, (0, 0), 2)
    #     enclosed = free[1:-1, 1:-1] == 1

    #     # 3. letters = enclosed AND white; undo the seal
    #     letters = (enclosed & (V > white_v) & (S < max_sat)).astype(np.uint8) * 255
    #     letters = cv.dilate(letters, kernel=k3)

    #     # t = cv.threshold(letters, 0, 255, cv.THRESH_BINARY_INV)
    #     # cv.imshow("leteters", t)

    #     # 4. component filter: letter-sized, and not a blob sitting inside another blob
    #     # (the counter of о/в/а shows up as a blob when the background behind it is bright)
    #     h = big.shape[0]
    #     n, lab, stats, _ = cv.connectedComponentsWithStats(letters, 8)
    #     boxes = [(x, y, x + w, y + hh) for x, y, w, hh, _ in stats[1:]]
    #     keep = np.zeros_like(letters)
    #     for i, (x0, y0, x1, y1) in enumerate(boxes, start=1):
    #         hh, w = y1 - y0, x1 - x0
    #         if not (0.12 * h < hh < 0.9 * h and w < 2.0 * hh):
    #             continue
    #         inside_other = any(j != i and bx0 <= x0 and by0 <= y0 and bx1 >= x1 and by1 >= y1
    #                         for j, (bx0, by0, bx1, by1) in enumerate(boxes, start=1))
    #         if not inside_other:
    #             keep[lab == i] = 255

    #     return cv.GaussianBlur(cv.bitwise_not(keep), (3, 3), 0)
