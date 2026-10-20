import cv2 as cv, numpy as np
from ..geometry import BoxPos
from ..ocr.reader import ImageReader
from cv2.typing import MatLike
from dataclasses import dataclass, field
from .base import BaseGame
from typing import Any

@dataclass(kw_only=True)
class GameMojBroj(BaseGame):
    imreader: ImageReader
    player_answer_box = BoxPos(min_x=75, max_x=776, min_y=370, max_y=414)
    host_answer_box = BoxPos(min_x=188, max_x=664, min_y=414, max_y=456)
    target_boxes = {
        "digit_1": BoxPos(min_x=348, max_x=388, min_y=278, max_y=308),
        "digit_2": BoxPos(min_x=408, max_x=448, min_y=278, max_y=308),
        "digit_3": BoxPos(min_x=468, max_x=508, min_y=278, max_y=308),
    }
    game_value_boxes = {
        "digit_1": BoxPos(min_x=104, max_x=140, min_y=322, max_y=352),
        "digit_2": BoxPos(min_x=164, max_x=200, min_y=322, max_y=352),
        "digit_3": BoxPos(min_x=224, max_x=260, min_y=322, max_y=352),
        "digit_4": BoxPos(min_x=284, max_x=320, min_y=322, max_y=352),
        "digit_5": BoxPos(min_x=424, max_x=510, min_y=322, max_y=352),
        "digit_6": BoxPos(min_x=624, max_x=750, min_y=322, max_y=352),
    }
    blue_box=BoxPos(min_x=105, max_x=188, min_y=228, max_y=264)
    red_box=BoxPos(min_x=665, max_x=750, min_y=228, max_y=264)

    target: int | None = None
    available_no: list[int] | None = None
    host_answer: str | None = None
    player_answer: str | None = None

    def round_ended(self, img: MatLike) -> bool:
        return False

    def detect_board(self, img: MatLike) -> bool:
        return True

    def score_boxes(self):
        return self.blue_box, self.red_box

    def extract(self, img: MatLike):
        return

    def serialize(self) -> dict[str, Any]:
        return {}

    def round_end(self, frame: MatLike) -> bool:
        cropped = self.host_answer_box.crop(frame)
        hsvblue = cv.cvtColor(cropped, cv.COLOR_BGR2HSV)
        hue = hsvblue[:, :, 0]
        mean = round(np.mean(hue))
        print("MEAN VALUE:", mean)
        if self.last_computed_mean > 0 and mean < self.last_computed_mean:
            print("ROUND ENDED, SHOULD READ FROM FRAME")
        self.last_computed_mean = mean
        
        # for i, name in enumerate("HSV"):
        #     ch = hsvblue[:, :, i]
        #     print(name,"min",ch.min(),"max",ch.max(),"median",np.median(ch), "mean", np.mean(ch))

        return False

    # crop values from boxes and compare to static frame table
    def read_game_data(self, frame: MatLike):
        for key, box in self.target_boxes.items():
            cropped = box.crop(frame)
            cropped = self.imreader.normalize(cropped)
            # read = self.imreader.read_decimal(cropped)
            # print(read)
            # cv.imshow(key, cropped)
            # cv.waitKey(0)

        for key, box in self.game_value_boxes.items():
            cropped = box.crop(frame)
            cropped = self.imreader.normalize(cropped)
            # read = self.imreader.read_decimal(cropped)
            # print(read)
            # cv.imshow(key, cropped)
            # cv.waitKey(0)

        return

    # def read_host_answer(self, frame: MatLike):
    #     cropped = self.host_answer_box.crop(frame)
    #     return self.imreader.read_block(cropped)

    # def read_player_answer(self, frame: MatLike) -> str:
    #     cropped = self.player_answer_box.crop(frame)
    #     return self.imreader.read_block(cropped)