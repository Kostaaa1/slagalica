from cv2.typing import MatLike
from ..geometry import BoxPos
from ..ocr.reader import ImageReader
from .score import Score
from dataclasses import dataclass, field
from .base import BaseGame

@dataclass(kw_only=True)
class GameSpojnice(BaseGame):
    imreader: ImageReader
    name = "Spojnice"
    answer_box = BoxPos(min_x=198, max_x=656, min_y=400, max_y=440)
    blue_score_box=BoxPos(min_x=100, max_x=180, min_y=40, max_y=75)
    red_score_box=BoxPos(min_x=672, max_x=752, min_y=40, max_y=75)

    def score_boxes(self):
        return self.blue_score_box, self.red_score_box

    def detect_board(self, img: MatLike) -> bool:
        return True