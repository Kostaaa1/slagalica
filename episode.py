import cv2 as cv
from dataclasses import dataclass, field
from pathlib import Path
from game_korak_po_korak import GameKorakPoKorak
from game_slagalica import GameSlagalica
from game_moj_broj import GameMojBroj
from game_skocko import GameSkocko
from game_spojnice import GameSpojnice
from game_ko_zna_zna import GameKoZnaZna
from game_asocijacije import GameAsocijacije
from player import Player, PlayerColor
from game import GameState
from entity import ImageReader

class EpisodeData():
    host: str
    cyclus_no: int
    show_no: int
    aired_at: int
    video_filepath: int
    episode_duration_ms: int

@dataclass
class Episode:
    video_filepath: Path
    image_reader: ImageReader
    host: str | None = None
    cyclus_no: int | None = None
    show_no: int | None = None
    aired_at: int | None = None
    episode_duration_ms: int | None = None
    blue_player: Player | None = None
    red_player: Player | None = None
    winner: PlayerColor | None = None
    game_ended: bool = False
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
        if not cap.isOpened():
            raise ValueError(f"Failed to open video capture for video file: {self.video_filepath}")

        print(f"\n===== {self.video_filepath} =====")

        fps = cap.get(cv.CAP_PROP_FPS)
        frame_spread = round(fps / 1)
        w = cap.get(cv.CAP_PROP_FRAME_WIDTH)
        h = cap.get(cv.CAP_PROP_FRAME_HEIGHT)

        print(
            f"Frame data: Width={w} Height={h} Fps={fps} Frames Per Second={frame_spread}"
        )

        id = 0
        while cap.grab():
            if id % frame_spread == 0:
                ok, frame = cap.retrieve()
                assert ok, "assert: must retrieve the frame"
                cv.imshow("frame", frame)
                code = cv.waitKey(0)
                if code & 0xFF == 27: exit();
            id+=1

        cap.release()