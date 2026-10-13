import cv2, os, argparse, numpy as np, sys
from pathlib import Path
from game_korak_po_korak import GameKorakPoKorak
from game_slagalica import GameSlagalica
from game_moj_broj import GameMojBroj
from game_skocko import GameSkocko
from game_spojnice import GameSpojnice
from game_ko_zna_zna import GameKoZnaZna
from game_asocijacije import GameAsocijacije
from pytesseract_reader import PytesseractReader

GAMES = (
    "GAME_SLAGALICA",
    "GAME_MOJ_BROJ",
    "GAME_KORAK_PO_KORAK",
    "GAME_SKOCKO",
    "GAME_SPOJNICE",
    "GAME_KO_ZNA_ZNA",
    "GAME_ASOCIJACIJE",
)
CURRENT_ROUND = 0
CURRENT_GAME = GAMES[0]

def handle_mouse_event(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        print(f"Left click event captured: X={x} Y={y}")
        bgr = param[y:y+1, x:x+1]
        print(bgr)
        hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)[0, 0]
        print(hsv)
        print(f"Pixel HSV values: Hue={hsv[0]} Saturation={hsv[1]} Value={hsv[2]}")
        # cv2.circle(param, (x, y), 20, (255, 0, 0), -1)

DATA = {
        "Slagalica 4.10.2026. ｜ 203. ciklus [5Cl9KorEM2Y].mp4": {
            # "slagalica": (1 * 60 + 53) * 1000,
            # "moj_broj": (5 * 60 + 1) * 1000,
            # "moj_broj": (4 * 60 + 46) * 1000, # with answers
            # "moj_broj": (6 * 60 + 28) * 1000, # with answers
            "korak_po_korak": (8 * 60 + 24) * 1000,
            # "skocko": (11 * 60 + 33) * 1000,
            # "spojnice": (13 * 60 + 41) * 1000,
            # "ko_zna_zna": (16 * 60 + 11) * 1000,
            # "asocijacije": (18 * 60 + 17) * 1000,
        },
        # "Slagalica 3.10.2026. ｜ 203. ciklus [gMMR7Ei2R0k].mp4": {
            # "slagalica": (2 * 60 + 20) * 1000,
            # "moj_broj": (5 * 60 + 30) * 1000,
            # "korak_po_korak": (8 * 60 + 55) * 1000,
            # "skocko": (11 * 60 + 55) * 1000,
            # "spojnice": (13 * 60 + 55) * 1000,
            # "ko_zna_zna": (17 * 60 + 15) * 1000,
            # "asocijacije": (19 * 60 + 55) * 1000,
        # },
        # "Slagalica 2.10.2026. ｜ 202. ciklus FINALE [iCd6gfEQv18].mp4": {
            # "slagalica": (2 * 60 + 20) * 1000,
            # "moj_broj": (5 * 60 + 45) * 1000,
            # "korak_po_korak": (8 * 60 + 25) * 1000,
            # "skocko": (12 * 60 + 25) * 1000,
            # "spojnice": (13 * 60 + 35) * 1000,
            # "ko_zna_zna": (16 * 60 + 25) * 1000,
            # "asocijacije": (19 * 60 + 5) * 1000,
        # },
    }

GAME_CLASSES = {
    "slagalica": ("Slagalica", GameSlagalica),
    "moj_broj": ("Moj broj", GameMojBroj),
    "korak_po_korak": ("Korak po korak", GameKorakPoKorak),
    "skocko": ("Skocko", GameSkocko),
    "spojnice": ("Spojnice", GameSpojnice),
    "ko_zna_zna": ("Ko zna zna", GameKoZnaZna),
    "asocijacije": ("Asocijacije", GameAsocijacije),
}

def main():
    parser = argparse.ArgumentParser(description=".")
    parser.add_argument("filename",type=str,nargs="?",help="some issue",)
    args = parser.parse_args()
    BASE_DIR = Path(__file__).resolve().parent
    STATIC_DIR = BASE_DIR / "static"
    VIDEOS_DIR = STATIC_DIR / "videos"
    TABLE_FRAMES = STATIC_DIR / "table_frames"

    image_reader = PytesseractReader()

    for f in VIDEOS_DIR.iterdir():
        if not f.is_file():
            continue

        filepath = VIDEOS_DIR / f.name
        if args.filename and filepath != BASE_DIR / args.filename:
            continue

        timestamps = DATA.get(f.name)
        if timestamps == None:
            continue

        print(f"\n===== {filepath.name} =====")
        print(f"\n{timestamps}\n")

        cap = cv2.VideoCapture(filepath)
        if not cap.isOpened():
            print(f"File could not pe opened: {filepath}")
            continue

        fps = cap.get(cv2.CAP_PROP_FPS)
        frames_per_second = round(fps / 1)
        width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
        height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
        print(
            f"Frame data: Width={width} Height={height} Fps={fps} Frames Per Second={frames_per_second}"
        )

        for key, (game_name, game_class) in GAME_CLASSES.items():
            if key not in timestamps:
                continue


            print(f"\nGame: {game_name}")
            game_first_frame = timestamps[key]

            print("Starting frame:", game_first_frame)
            cap.set(cv2.CAP_PROP_POS_MSEC, game_first_frame)

            game = game_class(image_reader)

            i = 0
            while cap.grab():
                if i % frames_per_second == 0:
                    ok, frame = cap.retrieve()
                    assert ok, "frame must be read"
                    winname = "main frame"
                    cv2.imshow(winname, frame)
                    cv2.setMouseCallback(winname, handle_mouse_event, frame)
                    game.is_board_present(frame)
                    code = cv2.waitKey(0)
                    if code & 0xFF == 27:
                        break;
                i+=1

        cap.release()

if __name__ == "__main__":
    main()

# ######## PLAY EVERY_N FRAMES PER SECOND #########
# i = 0
# while cap.grab():
#     print(fps, i, frames_per_second, i % frames_per_second == 0)
#     if i % frames_per_second == 0:
#         # print("found frame", i)
#         ok, frame = cap.retrieve()
#         cv2.imshow("test", frame)
#         frame_at_msec = int(i / fps * 1000)
#         print(frame_at_msec)
#         if cv2.waitKey(1000) & 0xFF == ord('q'):
#             cv2.destroyAllWindows()
#     i+=1
# ##################################################