import cv2 as cv, numpy as np
from ..geometry import BoxPos 
from ..ocr.reader import ImageReader
from .score import Score
from cv2.typing import MatLike
from dataclasses import dataclass, field
from .base import BaseGame
from typing import Any

class ClueBox:
    def __init__(self, reader: ImageReader):
        self.clue_y_offset = 49
        self.total_clues = 7
        self.clue_box = BoxPos(min_x=80, max_x=656, min_y=42, max_y=80)
        self.clues: list[str] = list()
        self.imreader = reader

    def adjust_next_clue_box_pos(self):
        self.clue_box.min_y += self.clue_y_offset
        self.clue_box.max_y += self.clue_y_offset

    def read_clues(self, img: MatLike) -> list[str]:
        for id in range(self.total_clues - len(self.clues)):
            cropped = self.clue_box.crop(img)

            hsv = cv.cvtColor(cropped, cv.COLOR_BGR2HSV)
            mask = cv.inRange(hsv, np.array([0, 0, 180]), np.array([179, 80, 255]))
            share = cv.countNonZero(mask) / mask.size

            if share == 0.0:
                break

            clue = self.imreader.read_line(cropped)
            assert clue, "clue must not be empty string"

            self.clues.append(clue)
            self.adjust_next_clue_box_pos()

        return self.clues

@dataclass(kw_only=True)
class GameKorakPoKorak(BaseGame):
    imreader: ImageReader
    name = "Korak po korak"
    clue_box: ClueBox = field(init=False)
    answer_box = BoxPos(min_x=198, max_x=656, min_y=400, max_y=440)
    blue_score = 0
    red_score = 0
    answer = ""
    clues = []
    blue_box=BoxPos(min_x=80, max_x=161, min_y=400, max_y=436)
    red_box=BoxPos(min_x=688, max_x=770, min_y=400, max_y=436)

    ## TODO: do not pass frame arg because this would bean that new class would need to be instantiated for every frame...
    def __post_init__(self):
        self.clue_box = ClueBox(self.imreader)

    def detect_board(self, img: MatLike) -> bool:
        if self.is_solved(img):
            clues = self.clue_box.read_clues(img)
            if len(clues) != 7:
                return False

            answer = self.read_answer(img)
            print("Korak po korak", answer)
            # blue, red = self.score_box.read(img)
            # print(f"Final data: answer={answer} Blue score={blue} Red score={red} Clues={clues}",)

        return True

    # checks the HSV value of background color change of answer box. if answer is present the value exceeds the thresh
    def is_solved(self, frame: MatLike) -> bool:
        ANSWER_BOX_VALUE_THRESH = 180
        cropped = self.answer_box.crop(frame)
        hsv = cv.cvtColor(cropped, cv.COLOR_RGB2HSV)
        return np.mean(hsv[:, :, 2]) > ANSWER_BOX_VALUE_THRESH

    def score_boxes(self):
        return self.blue_box, self.red_box

    def round_ended(self, img: MatLike) -> bool:
        return False

    def extract(self, img: MatLike):
        return

    def serialize(self) -> dict[str, Any]:
        return {}

    def read_answer(self, frame: MatLike):
        if not self.answer:
            self.answer = self.imreader.read_line(self.answer_box.crop(frame))