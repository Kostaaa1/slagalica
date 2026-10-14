import cv2, numpy as np
from slagalica import BoxPos
from score import Score, ImageReader
from cv2.typing import MatLike

class GameSkocko():
    def __init__(self, image_reader: ImageReader):
        self.score = self.score = Score(
            blue_score_box=BoxPos(min_x=670, max_x=768, min_y=230, max_y=270),
            red_score_box=BoxPos(min_x=670, max_x=768, min_y=284, max_y=324),
            image_reader=image_reader,
        )
        self.answer_box = BoxPos(min_x=198, max_x=656, min_y=400, max_y=440)

    def is_board_present(self, img: MatLike) -> bool:
        if not self.score.check_presence(img):
            return False

        return True