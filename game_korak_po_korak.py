import cv2, numpy as np
from slagalica import BoxPos, TextReader
from score import Score

class ClueBox:
    def __init__(self, reader: TextReader):
        self.clue_y_offset = 49
        self.total_clues = 7
        self.clue_box = BoxPos(min_x=80, max_x=656, min_y=40, max_y=80)
        self.clues: list[str] = list()
        self.image_reader = reader

    def adjust_next_clue_box_pos(self):
        self.clue_box.min_y += self.clue_y_offset
        self.clue_box.max_y += self.clue_y_offset

    def read_clues(self, img: cv2.typing.MatLike) -> list[str]:
        for id in range(self.total_clues):
            cropped = self.clue_box.crop(img)
            hsv = cv2.cvtColor(cropped, cv2.COLOR_BGR2HSV)
            for i in range(3):
                v = hsv[:, :, i]
                print(v.mean(), np.median(v), v.max(), v.min())

            self.adjust_next_clue_box_pos()
            text = self.image_reader.read_line(cropped)
            print("READ TEXT:", text)
            print("\n")
            
            cv2.imshow("frame", cropped)
            cv2.waitKey(0)

        self.clue_box.min_y = 40
        self.clue_box.max_y = 80

        return self.clues


ANSWER_BOX_VALUE_TRSH = 180

class GameKorakPoKorak:
    ## TODO: do not pass frame arg because this would bean that new class would need to be instantiated for every frame...
    def __init__(self, image_reader: TextReader):
        # total_rounds = 2
        # self.current_round = 0
        # self.rounds = [Round() for _ in range(total_rounds)]

        self.answer_box = BoxPos(min_x=198, max_x=656, min_y=400, max_y=440)
        self.score = Score(
            blue_box_pos=BoxPos(min_x=80, max_x=161, min_y=400, max_y=436),
            red_box_pos=BoxPos(min_x=688, max_x=770, min_y=400, max_y=436),
            image_reader=image_reader,
        )

        # self.started_at_msec = started_at_msec
        # self.answered_at_msec = ended_at_msec
        self.image_reader = image_reader
        self.clue_box = ClueBox(image_reader)
        self.ended_at_msec: float
        self.blue_score: int = 0
        self.red_score: int = 0
        self.is_board_detected = False
        self.player_1_pts = None
        self.player_2_pts = None

    def read_answer(self, frame: cv2.typing.MatLike) -> str:
        answer = self.image_reader.read_line(self.answer_box.crop(frame))
        return answer

    def is_board_present(self, img: cv2.typing.MatLike) -> bool:
        if not self.score.check_presence(img):
            print("NOT PRESENT?????????")
            return False

        print("GAME SOLVED, reading board" )
        # answer = self.read_answer(img)
        # print(answer)
        clues = self.clue_box.read_clues(img)
        print(clues)


        # if self.is_solved(img):
        #     print("GAME SOLVED, reading board" )
        #     answer = self.read_answer(img)
        #     print(answer)
        #     clues = self.clue_box.read_clues(img)
        #     print(clues)

        return True

    def is_solved(self, frame: cv2.typing.MatLike) -> bool:
        cropped = self.answer_box.crop(frame)
        hsv = cv2.cvtColor(cropped, cv2.COLOR_RGB2HSV)
        return np.mean(hsv[:, :, 2]) > ANSWER_BOX_VALUE_TRSH

    def is_ended(self, frame: cv2.typing.MatLike) -> bool:
        return True
