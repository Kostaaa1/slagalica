from dataclasses import dataclass, field, InitVar
import cv2, numpy as np
from slagalica import BoxPos, TextReader

def parse_score(score: str) -> int:
    score = score.strip()

    if not score:
        raise ValueError(f"Failed to read score from frame: got empty string: got={score}")

    if not score.isdecimal():
        raise ValueError("Failed to read score from frame: got non-decimal number: got={score}")

    return int(score)

@dataclass
class Score:
    blue_box_pos: BoxPos
    red_box_pos: BoxPos 
    image_reader: TextReader
    blue_player_name: str = ""
    red_player_name: str = ""

    def score_images(self, img: cv2.typing.MatLike):
        blue_pos = self.blue_box_pos
        blue_score_img = img[
            blue_pos.min_y:blue_pos.max_y, 
            blue_pos.min_x:blue_pos.max_x,
        ]
        red_pos = self.red_box_pos
        red_score_img = img[
            red_pos.min_y:red_pos.max_y, 
            red_pos.min_x:red_pos.max_x,
        ]
        return (blue_score_img, red_score_img)

    def check_presence(self, img: cv2.typing.MatLike) -> bool:
        blue_score_img, red_score_img = self.score_images(img)

        # blue_score, red_score = self.read_scores(blue_score_img, red_score_img)
        # print("\nBLUE SCORE")

        hsvblue = cv2.cvtColor(blue_score_img, cv2.COLOR_BGR2HSV)
        for i, name in enumerate("HSV"):
            ch = hsvblue[:, :, i]
            print(
                name, 
                "min", ch.min(), 
                "median", np.median(ch), 
                "max", ch.max(), 
                # "unique - return counts", np.unique(ch, return_counts=True),
            )

        print("\nRED SCORE")
        hsvblue = cv2.cvtColor(red_score_img, cv2.COLOR_BGR2HSV)
        for i, name in enumerate("HSV"):
            ch = hsvblue[:, :, i] 
            print(
                name, 
                "min", ch.min(), 
                "median", np.median(ch), 
                "max", ch.max(), 
                # "unique - return counts", np.unique(ch, return_counts=True),
            )

        return True

    def read_scores(self, blue_score_img: cv2.typing.MatLike, red_score_img: cv2.typing.MatLike):
        # blue_score_img, red_score_img = self.score_images(img) 
        blue_score = parse_score(self.image_reader.image_to_string(blue_score_img))
        red_score = parse_score(self.image_reader.image_to_string(red_score_img))
        return blue_score, red_score

    # def winner(self, img: cv2.typing.MatLike):
    #     blue_score, red_score = self.read_scores(img)
    #     if blue_score > red_score:
    #     if blue_score < red_score:
    #     if blue_score == red_scoe: