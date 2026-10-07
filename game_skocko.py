import re, cv2, numpy as np
from slagalica import BoxPos
from score import Score, TextReader

class GameSkocko:
    def __init__(self, frame: cv2.typing.MatLike, image_reader: TextReader):
        self.score = self.score = Score(
            blue_box_pos=BoxPos(min_x=670, max_x=768, min_y=230, max_y=270),
            red_box_pos=BoxPos(min_x=670, max_x=768, min_y=284, max_y=324),
            image_reader=image_reader
        )
        self.answer_box = BoxPos(min_x=198, max_x=656, min_y=400, max_y=440)

        if not self.frame_contains_board(frame):
            raise ValueError("Frame does not containt the board")
    
    def frame_contains_board(self, img: cv2.typing.MatLike) -> bool:
        if not self.score.check_presence(img):
            return False

        return True