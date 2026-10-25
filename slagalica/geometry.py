from dataclasses import dataclass
from cv2.typing import MatLike

# @dataclass(frozen=True)
@dataclass
class BoxPos():
    min_x: int
    max_x: int
    min_y: int
    max_y: int

    def crop(self, frame: MatLike) -> MatLike:
        return frame[self.min_y:self.max_y, self.min_x:self.max_x]

    def width(self) -> int:
        assert (
            self.min_x < self.max_x
        ), f"Assert: min_x must not be larger then max_x: min_x={self.min_x} max_x={self.max_x}"
        return self.max_x - self.min_x

    def height(self) -> int:
        assert (
            self.min_y < self.max_y
        ), f"Assert: min_y must not be larger then max_y: min_y={self.min_y} max_y={self.max_y}"
        return self.max_y - self.min_y