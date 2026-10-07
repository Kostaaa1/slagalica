import re, cv2, numpy as np
from slagalica import BoxPos
from score import Score, TextReader

class GameMojBroj:
    def __init__(self, frame: cv2.typing.MatLike, image_reader: TextReader):
        self.score = self.score = Score(
            blue_box_pos=BoxPos(min_x=105, max_x=187, min_y=228, max_y=264),
            red_box_pos=BoxPos(min_x=665, max_x=750, min_y=228, max_y=264),
            image_reader=image_reader
        )
        self.player_answer_box = BoxPos(min_x=198, max_x=656, min_y=400, max_y=440)
        self.host_answer_box = BoxPos(min_x=190, max_x=664, min_y=418, max_y=460)

        if not self.frame_contains_board(frame):
            raise ValueError("Frame does not containt the board")

    def frame_contains_board(self, img: cv2.typing.MatLike) -> bool:
        if not self.score.check_presence(img):
            return False

        return True