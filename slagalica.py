from dataclasses import dataclass, field
from typing import Protocol
import cv2


@dataclass
class BoxPos:
    min_x: int
    max_x: int
    min_y: int
    max_y: int

    def width(self) -> int:
        assert (
            self.min_x > self.max_x
        ), f"Assert: min_x must not be larger then max_x: min_x={self.min_x} max_x={self.max_x}"

        return self.max_x - self.min_x

    def crop(self, frame: cv2.typing.MatLike) -> cv2.typing.MatLike:
        return frame[self.min_y:self.max_y, self.min_x:self.max_x]

    def height(self) -> int:
        assert (
            self.min_y > self.max_y
        ), f"Assert: min_y must not be larger then max_y: min_y={self.min_y} max_y={self.max_y}"
        return self.max_y - self.min_y


class TextReader(Protocol):
    # def image_to_string(self, img: cv2.typing.MatLike) -> str: ...
    # def image_to_decimal(self, img: cv2.typing.MatLike) -> int: ...
    def read_decimal(self, img: cv2.typing.MatLike) -> int: ...
    def read_char(self, img: cv2.typing.MatLike) -> str: ...
    def read_word(self, img: cv2.typing.MatLike) -> str: ...
    def read_line(self, img: cv2.typing.MatLike) -> str: ...
    def read_block(self, img: cv2.typing.MatLike) -> str: ...


# @dataclass
# class Game:
#     target_box: TargetBox
#     started_at: float | None = None
#     ended_at: float | None = None
#     p1_pts: int | None = None
#     p2_pts: int | None = None
#     round_winner: str | None = None
#     data: object = None

# class Slagalica:
#     def __init__(self):
#         self.games = list()
#         num_of_games = 7
#         # self.games = [Game() for _ in range(num_of_games)]

#     def _normalize_frame(self, mat: cv2.typing.MatLike) -> cv2.typing.MatLike:
#         mat = cv2.cvtColor(mat, cv2.COLOR_BGR2GRAY)
#         mat = cv2.resize(mat, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
#         _, mat = cv2.threshold(mat, 180, 255, cv2.THRESH_BINARY)
#         mat = cv2.bitwise_not(mat)
#         return mat

#     def _remove_escape_chars(self, target: str) -> str:
#         value = re.sub(r'[\x00-\x1f\x7f]', '', target)
#         # return value.rstrip(". ")
#         return value

#     def image_to_string(self, mat: cv2.typing.MatLike) -> str:
#         str = pytesseract.image_to_string(
#             image=mat,
#             lang='srp',
#             config=r'--psm 6',
#             timeout=5
#         )
#         return self._remove_escape_chars(str)

#     def check_for_text(self, pos: dict[str,int]):
#             return pos
