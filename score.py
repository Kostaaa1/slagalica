from dataclasses import dataclass
import cv2, numpy as np
from slagalica import BoxPos, TextReader

@dataclass
class Score:
    blue_box_pos: BoxPos
    red_box_pos: BoxPos
    image_reader: TextReader
    blue_player_name: str = ""
    red_player_name: str = ""

    def check_presence(self, img: cv2.typing.MatLike) -> bool:
        blue_score_img = self.blue_box_pos.crop(img)
        red_score_img = self.red_box_pos.crop(img)

        blue_score, red_score = self.read_scores(blue_score_img, red_score_img)
        print(f"Round score: Blue={blue_score} - Red={red_score}")

        print("BLUE HSV")
        hsvblue = cv2.cvtColor(blue_score_img, cv2.COLOR_BGR2HSV)
        for i, name in enumerate("HSV"):
            ch = hsvblue[:, :, i]
            print(name,"min",ch.min(),"max",ch.max())

        print("RED HSV")
        hsvblue = cv2.cvtColor(red_score_img, cv2.COLOR_BGR2HSV)
        for i, name in enumerate("HSV"):
            ch = hsvblue[:, :, i]
            print(name,"min",ch.min(),"max",ch.max())

        return True

    def read_scores(self, blue_score: cv2.typing.MatLike, red_score: cv2.typing.MatLike):
        blue = self.image_reader.read_decimal(blue_score)
        red = self.image_reader.read_decimal(red_score)
        return blue, red