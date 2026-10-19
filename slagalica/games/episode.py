import cv2 as cv, sys, numpy as np
from cv2.typing import MatLike
from dataclasses import dataclass, field
from pathlib import Path
from ..games.base import BaseGame
from ..ocr.reader import ImageReader
from .game_korak_po_korak import GameKorakPoKorak
from .game_slagalica import GameSlagalica
from .game_moj_broj import GameMojBroj
from .game_skocko import GameSkocko
from .game_spojnice import GameSpojnice
from .game_ko_zna_zna import GameKoZnaZna
from .game_asocijacije import GameAsocijacije
from .player import Player, PlayerColor, Host
from ..utils.util import handle_mouse_event, imshow
from .score import Score

@dataclass
class EpisodeData:
    cyclus_no: int
    cyclus_show_no: int
    show_no: int
    aired_at: str
    episode_duration_ms: int
    episode_name: str

@dataclass
class Episode:
    filepath: Path
    imreader: ImageReader
    debug: bool = False 
    episode: EpisodeData | None = None
    games: list[BaseGame] = field(init=False)
    current_game: BaseGame = field(init=False)
    host: Host = field(default_factory=Host)
    blue_player: Player = field(default_factory=lambda: Player(color=PlayerColor.COLOR_BLUE))
    red_player: Player = field(default_factory=lambda: Player(color=PlayerColor.COLOR_BLUE))
    score: Score = field(init=False)
    game_counter: int = 0

    def __post_init__(self):
        self.score = Score(imreader=self.imreader)
        self.games: list[BaseGame] = [
            GameSlagalica(imreader=self.imreader),
            GameMojBroj(imreader=self.imreader),
            GameKorakPoKorak(imreader=self.imreader),
            GameSkocko(imreader=self.imreader),
            GameSpojnice(imreader=self.imreader),
            GameKoZnaZna(imreader=self.imreader),
            GameAsocijacije(imreader=self.imreader),
        ]
        self.next_game()

    def set_episode_data(self, img: MatLike): 
        can_read = True

        if self.episode is None and can_read:
            episode_name = self.filepath.name
            name_parts = episode_name.split(sep=" ")
            assert len(name_parts) >= 2, "Wrong file name"

            aired_at = name_parts[1].strip()

            self.episode = EpisodeData(
                cyclus_no=201,
                cyclus_show_no=91,
                show_no=9981,
                aired_at=aired_at,
                episode_duration_ms=100,
                episode_name=episode_name
            )

    def next_game(self):
        if self.game_counter >= len(self.games): return
        game = self.games[self.game_counter]
        self.current_game = game
        self.game_counter += 1
        blue, red = game.score_boxes()
        self.score.set_boxes(blue, red)

    def parse_file_name(self, filename: str): 
        return

    # def read_host_name(self, img: MatLike):
    #     if self.host.name is None and self.host.can_read_name(img):
    #         name_box = self.host.name_box_frame(img)
    #         hostname = self.imreader.read_line(name_box, normalize=False)
    #         print("hostname", hostname)

    def process_frame(self, img: MatLike):
        game = self.current_game
        if self.score.in_frame(img) and game.detect_board(img) and game.round_ended(img):
            print("Round ended")
            # print("score board detected")
            # blue, red = self.score.read(img)
            # print(f"score: blue={blue} red={red}")

    def process(self):
        cap = cv.VideoCapture(self.filepath)
        assert cap.isOpened(), f"Failed to open video capture for video file: {self.filepath}"

        print(f"\n===== {self.filepath} =====")

        frame_count = cap.get(cv.CAP_PROP_FRAME_COUNT)
        fps = cap.get(cv.CAP_PROP_FPS)
        frame_spread = round(fps / 1)
        episode_duration = frame_count / fps
        width = cap.get(cv.CAP_PROP_FRAME_WIDTH)
        height = cap.get(cv.CAP_PROP_FRAME_HEIGHT)
        print(f"Frame data: Width={width} Height={height} Fps={fps} Frame Spread={frame_spread} Frame Count={frame_count} Episode Duration={episode_duration}")

        frame_iterated = 0
        while cap.grab():
            if frame_iterated % frame_spread == 0:
                ok, img = cap.retrieve()
                assert ok, "assert: must retrieve the frame"

                self.process_frame(img)

                imshow("frame", img)
                cv.setMouseCallback("frame", handle_mouse_event, param=img)

            frame_iterated += 1

        cap.release()