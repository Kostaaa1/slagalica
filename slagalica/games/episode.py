import cv2 as cv, sys, numpy as np
from cv2.typing import MatLike
from dataclasses import dataclass, field
from pathlib import Path
from ..geometry import BoxPos
from ..games.base import GameState
from ..ocr.reader import ImageReader
from .game_korak_po_korak import GameKorakPoKorak
from .game_slagalica import GameSlagalica
from .game_moj_broj import GameMojBroj
from .game_skocko import GameSkocko
from .game_spojnice import GameSpojnice
from .game_ko_zna_zna import GameKoZnaZna
from .game_asocijacije import GameAsocijacije
from .player import Player, PlayerColor
from ..utils.util import handle_mouse_event

class EpisodeData():
    host: str | None = None
    cyclus_no: int | None = None
    show_no: int | None = None
    aired_at: int | None = None
    episode_duration_ms: int | None = None
    blue_player: Player | None = None
    red_player: Player | None = None
    winner: PlayerColor | None = None

GAME_STATES = [
    GameState(GameSlagalica),
    GameState(GameMojBroj),
    GameState(GameKorakPoKorak),
    GameState(GameSkocko),
    GameState(GameSpojnice),
    GameState(GameKoZnaZna),
    GameState(GameAsocijacije),
]

np.set_printoptions(threshold=sys.maxsize)

@dataclass
class Episode:
    video_filepath: Path
    image_reader: ImageReader
    debug: bool = False
    data: EpisodeData | None = None
    games: list[GameState] = field(default_factory=lambda: GAME_STATES)
    current_game: GameState | None = None
    host_name_line_detect_box = BoxPos(
        min_x=156,
        max_x=694,
        min_y=362,
        max_y=420,
    )

    def test(self, img: MatLike):
        cv.imshow("frame", img)
        cv.setMouseCallback("frame", handle_mouse_event, img)

        # cv.imshow("croppeframe", cropped)
        cropped = img[425:429, 155:699]
        hsv = cv.cvtColor(cropped, cv.COLOR_BGR2HSV)

# Hue: min=0 max=150 mean=92.7876838235294 median=101.0
# Saturation: min=0 max=63 mean=12.970588235294118 median=9.0
# Value: min=175 max=255 mean=243.2316176470588 median=255.0
# SHARE: 0.2614889705882353
# USLO

# Hue: min=0 max=176 mean=64.61121323529412 median=90.0
# Saturation: min=0 max=52 mean=7.215992647058823 median=3.0
# Value: min=196 max=255 mean=246.33961397058823 median=255.0
# SHARE: 0.022058823529411766

        h, s, v = hsv[:,:,0], hsv[:,:,1], hsv[:,:,2]
        print(f"Hue: min={h.min()} max={h.max()} mean={h.mean()} median={np.median(h)}")
        print(f"Saturation: min={s.min()} max={s.max()} mean={s.mean()} median={np.median(s)}")
        print(f"Value: min={v.min()} max={v.max()} mean={v.mean()} median={np.median(v)}")

        mask = cv.inRange(hsv, np.array([0,0,170]), np.array([179, 80, 255]))
        share = cv.countNonZero(mask) / mask.size
        cv.imshow("cropped:", cropped)
        print("SHARE:", share)

        if share >= 0.2:
            print("USLO")
            # text_border_range = [np.array([103,30,20]), np.array([120, 255, 208])]
            # text_white_range = [np.array([0,0,200]), np.array([180, 30, 255])]

            # img = self.host_name_line_detect_box.crop(img)
            # img = cv.resize(img, None, fx=2, fy=2, interpolation=cv.INTER_CUBIC) 

            # hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)
            # letter_mask = cv.inRange(hsv, text_white_range[0], text_white_range[1])
            # letter_border_mask = cv.inRange(hsv, text_border_range[0], text_border_range[1])

            # bitw = cv.bitwise_or(letter_mask, letter_border_mask)
            # cv.imshow("bitw", bitw)

            # _, thres_plain = cv.threshold(letter_mask, 0, 255, cv.THRESH_BINARY)
            # cv.imshow("threshold plain", thres_plain)

            # _, thres_border = cv.threshold(letter_border_mask, 0, 255, cv.THRESH_BINARY)
            # cv.imshow("threshold border", thres_border)

            # bitwiseand = cv.bitwise_and(thres_plain, thres_border, img)
            # cv.imshow("threshold bitwisend", bitwiseand)

            # kernel = cv.getStructuringElement(cv.MORPH_ELLIPSE, (3, 3)) 

            # dilated = cv.dilate(thres_border, kernel, iterations=2)
            # cv.imshow("dilated", dilated)
            # closed = cv.morphologyEx(letter_mask, cv.MORPH_CLOSE, kernel)  # fill small gaps in strokes
            # cv.imshow("closed", closed)
            # opened = cv.morphologyEx(letter_mask, cv.MORPH_OPEN, kernel)   # remove noise dots
            # cv.imshow("opened", opened)
            # shrunk = cv.erode(letter_mask, kernel, iterations=2)
            # cv.imshow("shrunk", shrunk)

            # dilated_plain = cv.dilate(thres_plain, kernel, iterations=1)
            # cv.imshow("dilated", dilated)

            # bitand = cv.bitwise_and(dilated, dilated_plain)
            # cv.imshow("bitand", bitand)

            # _, threshold = cv.threshold(bitand, 0, 255, cv.THRESH_BINARY)
            # cv.imshow("threshold", threshold)

            # _, img = cv.threshold(dilated, 0, 255, cv.THRESH_BINARY_INV)
            # img = cv.bitwise_not(img, letter_mask)
            # cv.imshow("threshold plain", img)

            # img = cv.cvtColor(img, cv.COLOR_BGR2HSV)
            # mas = cv.inRange(img, np.array([85,10,240]), np.array([150, 80, 255]))
            # img = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
            # img = cv.resize(img, None, fx=2, fy=2, interpolation=cv.INTER_CUBIC) 
            # _, img = cv.threshold(img, 0, 255, cv.THRESH_BINARY | cv.THRESH_OTSU)

            # code = cv.waitKey(0)
            # if code & 0xFF == 27: exit();
            # host_name = self.image_reader.read_block(host_name_box)
            # print(host_name)
            ## READ HOST NAME


        code = cv.waitKey(0)
        if code & 0xFF == 27: exit();

        return

    def process(self):
        cap = cv.VideoCapture(self.video_filepath)
        if not cap.isOpened():
            raise ValueError(f"Failed to open video capture for video file: {self.video_filepath}")

        cap.set(cv.CAP_PROP_POS_MSEC, 5 * 1000)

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
                ok, img = cap.retrieve()
                assert ok, "assert: must retrieve the frame"
                self.test(img)
                # cv.imshow("frame", frame)
            id+=1

        cap.release()

