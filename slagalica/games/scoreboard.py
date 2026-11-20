import cv2 as cv
from cv2.typing import MatLike
from dataclasses import dataclass, field
from ..ocr.reader import ImageReader
from ..geometry import BoxPos
from typing import Any

@dataclass
class Scoreboard:
    imreader: ImageReader
    blue_total: int | None = None
    red_total: int | None = None
    blue_game_scores: list[int] = field(default_factory=list[int])
    red_game_scores: list[int] = field(default_factory=list[int])
    games = ["slagalica", "moj_broj", "korak_po_korak", "skocko", "spojnice", "ko_zna_zna", "asocijacije"]
    blue_total_box = BoxPos(min_x=126, max_x=253, min_y=336, max_y=398)
    red_total_box = BoxPos(min_x=601, max_x=728, min_y=336, max_y=398)
    blue_game_score_boxes = [
        BoxPos(min_x=294, max_x=377, min_y=45, max_y=84),
        BoxPos(min_x=294, max_x=377, min_y=104, max_y=142),
        BoxPos(min_x=294, max_x=377, min_y=162, max_y=200),
        BoxPos(min_x=294, max_x=377, min_y=221, max_y=259),
        BoxPos(min_x=294, max_x=377, min_y=279, max_y=317),
        BoxPos(min_x=294, max_x=377, min_y=338, max_y=376),
        BoxPos(min_x=294, max_x=377, min_y=396, max_y=435),
    ]
    red_game_score_boxes = [
        BoxPos(min_x=477, max_x=560, min_y=45, max_y=84),
        BoxPos(min_x=477, max_x=560, min_y=104, max_y=142),
        BoxPos(min_x=477, max_x=560, min_y=162, max_y=200),
        BoxPos(min_x=477, max_x=560, min_y=221, max_y=259),
        BoxPos(min_x=477, max_x=560, min_y=279, max_y=317),
        BoxPos(min_x=477, max_x=560, min_y=338, max_y=376),
        BoxPos(min_x=477, max_x=560, min_y=396, max_y=435),
    ]

    def in_frame(self, img: MatLike) -> bool: 
        return False

    def _read_score(self, img: MatLike, box: BoxPos) -> int:
        crop = box.crop(img)
        val = self.imreader.read_decimal(crop)
        return int(val)

    def read_from_frame(self, img: MatLike):
        self.blue_total = self._read_score(img, self.blue_total_box)
        self.red_total = self._read_score(img, self.red_total_box)
        self.blue_game_scores = [self._read_score(img, box) for box in self.blue_game_score_boxes]
        self.red_game_scores = [self._read_score(img, box) for box in self.red_game_score_boxes]

    def serialize(self) -> dict[str, Any]:
        return {
            "blue": {
                "total": self.blue_total,
                "games_total": dict(zip(self.games, self.blue_game_scores)),
            },
            "red": {
                "total": self.red_total,
                "games_total": dict(zip(self.games, self.red_game_scores)),
            },
        }