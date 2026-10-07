import re, cv2, numpy as np
from slagalica import BoxPos
from score import Score, TextReader

class GameKoZnaZna:
    def __init__(self, frame: cv2.typing.MatLike, image_reader: TextReader):
        self.score = self.score = Score(
            blue_box_pos=BoxPos(min_x=280, max_x=380, min_y=220, max_y=262),
            red_box_pos=BoxPos(min_x=474, max_x=572, min_y=220, max_y=262),
            image_reader=image_reader
        )
        self.answer_box = BoxPos(min_x=280, max_x=380, min_y=220, max_y=262)
        
        if not self.frame_contains_board(frame):
            raise ValueError("Frame does not containt the board")
    
    def frame_contains_board(self, img: cv2.typing.MatLike) -> bool:
        if not self.score.check_presence(img):
            return False
        
        return True