# line
# Left click event captured: X=155 Y=426 Hue=90 Saturation=4 Value=255
# Left click event captured: X=155 Y=429 Hue=117 Saturation=45 Value=255
# Left click event captured: X=699 Y=425 Hue=121 Saturation=58 Value=255
# Left click event captured: X=699 Y=429 Hue=121 Saturation=44 Value=255

# TEXT WITH BODER DATA:

# Left click event captured: X=334 Y=386 Hue=109 Saturation=27 Value=210
# Left click event captured: X=449 Y=388 Hue=112 Saturation=90 Value=159
# Left click event captured: X=467 Y=389 Hue=111 Saturation=159 Value=37
# Left click event captured: X=459 Y=387 Hue=104 Saturation=190 Value=43
# Left click event captured: X=458 Y=378 Hue=103 Saturation=249 Value=42
# Left click event captured: X=418 Y=405 Hue=108 Saturation=184 Value=61
# Left click event captured: X=414 Y=408 Hue=119 Saturation=255 Value=44
# Left click event captured: X=398 Y=404 Hue=107 Saturation=77 Value=149
# Left click event captured: X=520 Y=404 Hue=109 Saturation=119 Value=124
# Left click event captured: X=522 Y=404 Hue=109 Saturation=103 Value=141
# Left click event captured: X=524 Y=402 Hue=109 Saturation=78 Value=190
# Left click event captured: X=523 Y=394 Hue=109 Saturation=212 Value=36
# Left click event captured: X=514 Y=390 Hue=108 Saturation=99 Value=77
# Left click event captured: X=506 Y=388 Hue=108 Saturation=33 Value=78
# Left click event captured: X=327 Y=389 Hue=107 Saturation=75 Value=140
# Left click event captured: X=327 Y=387 Hue=107 Saturation=76 Value=141
# Left click event captured: X=327 Y=394 Hue=103 Saturation=65 Value=133
# Left click event captured: X=327 Y=404 Hue=109 Saturation=99 Value=173
# Left click event captured: X=328 Y=404 Hue=109 Saturation=103 Value=166
# Left click event captured: X=329 Y=404 Hue=109 Saturation=102 Value=170
# Left click event captured: X=331 Y=404 Hue=109 Saturation=91 Value=191
# Left click event captured: X=331 Y=402 Hue=109 Saturation=157 Value=109
# Left click event captured: X=331 Y=399 Hue=107 Saturation=138 Value=83
# Left click event captured: X=331 Y=396 Hue=103 Saturation=83 Value=71
# Left click event captured: X=331 Y=395 Hue=104 Saturation=78 Value=72
# Left click event captured: X=326 Y=389 Hue=109 Saturation=255 Value=41
# Left click event captured: X=326 Y=386 Hue=109 Saturation=255 Value=42
# Left click event captured: X=326 Y=383 Hue=110 Saturation=255 Value=42
# Left click event captured: X=326 Y=381 Hue=110 Saturation=255 Value=42
# Left click event captured: X=326 Y=379 Hue=109 Saturation=255 Value=41
# Left click event captured: X=327 Y=396 Hue=103 Saturation=65 Value=133
# Left click event captured: X=327 Y=404 Hue=109 Saturation=99 Value=173
# Left click event captured: X=331 Y=404 Hue=109 Saturation=91 Value=191
# Left click event captured: X=331 Y=401 Hue=109 Saturation=157 Value=99
# Left click event captured: X=331 Y=397 Hue=104 Saturation=100 Value=74
# Left click event captured: X=343 Y=404 Hue=107 Saturation=95 Value=163
# Left click event captured: X=345 Y=405 Hue=107 Saturation=75 Value=208
# Left click event captured: X=346 Y=405 Hue=107 Saturation=75 Value=203
# Left click event captured: X=347 Y=402 Hue=116 Saturation=255 Value=41
# Left click event captured: X=347 Y=398 Hue=118 Saturation=255 Value=29
# Left click event captured: X=347 Y=395 Hue=119 Saturation=255 Value=23
# Left click event captured: X=347 Y=392 Hue=119 Saturation=255 Value=23
# Left click event captured: X=347 Y=390 Hue=119 Saturation=255 Value=21
# Left click event captured: X=348 Y=388 Hue=116 Saturation=38 Value=154
