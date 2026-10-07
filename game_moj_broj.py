import cv2, numpy as np
from slagalica import BoxPos
from score import Score, TextReader

class GameMojBroj:
    def __init__(self, frame: cv2.typing.MatLike, image_reader: TextReader):
        self.player_answer_box = BoxPos(min_x=75, max_x=776, min_y=366, max_y=414)
        self.host_answer_box = BoxPos(min_x=188, max_x=664, min_y=414, max_y=456)
        self.score = self.score = Score(
            blue_box_pos=BoxPos(min_x=105, max_x=187, min_y=228, max_y=264),
            red_box_pos=BoxPos(min_x=665, max_x=750, min_y=228, max_y=264),
            image_reader=image_reader
        )
        self.image_reader = image_reader

        if not self.frame_contains_board(frame):
            raise ValueError("Frame does not containt the board")

        host = self.read_host_answer(frame)
        print(host)
        player = self.read_player_answer(frame)
        print(player)

    def frame_contains_board(self, frame: cv2.typing.MatLike) -> bool:
        if not self.score.check_presence(frame):
            return False

        return True

    def read_host_answer(self, frame: cv2.typing.MatLike):
        cropped = self.host_answer_box.crop(frame)
        return self.image_reader.read_block(cropped)

    def read_player_answer(self, frame: cv2.typing.MatLike) -> str:
        cropped = self.player_answer_box.crop(frame)
        return self.image_reader.read_block(cropped)