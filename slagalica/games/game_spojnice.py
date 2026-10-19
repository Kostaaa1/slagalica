from cv2.typing import MatLike
from ..geometry import BoxPos
from ..ocr.reader import ImageReader
from .score import Score
from dataclasses import dataclass, field
from .base import BaseGame

@dataclass(kw_only=True)
class GameSpojnice(BaseGame):
    image_reader: ImageReader
    name = "Spojnice"
    score: Score = field(init=False) 
    answer_box = BoxPos(min_x=198, max_x=656, min_y=400, max_y=440)

    def __post_init__(self):
        self.score = Score(
            blue_score_box=BoxPos(min_x=100, max_x=180, min_y=40, max_y=75),
            red_score_box=BoxPos(min_x=672, max_x=752, min_y=40, max_y=75),
            image_reader=self.image_reader
        )

    def detect_board(self, img: MatLike) -> bool:
        if not self.score.check_presence(img):
            return False
        return True