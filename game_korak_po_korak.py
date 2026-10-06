import cv2, numpy as np
from slagalica import TargetBox, BoxPos, TextReader
from round import Round
from score import Score

class ClueBox:
    def __init__(self):
        self.clue_y_offset = 49
        self.clue_total = 7
        self.clue_min_y = 40
        self.clue_max_y = 80
        self.clue_min_x = 80
        self.clue_max_x = 656

    def clue_adjust_next_box_pos(self):
        self.clue_min_y += self.clue_y_offset
        self.clue_max_y += self.clue_y_offset

    def crop_next_box_img(self, img):
        return img[
            self.clue_min_y:self.clue_max_y, 
            self.clue_min_x:self.clue_max_x,
        ]

    def crop_img_boxes(self, img: cv2.typing.MatLike) -> list[cv2.typing.MatLike]:
        imgs = list()
        for _ in range(self.clue_total):
            cropped = self.crop_next_box_img(img) 
            imgs.append(cropped)
            self.clue_adjust_next_box_pos()
        return imgs

class GameKorakPoKorak:
    ## TODO: do not pass frame arg because this would bean that new class would need to be instantiated for every frame...
    def __init__(self, img: cv2.typing.MatLike, started_at_msec: float, ended_at_msec: float, reader: TextReader):
        self.__initilize_rounds__()
        self.__initialize_answer_box__()
        self.score = Score(
            blue_box_pos=BoxPos(min_x=80, max_x=161, min_y=400, max_y=436),
            red_box_pos=BoxPos(min_x=688, max_x=770, min_y=400, max_y=436),
            image_reader=reader
        )

        if not self.image_contains_game_board(img):
            raise ValueError("img does not containt the board")

        self.clue_box = ClueBox()
        self.started_at_msec = started_at_msec
        self.answered_at_msec = ended_at_msec
        self.ended_at_msec: float
        self.blue_score: int = 0
        self.red_score: int = 0
        self.is_board_detected = False
        self.player_1_pts = None
        self.player_2_pts = None
      
    def __initialize_answer_box__(self):
        self.answer_box = TargetBox(
            box_pos=BoxPos(min_x=198, max_x=656, min_y=400, max_y=440),
            box_bg_rgb=(255, 255, 255),
        )

    def __initilize_rounds__(self):
        total_rounds = 2
        self.current_round = 1
        self.rounds = [Round() for _ in range(total_rounds)]

    def image_contains_game_board(self, img: cv2.typing.MatLike) -> bool:
        if not self.score.check_presence(img):
            return False

        return True

    def is_solved(self, img: cv2.typing.MatLike) -> bool:
        return False

    def goal_img(self, mat: cv2.typing.MatLike) -> cv2.typing.MatLike:
        pos = self.answer_box.box_pos
        cropped_goal = mat[
            pos.min_y:pos.max_y, 
            pos.min_x:pos.max_x,
        ]
        cv2.imshow("cropped_goal", cropped_goal)
        what = cropped_goal.reshape(-1, 3)
        cv2.imshow("reshapped", what)
        print("WHAT:", what)
        b, g, r, = cropped_goal.reshape(-1, 3).mean(axis=0)
        rgb = (int(r), int(g), int(b))
        print("RGB", rgb)
        if cv2.waitKey(0) & 0xFF == ord('q'):
            cv2.destroyAllWindows()
        return cropped_goal

    def is_ended(self, img: cv2.typing.MatLike) -> bool:
        _ = img
        return True

