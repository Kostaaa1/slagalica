import cv2 as cv, pytesseract, re
from cv2.typing import MatLike
from pathlib import Path
from dataclasses import dataclass, field

@dataclass
class PytesseractReader:
    debug_mode: bool 
    count = 0
    write_dir_path = None

    def set_write_dir_path(self, write_dir_path: Path):
        self.write_dir_path = write_dir_path

    # tesseract is trained on white background and dark texts, so we need to normalize every image
    # so we can increase the chances of reading the text from the image
    def normalize(self, img: MatLike) -> MatLike:
        # GRAYSCALE - convert image to great scale so we can 
        img = cv.cvtColor(img, cv.COLOR_BGR2GRAY) 

        # UPLSCALE - we upscale - doubling the size.
        # fx, fy are used for scaling (2 is doubling the image size)
        # since we are upscalling we need to define mode how new pixels will be calculated
        # INTER_CUBIC calculates smooth curve in 4x4 neighbour pixels, giving sharp edges. alternative is INTER_LANCZOS4 (slower)
        img = cv.resize(img, None, fx=2, fy=2, interpolation=cv.INTER_CUBIC) 

        # THRESHOLD - if pixel > threshold the set maxval (255) value, if pixel < threshold use 0
        # OTSU option comepletely ignores the set threshold value, and calculates it
        _, img = cv.threshold(img, 0, 255, cv.THRESH_BINARY | cv.THRESH_OTSU)

        # FORCE WHITE BACKGROUND WITH WHITE TEXT
        # checking average pixel color: dark = <= 127 | white > 127
        # if <= 127 then we inverse colors to get what tesseract expects
        # mean = img.mean()
        if img.mean() <= 127:
            img = cv.bitwise_not(img)

        # add padding - white border
        img = cv.copyMakeBorder(img, 20, 20, 20, 20, cv.BORDER_CONSTANT, value=255)

        filename = f"frame_{self.count}.png"

        if self.debug_mode:
            cv.imshow(filename, img)
            cv.waitKey(0)

        # save image if frames_dir specified
        if self.write_dir_path:
            self.count+=1
            cv.imwrite(self.write_dir_path / filename, img)

        return img

    def normalize_pyesseract_text(self, text: str) -> str:
        return re.sub(r"[\x00-\x1f\x7f]", "", text).strip()

    def selectROI(self, img: MatLike):
        boxes = cv.selectROIs("Draw boxes", img, showCrosshair=False)
        cv.destroyAllWindows()
        for i, (x, y, w, h) in enumerate(boxes):
            print(f"box {i}: crop={w}:{h}:{x}:{y}")

    def read_decimal(self, img: MatLike) -> int:
        img = self.normalize(img)
        str = pytesseract.image_to_string(
            image=img,
            lang="eng",
            config="--psm 6 -c tessedit_char_whitelist=0123456789",
            timeout=5,
        )
        return int(self.normalize_pyesseract_text(str))

    def read_char(self, img: MatLike) -> str:
        img = self.normalize(img)
        str = pytesseract.image_to_string(
            image=img, lang="srp", config="--psm 10", timeout=5
        )
        return self.normalize_pyesseract_text(str)

    def read_word(self, img: MatLike) -> str:
        img = self.normalize(img)
        str = pytesseract.image_to_string(
            image=img, lang="srp", config="--psm 8", timeout=5
        )
        return self.normalize_pyesseract_text(str)

    def read_line(self, img: MatLike) -> str:
        img = self.normalize(img)
        str = pytesseract.image_to_string(
            image=img, lang="srp", config="--psm 7", timeout=5
        )
        return self.normalize_pyesseract_text(str)

    def read_block(self, img: MatLike) -> str:
        img = self.normalize(img)
        str = pytesseract.image_to_string(
            image=img, lang="srp", config="--psm 6", timeout=5
        )
        return self.normalize_pyesseract_text(str)