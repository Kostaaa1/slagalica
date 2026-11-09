import cv2 as cv
from cv2.typing import MatLike
from dataclasses import dataclass, field
from pathlib import Path
from ..games.base import BaseGame, Round
from ..ocr.reader import ImageReader
from .player import Player, PlayerColor, Host
from .score import Score
from .game_korak_po_korak import GameKorakPoKorak
from .game_slagalica import GameSlagalica
from .game_moj_broj import GameMojBroj
from .game_skocko import GameSkocko
from .game_spojnice import GameSpojnice
from .game_ko_zna_zna import GameKoZnaZna
from .game_asocijacije import GameAsocijacije
from ..utils.util import imshow
from .scoreboard import Scoreboard

@dataclass
class EpisodeData:
    cyclus_no: int
    cyclus_show_no: int
    show_no: int
    aired_at: str
    episode_duration_ms: int
    episode_name: str
    host: Host = field(default_factory=Host)
    blue_player: Player = field(default_factory=lambda: Player(color=PlayerColor.COLOR_BLUE))
    red_player: Player = field(default_factory=lambda: Player(color=PlayerColor.COLOR_BLUE))

@dataclass
class Episode:
    filepath: Path
    imreader: ImageReader
    debug: bool = False 
    episode: EpisodeData | None = None
    current_game: BaseGame = field(init=False)
    next_game_counter: int = 0
    games: list[BaseGame] = field(init=False)
    score: Score = field(init=False)
    scoreboard: Scoreboard = field(init=False)

    def __post_init__(self): 
        self.games: list[BaseGame] = [
            # GameSlagalica(imreader=self.imreader),
            # GameMojBroj(imreader=self.imreader),
            # GameKorakPoKorak(imreader=self.imreader),
            # GameSkocko(imreader=self.imreader),
            GameSpojnice(imreader=self.imreader),
            # GameKoZnaZna(imreader=self.imreader),
            # GameAsocijacije(imreader=self.imreader),
        ]
        self.score = Score(imreader=self.imreader)
        self.scoreboard = Scoreboard(imreader=self.imreader)
        self.advance_game()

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
                episode_duration_ms=20 * 60 * 1000,
                episode_name=episode_name
            )

    def advance_game(self):
        if self.next_game_counter >= len(self.games): return
        self.current_game = self.games[self.next_game_counter]
        self.next_game_counter += 1
        blue_score_box, red_score_box = self.current_game.score_boxes()
        self.score.set_boxes(blue_score_box, red_score_box)
        print("===== NEW GAME =====", self.current_game.name)

    def determine_winner(self, old_blue: int, old_red: int) -> PlayerColor | None:
        new_blue, new_red = self.score.values()
        round_winner: PlayerColor

        if new_blue > old_blue or new_red < old_red:
            round_winner = PlayerColor.COLOR_BLUE
        elif new_red > old_red or new_blue < old_blue:
            round_winner = PlayerColor.COLOR_RED
        else: return None

        return round_winner

    # TODO: determine winner, should read old values before reading new ones to determine the change in score
    def process_frame(self, img: MatLike, frame_pos_msec: float):
        game = self.current_game
        round = game.current_round()

        if not round.started(): 
            round.start(frame_pos_msec, self.score.values())

        # round_end_frame_detected = game.is_round_end_frame(img)
        score_in_frame = self.score.in_frame(img)

        old_blue, old_red = self.score.values()
        if score_in_frame: self.score.read_from_frame(img)

        if score_in_frame and round.game_data is None and game.is_round_end_frame(img):
            game.read_from_frame(img)
            round.set_game_data(game.serialize())
            print("DETECTED END FRAME: reading it and setting data for the round:", round)
            return

         # we can end round when score is read or we have data for the game and the round_end_frame is not detected?
        if round.game_data and (not score_in_frame or not game.is_round_end_frame(img)):
            round.end(
                end_ms=frame_pos_msec, 
                end_score=self.score.values(), 
                winner=self.determine_winner(old_blue, old_red),
            )
            print("ENDED ROUND:", round)
            game.cleanup()
            game.advance_round()

        if game.ended(): 
            print("GAME ENDED:", game.collect())
            self.advance_game()

    def ended(self): 
        return all(game.ended() for game in self.games)

    def process(self):
        cap = cv.VideoCapture(self.filepath)
        assert cap.isOpened(), f"Failed to open video capture for video file: {self.filepath}"

        # cap.set(cv.CAP_PROP_POS_MSEC, ((2 * 60) + 30) * 1000)
        cap.set(cv.CAP_PROP_POS_MSEC, ((14 * 60) + 27) * 1000)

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
            if self.ended(): 
                print("episode ended")
                # dump to sql
                return

            if frame_iterated % frame_spread == 0:
                ok, img = cap.retrieve()
                assert ok, "assert: must retrieve the frame"

                # self.scoreboard.read_from_frame(img)
                # print("DATA:", self.scoreboard.serialize())

                self.process_frame(img, cap.get(cv.CAP_PROP_POS_MSEC))
                imshow("main frame", img)

            frame_iterated += 1

        cap.release()