from cv2.typing import MatLike
from ..geometry import BoxPos
from ..ocr.reader import ImageReader
from dataclasses import dataclass, field
from .base import BaseGame
from typing import Any
import cv2 as cv, numpy as np
from .vars import SPOJNICE_HSV_BG_RANGE

@dataclass
class WordBox:
    box: BoxPos
    word: str | None = None
    pair: WordBox | None = None

@dataclass(kw_only=True)
class GameSpojnice(BaseGame):
    imreader: ImageReader
    blue_score_box = BoxPos(min_x=100, max_x=180, min_y=40, max_y=75)
    red_score_box = box=BoxPos(min_x=672, max_x=752, min_y=40, max_y=75)
    description_box = WordBox(box=BoxPos(min_x=200, max_x=650, min_y=35, max_y=76))
    left_column_boxes = [
        WordBox(box=BoxPos(min_x=101, max_x=401, min_y=91,  max_y=120)),
        WordBox(box=BoxPos(min_x=101, max_x=401, min_y=124, max_y=154)),
        WordBox(box=BoxPos(min_x=101, max_x=401, min_y=158, max_y=190)),
        WordBox(box=BoxPos(min_x=101, max_x=401, min_y=194, max_y=224)),
        WordBox(box=BoxPos(min_x=101, max_x=401, min_y=227, max_y=258)),
        WordBox(box=BoxPos(min_x=101, max_x=401, min_y=262, max_y=292)),
        WordBox(box=BoxPos(min_x=101, max_x=401, min_y=298, max_y=328)),
        WordBox(box=BoxPos(min_x=101, max_x=401, min_y=332, max_y=362)),
        WordBox(box=BoxPos(min_x=101, max_x=401, min_y=367, max_y=397)),
        WordBox(box=BoxPos(min_x=101, max_x=401, min_y=401, max_y=430)),
    ]
    right_column_boxes = [
        WordBox(box=BoxPos(min_x=452, max_x=750, min_y=91,  max_y=120)),
        WordBox(box=BoxPos(min_x=452, max_x=750, min_y=124, max_y=154)),
        WordBox(box=BoxPos(min_x=452, max_x=750, min_y=158, max_y=190)),
        WordBox(box=BoxPos(min_x=452, max_x=750, min_y=194, max_y=224)),
        WordBox(box=BoxPos(min_x=452, max_x=750, min_y=227, max_y=258)),
        WordBox(box=BoxPos(min_x=452, max_x=750, min_y=262, max_y=292)),
        WordBox(box=BoxPos(min_x=452, max_x=750, min_y=298, max_y=328)),
        WordBox(box=BoxPos(min_x=452, max_x=750, min_y=332, max_y=362)),
        WordBox(box=BoxPos(min_x=452, max_x=750, min_y=367, max_y=397)),
        WordBox(box=BoxPos(min_x=452, max_x=750, min_y=401, max_y=430)),
    ] 
    name = "Spojnice"
    _read_values: bool = False
    _total_rows = 10

    def score_boxes(self): return self.blue_score_box, self.red_score_box

    def read_words(self, img: MatLike):
        self.description_box.word = self.imreader.read_line(self.description_box.box.crop(img))

        for lw in self.right_column_boxes:
            lw.word = self.imreader.read_line(lw.box.crop(img))

        for rw in self.left_column_boxes:
            rw.word = self.imreader.read_line(rw.box.crop(img))

        self._read_values = True

    def is_connected(self, crop: MatLike) -> float:
        crop = cv.cvtColor(crop, cv.COLOR_BGR2HSV)
        mask = cv.inRange(crop, SPOJNICE_HSV_BG_RANGE[0], SPOJNICE_HSV_BG_RANGE[1])
        share = cv.countNonZero(mask) / mask.size
        return share == 0.0
 
    def is_round_end_frame(self, img: MatLike) -> bool:
        if not self._read_values: self.read_words(img)
        pair_count = 0

        for rw in self.right_column_boxes:
            if rw.pair: pair_count += 1

            if rw.pair is None and self.is_connected(rw.box.crop(img)):
                for lw in self.left_column_boxes:
                    if lw.pair is None and self.is_connected(lw.box.crop(img)):
                        rw.pair = lw
                        lw.pair = rw
                        pair_count += 1

        # print("PAIR COUNT CHECK", pair_count, pair_count == self._total_rows)
        return pair_count == self._total_rows

    #  assertions
    def read_from_frame(self, img: MatLike):
        return

    def clear_state(self):
        self.description_box.word = None
        self._read_values = False
        for i in range(self._total_rows):
            self.right_column_boxes[i].word = None
            self.right_column_boxes[i].pair = None
            self.left_column_boxes[i].word = None
            self.left_column_boxes[i].pair = None
        return 

    def serialize(self) -> dict[str, Any]:
        pairs: list[list[str]] = []
        for lbox in self.left_column_boxes:
            word = lbox.word
            pair = lbox.pair.word
            pairs.append([word, pair])

        return {
            "description": self.description_box.word,
            "pairs": pairs
        }

    def close(self): return