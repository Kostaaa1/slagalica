import re, cv2, pytesseract

class GameKorakPoKorak:
    def __init__(self):
        self._yoffset = 110
        self._rows_count = 7

        self._clues = []
        
        self._min_y = 98
        self._max_y = 183 
        self._min_x = 180
        self._max_x = 1474

        self._goal_min_y = 898
        self._goal_max_y = 985
        self._goal_min_x = 445
        self._goal_max_x = 1474

    def _normalize_frame(self, mat: cv2.typing.MatLike) -> cv2.typing.MatLike:
        # Grayscale
        mat = cv2.cvtColor(mat, cv2.COLOR_BGR2GRAY)
        # Upscale
        mat = cv2.resize(mat, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
        # Binary threshold
        _, mat = cv2.threshold(mat, 180, 255, cv2.THRESH_BINARY)
        # Make text black on white
        mat = cv2.bitwise_not(mat)
        return mat

    def _next_clue(self):
        self._min_y += self._yoffset
        self._max_y += self._yoffset

    def _get_goal_frame(self, mat: cv2.typing.MatLike) -> cv2.typing.MatLike:
        return mat[
            self._goal_min_y:self._goal_max_y, 
            self._goal_min_x:self._goal_max_x,
        ]

    def __remove_escape_chars(self, target: str) -> str:
        value = re.sub(r'[\x00-\x1f\x7f]', '', target)
        return value.rstrip(". ")
        
    def image_to_string(self, mat: cv2.typing.MatLike):
        str = pytesseract.image_to_string(
            image=mat,
            lang='srp',
            config=r'--psm 6',
            timeout=5
        )
        return self.__remove_escape_chars(str)

    def main_frames(
        self, 
        mat: cv2.typing.MatLike
    ):
        for _ in range(self._rows_count):
            clue_cropped = mat[
                self._min_y:self._max_y, 
                self._min_x:self._max_x,
            ]
            self._clues.append(clue_cropped)
            self._next_clue()

        goal_frame = self._get_goal_frame(mat)

        return {
            "step_frames": self._clues,
            "goal_frame": goal_frame,
        }