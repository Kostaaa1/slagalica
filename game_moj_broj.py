import cv2, numpy as np
from slagalica import BoxPos
from score import Score, TextReader

class GameMojBroj:
    def __init__(self, image_reader: TextReader):
        self.image_reader = image_reader

        self.player_answer_box = BoxPos(min_x=75, max_x=776, min_y=370, max_y=414)
        self.host_answer_box = BoxPos(min_x=188, max_x=664, min_y=414, max_y=456)
        self.target_boxes = {
            "digit_1": BoxPos(min_x=348, max_x=388, min_y=278, max_y=308),
            "digit_2": BoxPos(min_x=408, max_x=448, min_y=278, max_y=308),
            "digit_3": BoxPos(min_x=468, max_x=508, min_y=278, max_y=308),
        }
        self.game_value_boxes = {
            "digit_1": BoxPos(min_x=104, max_x=140, min_y=322, max_y=352),
            "digit_2": BoxPos(min_x=164, max_x=200, min_y=322, max_y=352),
            "digit_3": BoxPos(min_x=224, max_x=260, min_y=322, max_y=352),
            "digit_4": BoxPos(min_x=284, max_x=320, min_y=322, max_y=352),
            "digit_5": BoxPos(min_x=424, max_x=510, min_y=322, max_y=352),
            "digit_6": BoxPos(min_x=624, max_x=750, min_y=322, max_y=352),
        }
        self.score = self.score = Score(
            blue_box_pos=BoxPos(min_x=105, max_x=188, min_y=228, max_y=264),
            red_box_pos=BoxPos(min_x=665, max_x=750, min_y=228, max_y=264),
            image_reader=image_reader
        )
        self.last_computed_mean = 0
        self.current_round = 0

        # print("RED HSV")
        # hsvblue = cv2.cvtColor(red_score_img, cv2.COLOR_BGR2HSV)
        # for i, name in enumerate("HSV"):
        #     ch = hsvblue[:, :, i]
        #     print(name,"min",ch.min(),"max",ch.max())
        # if not self.frame_contains_board(frame):
        #     raise ValueError("Frame does not containt the board")

        ############
        # self.read_from_last_frame(frame)
        # host = self.read_host_answer(frame)
        # print(host)
        # player = self.read_player_answer(frame)
        # print(player)

    # def round_started(self, frame: cv2.typing.MatLike) -> bool:
    #     return False

    def is_board_present(self, img: cv2.typing.MatLike) -> bool:
        if not self.score.check_presence(img):
            return False

        return True

    def round_end(self, frame: cv2.typing.MatLike) -> bool:
        cropped = self.host_answer_box.crop(frame)
        hsvblue = cv2.cvtColor(cropped, cv2.COLOR_BGR2HSV)
        huematrix = hsvblue[:, :, 0]
        mean = round(np.mean(huematrix))
        print("MEAN VALUE:", mean)
        if self.last_computed_mean > 0 and mean < self.last_computed_mean:
            print("ROUND ENDED, SHOULD READ FROM FRAME")
        self.last_computed_mean = mean
        
        # for i, name in enumerate("HSV"):
        #     ch = hsvblue[:, :, i]
        #     print(name,"min",ch.min(),"max",ch.max(),"median",np.median(ch), "mean", np.mean(ch))

        return False

    # crop values from boxes and compare to static frame table
    def read_game_data(self, frame: cv2.typing.MatLike):
        for key, box in self.target_boxes.items():
            cropped = box.crop(frame)
            cropped = self.image_reader.normalize(cropped)
        #     # read = self.image_reader.read_decimal(cropped)
        #     # print(read)
            cv2.imshow(key, cropped)
            cv2.waitKey(0)

        for key, box in self.game_value_boxes.items():
            cropped = box.crop(frame)
            cropped = self.image_reader.normalize(cropped)
            # read = self.image_reader.read_decimal(cropped)
            # print(read)
            cv2.imshow(key, cropped)
            cv2.waitKey(0)

        return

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