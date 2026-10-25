import cv2 as cv, numpy as np
from ..geometry import BoxPos 
from ..ocr.reader import ImageReader
from cv2.typing import MatLike
from dataclasses import dataclass, field
from .base import BaseGame
from typing import Any
from ..utils.util import get_white_px_share,imshow

class ClueBox:
    def __init__(self):
        # Y OFFSET between boxes = 49
        self.total_clues = 7
        self.boxes: list[BoxPos] = [
            BoxPos(min_x=80, max_x=656, min_y=42, max_y=80), 
            BoxPos(min_x=80, max_x=656, min_y=91, max_y=129),
            BoxPos(min_x=80, max_x=656, min_y=140, max_y=178),
            BoxPos(min_x=80, max_x=656, min_y=189, max_y=227),
            BoxPos(min_x=80, max_x=656, min_y=238, max_y=276),
            BoxPos(min_x=80, max_x=656, min_y=287, max_y=325),
            BoxPos(min_x=80, max_x=656, min_y=336, max_y=374),
        ]

    # TODO: momoize detected boxes
    def detect_white_px_in_box(self, img: MatLike, box: BoxPos) -> bool:
        crop = box.crop(img)
        share = get_white_px_share(crop)
        return share > 0

    def detect_text_in_clue_boxes(self, img: MatLike) -> bool:
        return all(self.detect_white_px_in_box(img, box) for box in self.boxes)

    def read_clues(self, img: MatLike, imreader: ImageReader) -> list[str]:
        clues: list[str] = list()
        for i, box in enumerate(self.boxes):
            assert self.detect_white_px_in_box(img, box), f"Clue has been read before detecting all clues: {i} box was empty?"
            clue = imreader.read_line(box.crop(img))
            assert clue, "clue must not be empty string"
            clues.append(clue)

        assert len(clues) == self.total_clues, "clues must have 7 values"
        return clues

@dataclass(kw_only=True)
class GameKorakPoKorak(BaseGame):
    imreader: ImageReader
    clue_box: ClueBox = field(default_factory=ClueBox)
    # y 402-436 leaves out the white box border at y=439, tesseract reads the border line as text
    answer_box = BoxPos(min_x=198, max_x=656, min_y=402, max_y=436)
    blue_score_box=BoxPos(min_x=80, max_x=161, min_y=400, max_y=436)
    red_score_box=BoxPos(min_x=688, max_x=770, min_y=400, max_y=436)
    target_word: str | None = None
    name = "Korak po korak"
    clues: list[str] = field(default_factory=list[str])

    # checks the HSV value of background color change of answer box. if answer is present the value exceeds the thresh
    def detect_text_in_answer_box(self, img: MatLike) -> bool:
        ANSWER_BOX_VALUE_THRESH = 180
        cropped = self.answer_box.crop(img)
        hsv = cv.cvtColor(cropped, cv.COLOR_BGR2HSV)
        return np.mean(hsv[:, :, 2]) > ANSWER_BOX_VALUE_THRESH

    def score_boxes(self):
        return self.blue_score_box, self.red_score_box

    # TODO: add detection if the game ended
    def is_game_end_frame(self, img: MatLike) -> bool:
        ended = self.detect_text_in_answer_box(img) and self.clue_box.detect_text_in_clue_boxes(img)
        return ended

    def detect_board(self, img: MatLike) -> bool:
        return True

    def read_from_frame(self, img: MatLike):
        answer = self.imreader.normalize(self.answer_box.crop(img))
        self.target_word = self.imreader.read_line(answer, normalize=False)
        self.clues = self.clue_box.read_clues(img, self.imreader)
        (imshow("frame", clue.crop(img)) for clue in self.clue_box.boxes)

    def serialize(self) -> dict[str, Any]:
        return {
            "target_word": self.target_word,
            "clues": self.clues,
        }