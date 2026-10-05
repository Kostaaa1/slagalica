import cv2, pytesseract, re
from slagalica import TargetBox, BoxPos

class Round:
    def __init__(self):
        self.started_at_msec: int | None = None
        self.ended_at_msec: int | None = None
        self.winner: str | None = None
        # self.blue_score: int | None = None
        # self.red_score: int | None = None
        self.data: str | None = None
        self.clues: list = list()

    def is_complete(self) -> bool:
        return False

## TODO: first check if frame contains the board
class GameKorakPoKorak:
    def __init__(self, frame: cv2.typing.MatLike, started_at_msec: float, ended_at_msec: float):
        self.__initilize_box_pos__()
        if not self.frame_contains_board(frame):
            raise ValueError("Frame does not containt the board")

        self.started_at_msec = started_at_msec
        self.answered_at_msec = ended_at_msec
        self.ended_at_msec: float
        self.blue_score: int = 0
        self.red_score: int = 0
        self.is_board_detected = False

        self.clue_y_offset = 49
        self.rows_count = 7

        self.clue_min_y = 40
        self.clue_max_y = 80
        self.clue_min_x = 80
        self.clue_max_x = 656

        self.player_1_pts = None
        self.player_2_pts = None
        
    def __initilize_rounds__(self):
        total_rounds = 2
        self.current_round = 1
        self.rounds = [Round() for _ in range(total_rounds)]

    def __initilize_box_pos__(self):
        # TODO: fix colors
        self.blue_player_score_box = TargetBox(
            box_pos=BoxPos(min_x=80, max_x=161, min_y=400, max_y=436), 
            box_bg_rgb=(255, 255, 255),
        )
        self.red_player_score_box = TargetBox(
            box_pos=BoxPos(min_x=688, max_x=770, min_y=400, max_y=436), 
            box_bg_rgb=(255, 255, 255),
        )
        self.answer_box = TargetBox(
            box_pos=BoxPos(min_x=198, max_x=656, min_y=400, max_y=440),
            box_bg_rgb=(255, 255, 255),
        )

    def frame_contains_board(self, frame: cv2.typing.MatLike) -> bool:
        blue_score_frame, red_score_frame = self.crop_score_frames(frame)
        return True

    def crop_score_frames(self, frame):
        blue_pos = self.blue_player_score_box.box_pos
        blue_score_frame = frame[
            blue_pos.min_y:blue_pos.max_y, 
            blue_pos.min_x:blue_pos.max_x,
        ]

        red_pos = self.red_player_score_box.box_pos
        red_score_frame = frame[
            red_pos.min_y:red_pos.max_y, 
            red_pos.min_x:red_pos.max_x,
        ]

        return (blue_score_frame, red_score_frame)

    def is_solved(self, frame: cv2.typing.MatLike) -> bool:
        return False

    def extract_player_scores(self, frame: cv2.typing.MatLike) -> bool:
        blue_score_frame, red_score_frame = self.crop_score_frames(frame) 

        blue_score = self.image_to_string(blue_score_frame)
        red_score = self.image_to_string(red_score_frame)

        if not blue_score.isdecimal():
            return False

        if not red_score.isdecimal():
            return False

        self.blue_score = int(blue_score)
        self.red_score = int(red_score)
        return True

    def target_box_props(self) -> TargetBox:
        return self.answer_box

    def clue_adjust_pos(self):
        self.clue_min_y += self.clue_y_offset
        self.clue_max_y += self.clue_y_offset

    def goal_frame(self, mat: cv2.typing.MatLike) -> cv2.typing.MatLike:
        cropped_goal = mat[
            self.answer_box.box_pos.min_y:self.answer_box.box_pos.max_y, 
            self.answer_box.box_pos.min_x:self.answer_box.box_pos.max_x,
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

    def is_ended(self, frame: cv2.typing.MatLike) -> bool:
        _ = frame
        return True

    def crop_frames(self, mat: cv2.typing.MatLike):
        for _ in range(self.rows_count):
            clue_cropped = mat[
                self.clue_min_y:self.clue_max_y, 
                self.clue_min_x:self.clue_max_x,
            ]
            # self.clues.append(clue_cropped)
            self.clue_adjust_pos()
        goal_frame = self.goal_frame(mat)

        # return {
            # "step_frames": self.clues,
            # "goal_frame": goal_frame,
        # }
    
    def _normalize_frame(self, mat: cv2.typing.MatLike) -> cv2.typing.MatLike:
        mat = cv2.cvtColor(mat, cv2.COLOR_BGR2GRAY)
        mat = cv2.resize(mat, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
        _, mat = cv2.threshold(mat, 180, 255, cv2.THRESH_BINARY)
        mat = cv2.bitwise_not(mat)
        return mat

    def _remove_escape_chars(self, target: str) -> str:
        value = re.sub(r'[\x00-\x1f\x7f]', '', target)
        return value.strip()

    def image_to_string(self, mat: cv2.typing.MatLike) -> str:
        str = pytesseract.image_to_string(
            image=mat,
            lang='srp',
            config=r'--psm 6',
            timeout=5
        )
        return self._remove_escape_chars(str)
