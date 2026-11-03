import cv2 as cv, pytesseract, re, shlex
from cv2.typing import MatLike
from dataclasses import dataclass
from typing import Any
from ..utils.util import crl_to_lat

SRP_WHITELIST = "АБВГДЂЕЖЗИЈКЛЉМНЊОПРСТЋУФХЦЧЏШабвгдђежзијклљмнњопрстћуфхцчџш0123456789 .,?!:;\"'()-„“”…–"
SRP_WHITELIST_CONFIG = f"-c tessedit_char_whitelist={shlex.quote(SRP_WHITELIST)}"

@dataclass
class PytesseractReader:
    debug_mode: bool 
    convert_to_lat: bool = True

    # TODO: should flag low confident words so we can revisit
    def parse_tesseract_data(self, data: dict[str, list[Any]]) -> str:
        conf = data["conf"]
        letters: list[str] = []

        needs_revisit: bool = False
        for i, letter in enumerate(data["text"]):
            if conf[i] == -1: continue
            if conf[i] < 80: needs_revisit = True
            letters.append(letter)

        _ = needs_revisit
        # if needs_revisit: print(f"Not confident about reading: {data}")

        return " ".join(letters).upper()

    def normalize_tesseract_data(self, text: str) -> str:
        return re.sub(r"[\x00-\x1f\x7f]", "", text).strip()

    # for white text on a colored background (e.g. korak po korak answer box on light blue).
    # gray + otsu fails there because the background is as bright as the text, but only white
    # is high in all 3 channels, so threshold the min channel instead
    def transform_image(self, img: MatLike) -> MatLike:
        # basically its just getting the min values across b,g,r channels, which results with dark background.
        # since the text is white and has high values over b,g,r channels, it remains on the image
        b, g, r = cv.split(img)
        img = cv.min(cv.min(b, g), r)

        _, img = cv.threshold(img, 160, 255, cv.THRESH_BINARY_INV)

        # resize the image, double its size
        img = cv.resize(img, None, fx=2, fy=2, interpolation=cv.INTER_NEAREST)
        # add white padding for easier reading
        img = cv.copyMakeBorder(img, 20, 20, 20, 20, cv.BORDER_CONSTANT, value=255)

        # thicken dark pixels (text pixels)
        kernel = cv.getStructuringElement(cv.MORPH_RECT, (2, 2))
        img = cv.erode(img, kernel, iterations=1)

        return img

    def read_decimal(self, img: MatLike, transform: bool = True) -> str:
        if transform: img = self.transform_image(img)
        s = pytesseract.image_to_string(
            image=img,
            lang="eng",
            config="--psm 6 -c tessedit_char_whitelist=0123456789+-",
            timeout=5,
        )
        return self.normalize_tesseract_data(s)

    def read_math_expression(self, img: MatLike, transform: bool = True) -> str:
        if transform: img = self.transform_image(img)
        s = pytesseract.image_to_string(
            image=img,
            lang="eng",
            config="--psm 6 -c tessedit_char_whitelist=0123456789/*+-()=",
            timeout=5,
        )
        return self.normalize_tesseract_data(s)

    def read_word(self, img: MatLike, transform: bool = True) -> str:
        if transform: img = self.transform_image(img)
        data = pytesseract.image_to_data(
            image=img, 
            lang="srp", 
            config=f"--psm 8 {SRP_WHITELIST_CONFIG}", 
            timeout=5,
            output_type=pytesseract.Output.DICT,
        )
        s = self.parse_tesseract_data(data)
        s = self.normalize_tesseract_data(s)
        if self.convert_to_lat: s = crl_to_lat(s)
        return s

    def read_line(self, img: MatLike, transform: bool = True) -> str:
        if transform: img = self.transform_image(img)
        data = pytesseract.image_to_data(
            image=img, 
            lang="srp", 
            config=f"--psm 6 {SRP_WHITELIST_CONFIG}", 
            timeout=5,
            output_type=pytesseract.Output.DICT,
        )
        s = self.parse_tesseract_data(data)
        s = self.normalize_tesseract_data(s)
        if self.convert_to_lat: s = crl_to_lat(s)
        return s

    def read_block(self, img: MatLike, transform: bool = True) -> str:
        if transform: img = self.transform_image(img)

        data = pytesseract.image_to_data(
            image=img, 
            lang="srp", 
            config=f"--psm 6 {SRP_WHITELIST_CONFIG}", 
            timeout=5,
            output_type=pytesseract.Output.DICT,
        )
        s = self.parse_tesseract_data(data)
        s = self.normalize_tesseract_data(s)
        if self.convert_to_lat: s = crl_to_lat(s)
        return s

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
