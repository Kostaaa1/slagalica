import cv2
from slagalica import BoxPos
from score import Score, ImageReader
from cv2.typing import MatLike

class GameSpojnice():
    def __init__(self, image_reader: ImageReader):
        self.score = self.score = Score(
            blue_score_box=BoxPos(min_x=100, max_x=180, min_y=40, max_y=75),
            red_score_box=BoxPos(min_x=672, max_x=752, min_y=40, max_y=75),
            image_reader=image_reader
        )
        self.answer_box = BoxPos(min_x=198, max_x=656, min_y=400, max_y=440)

    def is_board_present(self, img: MatLike) -> bool:
        if not self.score.check_presence(img):
            return False
        return True