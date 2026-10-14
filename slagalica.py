from dataclasses import dataclass, field
from typing import Protocol
from cv2.typing import MatLike
from game_korak_po_korak import GameKorakPoKorak
from game_slagalica import GameSlagalica
from game_moj_broj import GameMojBroj
from game_skocko import GameSkocko
from game_spojnice import GameSpojnice
from game_ko_zna_zna import GameKoZnaZna
from game_asocijacije import GameAsocijacije
from enum import Enum
import cv2 as cv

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
            self.min_x > self.max_x
        ), f"Assert: min_x must not be larger then max_x: min_x={self.min_x} max_x={self.max_x}"

        return self.max_x - self.min_x

    def height(self) -> int:
        assert (
            self.min_y > self.max_y
        ), f"Assert: min_y must not be larger then max_y: min_y={self.min_y} max_y={self.max_y}"
        return self.max_y - self.min_y

class ImageReader(Protocol):
    def normalize(self, img: MatLike) -> MatLike: ...
    def read_decimal(self, img: MatLike) -> int: ...
    def read_char(self, img: MatLike) -> str: ...
    def read_word(self, img: MatLike) -> str: ...
    def read_line(self, img: MatLike) -> str: ...
    def read_block(self, img: MatLike) -> str: ...

class GameInterface(Protocol):
    def is_board_present(self, img: MatLike) -> bool: ...

class PlayerColor(Enum):
    COLOR_RED = 1
    COLOR_BLUE = 2

@dataclass
class Player:
   name: str 
   color: PlayerColor
   won_rounds: list[str] = []
   score: int = 0

@dataclass(frozen=True)
class GameState():
    name: str
    classname: type[GameInterface]
    winner_round_1: PlayerColor | None = None
    winner_round_2: PlayerColor | None = None
    current_round: int = 0
    final_score = {"blue": 0, "red": 0}

# LOOP
# VideoCapture 
# read frame by frame - 2 frames per second
@dataclass
class Episode:
    host: str
    cyclus_no: int
    show_no: int
    aired_at: int
    video_filepath: int
    episode_duration_ms: int
    image_reader: ImageReader 
    game_ended: bool = False
    winner: PlayerColor | None = None
    games: list[GameState] = field(default_factory=lambda: [
        GameState("Slagalica", classname=GameSlagalica),
        GameState("Moj broj", classname=GameMojBroj),
        GameState("Korak po korak", classname=GameKorakPoKorak),
        GameState("Skočko", classname=GameSkocko),
        GameState("Spojnice", classname=GameSpojnice),
        GameState("Ko zna zna", classname=GameKoZnaZna),
        GameState("Asocijacije", classname=GameAsocijacije),
    ])

    def process(self):
        cap = cv.VideoCapture(self.video_filepath)
        cap.release()
        return