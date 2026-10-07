import re, cv2, numpy as np
from slagalica import BoxPos
from score import Score, TextReader

class GameSlagalica:
    def __init__(self, frame: cv2.typing.MatLike, image_reader: TextReader):
        self.score = self.score = Score(
            blue_box_pos=BoxPos(min_x=280, max_x=380, min_y=220, max_y=258),
            red_box_pos=BoxPos(min_x=474, max_x=572, min_y=220, max_y=258),
            image_reader=image_reader
        )
        self.current_round = 0
        self.blue_player_answer: str | None = None
        self.red_player_answer: str | None = None
        self.host_answer: str | None = None
        self.player_answer_box = BoxPos(min_x=64, max_x=790, min_y=340, max_y=374)
        self.host_answer_box = BoxPos(min_x=64, max_x=790, min_y=390, max_y=424)
           
        if not self.frame_contains_board(frame):
            raise ValueError("Frame does not containt the board")
    
    def frame_contains_board(self, img: cv2.typing.MatLike) -> bool:
        if not self.score.check_presence(img):
            return False
        
        return True