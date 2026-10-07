import cv2
from slagalica import BoxPos
from score import Score, TextReader

class GameSpojnice:
    def __init__(self, frame: cv2.typing.MatLike, image_reader: TextReader):
        self.score = self.score = Score(
            blue_box_pos=BoxPos(min_x=100, max_x=180, min_y=40, max_y=75),
            red_box_pos=BoxPos(min_x=672, max_x=752, min_y=40, max_y=75),
            image_reader=image_reader
        )
        self.answer_box = BoxPos(min_x=198, max_x=656, min_y=400, max_y=440)

        if not self.frame_contains_board(frame):
            raise ValueError("Frame does not containt the board")
    
    def frame_contains_board(self, img: cv2.typing.MatLike) -> bool:
        if not self.score.check_presence(img):
            return False
        
        return True