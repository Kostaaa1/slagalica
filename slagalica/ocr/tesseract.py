import cv2 as cv, pytesseract, re
from cv2.typing import MatLike
from pathlib import Path
from dataclasses import dataclass, field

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