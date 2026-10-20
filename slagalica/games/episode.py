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
import json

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
    next_game_counter: int = 0

    def __post_init__(self): 
        self.games: list[BaseGame] = [
            GameSlagalica(imreader=self.imreader),
            GameMojBroj(imreader=self.imreader),
            GameKorakPoKorak(imreader=self.imreader),
            GameSkocko(imreader=self.imreader),
            GameSpojnice(imreader=self.imreader),
            GameKoZnaZna(imreader=self.imreader),
            GameAsocijacije(imreader=self.imreader),
        ]
        self.score = Score(imreader=self.imreader)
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

    def parse_file_name(self, filename: str): 
        return

    # def read_host_name(self, img: MatLike):
    #     if self.host.name is None and self.host.can_read_name(img):
    #         name_box = self.host.name_box_frame(img)
    #         hostname = self.imreader.read_line(name_box, normalize=False)
    #         print("hostname", hostname)

    def next_game(self):
        if self.next_game_counter >= len(self.games): return
        
        self.current_game = self.games[self.next_game_counter]
        self.next_game_counter += 1
        blue_box, red_box = self.current_game.score_boxes()
        self.score.set_boxes(blue_box, red_box)

    def determine_winner(self, old_blue: int, new_blue: int, old_red: int, new_red: int):
        round_winner: PlayerColor
        if new_blue > old_blue:
            round_winner = PlayerColor.COLOR_BLUE
        elif new_red > old_red:
            round_winner = PlayerColor.COLOR_RED
        else:
            return None

        return round_winner

    ## check for current game
    ## check if score with position of current game is present
    ## check if board for current game is present
    ## check if round has ended
    ## update score by reading from frame
    ## determine the winner by checking the change in score (if the score is same as previous/unchanged, then return early)
    ## extract the data from frame
    ## finish the round
    ## check if the game is ended (both rounds complete), otherwise go to next round
    def process_frame(self, img: MatLike, frame_pos_msec: float):
        game = self.current_game

        if self.score.in_frame(img) and game.detect_board(img):
            if game.current_round.start_ms is None: 
                game.current_round.start(frame_pos_msec, self.score.blue, self.score.red)

            if game.round_ended(img):
                old_blue, old_red = self.score.blue, self.score.red
                self.score.update(img)
                blue, red = self.score.blue, self.score.red

                round_winner = self.determine_winner(old_blue, blue, old_red, red)
                if not round_winner: return

                game.extract(img)

                game.current_round.finish(
                    winner=round_winner, 
                    end_score=(blue, red), 
                    end_ms=frame_pos_msec, 
                    game_data=game.serialize(),
                )

                print("Finisehd round", game.current_round.serialize())

                if game.ended():
                    data = game.collect()
                    print("ended game", data)
                    self.next_game()
                else:
                    game.next_round()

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
        print(
            f"Frame data:" 
            f" width={width}" 
            f" height={height}" 
            f" fps={fps}" 
            f" spread={frame_spread}" 
            f" count={frame_count}" 
            f" episode_duration={episode_duration}",
        )

        frame_iterated = 0
        while cap.grab():
            if frame_iterated % frame_spread == 0:
                ok, img = cap.retrieve()
                assert ok, "assert: must retrieve the frame"

                self.process_frame(img, cap.get(cv.CAP_PROP_POS_MSEC))

                imshow("frame", img)
                cv.setMouseCallback("frame", handle_mouse_event, param=img)

            frame_iterated += 1

        cap.release()