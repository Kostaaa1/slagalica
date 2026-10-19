import cv2 as cv, pytesseract, re, numpy as np
from cv2.typing import MatLike
from pathlib import Path
from dataclasses import dataclass, field
from ..utils.util import imshow

@dataclass
class PytesseractReader:
    debug_mode: bool 

    # tesseract is trained on white background and dark texts, so we need to normalize every image
    # so we can increase the chances of reading the text from the image
    def normalize(self, img: MatLike) -> MatLike:
        img = cv.cvtColor(img, cv.COLOR_BGR2GRAY) 
        img = cv.resize(img, None, fx=2, fy=2, interpolation=cv.INTER_CUBIC) 
        _, img = cv.threshold(img, 0, 255, cv.THRESH_BINARY | cv.THRESH_OTSU)
        if img.mean() <= 127: img = cv.bitwise_not(img)
        img = cv.copyMakeBorder(img, 20, 20, 20, 20, cv.BORDER_CONSTANT, value=255)
        return img

    def normalize_pyesseract_text(self, text: str) -> str:
        return re.sub(r"[\x00-\x1f\x7f]", "", text).strip()

    def read_decimal(self, img: MatLike, normalize: bool = True) -> int:
        if normalize: img = self.normalize(img)
        str = pytesseract.image_to_string(
            image=img,
            lang="eng",
            config="--psm 6 -c tessedit_char_whitelist=0123456789",
            timeout=5,
        )
        return int(self.normalize_pyesseract_text(str))

    def read_char(self, img: MatLike, normalize: bool = True) -> str:
        if normalize: img = self.normalize(img)
        str = pytesseract.image_to_string(
            image=img, lang="srp", config="--psm 10", timeout=5
        )
        return self.normalize_pyesseract_text(str)

    def read_word(self, img: MatLike, normalize: bool = True) -> str:
        if normalize: img = self.normalize(img)
        str = pytesseract.image_to_string(
            image=img, lang="srp", config="--psm 8", timeout=5
        )
        return self.normalize_pyesseract_text(str)

    def read_line(self, img: MatLike, normalize: bool = True) -> str:
        if normalize: img = self.normalize(img)
        str = pytesseract.image_to_string(
            image=img, lang="srp", config="--psm 7", timeout=5
        )
        return self.normalize_pyesseract_text(str)

    def read_block(self, img: MatLike, normalize: bool = True) -> str:
        if normalize: img = self.normalize(img)
        str = pytesseract.image_to_string(
            image=img, lang="srp", config="--psm 6", timeout=5
        )
        return self.normalize_pyesseract_text(str)

    def prep_plain_text(self, img: MatLike, dark_v = 100, white_v = 150, max_sat = 90) -> MatLike:
        big = cv.resize(img, None, fx=2, fy=2, interpolation=cv.INTER_CUBIC)
        hsv = cv.cvtColor(big, cv.COLOR_BGR2HSV)
        S, V = hsv[..., 1], hsv[..., 2]

        # 1. outline = dark, hue/saturation ignored; 1px seal closes compression gaps
        k3 = np.ones((3, 3), np.uint8)
        dark = cv.dilate((V < dark_v).astype(np.uint8), kernel=k3)

        # 2. flood from the border through non-dark pixels; whatever stays unreached is enclosed by outline
        free = cv.copyMakeBorder(1 - dark, 1, 1, 1, 1, cv.BORDER_CONSTANT, value=1)
        ff = np.zeros((free.shape[0] + 2, free.shape[1] + 2), np.uint8)
        cv.floodFill(free, ff, (0, 0), 2)
        enclosed = free[1:-1, 1:-1] == 1

        # 3. letters = enclosed AND white; undo the seal
        letters = (enclosed & (V > white_v) & (S < max_sat)).astype(np.uint8) * 255
        letters = cv.dilate(letters, kernel=k3)

        # t = cv.threshold(letters, 0, 255, cv.THRESH_BINARY_INV)
        # cv.imshow("leteters", t)

        # 4. component filter: letter-sized, and not a blob sitting inside another blob
        # (the counter of о/в/а shows up as a blob when the background behind it is bright)
        h = big.shape[0]
        n, lab, stats, _ = cv.connectedComponentsWithStats(letters, 8)
        boxes = [(x, y, x + w, y + hh) for x, y, w, hh, _ in stats[1:]]
        keep = np.zeros_like(letters)
        for i, (x0, y0, x1, y1) in enumerate(boxes, start=1):
            hh, w = y1 - y0, x1 - x0
            if not (0.12 * h < hh < 0.9 * h and w < 2.0 * hh):
                continue
            inside_other = any(j != i and bx0 <= x0 and by0 <= y0 and bx1 >= x1 and by1 >= y1
                            for j, (bx0, by0, bx1, by1) in enumerate(boxes, start=1))
            if not inside_other:
                keep[lab == i] = 255

        return cv.GaussianBlur(cv.bitwise_not(keep), (3, 3), 0)
