import numpy as np
from cv2.typing import MatLike
from ..geometry import BoxPos
from ..ocr.reader import ImageReader
from .score import Score
from dataclasses import dataclass, field
from .base import BaseGame

@dataclass(kw_only=True)
class GameAsocijacije(BaseGame):
    image_reader: ImageReader
    name = "Asocijacije"
    score: Score = field(init=False)
    col1_answer_box = BoxPos(min_x=245, max_x=418, min_y=194, max_y=216)
    col2_answer_box = BoxPos(min_x=435, max_x=610, min_y=194, max_y=216)
    col3_answer_box = BoxPos(min_x=244, max_x=418, min_y=265, max_y=290)
    col4_answer_box = BoxPos(min_x=435, max_x=610, min_y=266, max_y=290)
    answer_box = BoxPos(min_x=281, max_x=574, min_y=230, max_y=255)

    def __post_init__(self):
        self.score = self.score = Score(
            blue_score_box=BoxPos(min_x=327, max_x=411, min_y=46, max_y=81),
            red_score_box=BoxPos(min_x=443, max_x=528, min_y=46, max_y=81),
            image_reader=self.image_reader
        )
        
    def detect_board(self, img: MatLike) -> bool:
        if not self.score.check_presence(img):
            return False

        return True