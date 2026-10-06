import re, cv2, numpy as np
from slagalica import BoxPos
from score import Score, TextReader

class GameSkocko:
    def __init__(self, frame: cv2.typing.MatLike, started_at_msec: float, ended_at_msec: float, image_reader: TextReader):
        # Left click event captured: X=671 Y=231
        # Left click event captured: X=767 Y=231
        # Left click event captured: X=670 Y=267
        # Left click event captured: X=767 Y=269
        # Left click event captured: X=671 Y=284
        # Left click event captured: X=768 Y=284
        # Left click event captured: X=669 Y=323
        # Left click event captured: X=768 Y=324

        self.score = self.score = Score(
            blue_box_pos=BoxPos(min_x=280, max_x=380, min_y=220, max_y=258),
            red_box_pos=BoxPos(min_x=474, max_x=572, min_y=220, max_y=258),
            image_reader=image_reader
        )

        if not self.frame_contains_board(frame):
            raise ValueError("Frame does not containt the board")
    
    def frame_contains_board(self, img: cv2.typing.MatLike) -> bool:
        if not self.score.check_presence(img):
            return False
        
        return True