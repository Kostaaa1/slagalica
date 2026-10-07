import cv2, os, argparse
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
        cv2.circle(param, (x, y), 20, (255, 0, 0), -1)


DATA = {
        "Slagalica 4.10.2026. ｜ 203. ciklus [5Cl9KorEM2Y].mp4": {
            "slagalica": (1 * 60 + 53) * 1000,
            "moj_broj": (5 * 60 + 1) * 1000,
            "korak_po_korak": (8 * 60 + 24) * 1000,
            "skocko": (11 * 60 + 33) * 1000,
            "spojnice": (13 * 60 + 41) * 1000,
            "ko_zna_zna": (16 * 60 + 11) * 1000,
            "asocijacije": (18 * 60 + 17) * 1000,
        },
        "Slagalica 3.10.2026. ｜ 203. ciklus [gMMR7Ei2R0k].mp4": {
            "slagalica": (2 * 60 + 20) * 1000,
            "moj_broj": (5 * 60 + 30) * 1000,
            "korak_po_korak": (8 * 60 + 55) * 1000,
            "skocko": (11 * 60 + 55) * 1000,
            "spojnice": (13 * 60 + 55) * 1000,
            "ko_zna_zna": (17 * 60 + 15) * 1000,
            "asocijacije": (19 * 60 + 55) * 1000,
        },
        "Slagalica 2.10.2026. ｜ 202. ciklus FINALE [iCd6gfEQv18].mp4": {
            "slagalica": (2 * 60 + 20) * 1000,
            "moj_broj": (5 * 60 + 45) * 1000,
            "korak_po_korak": (8 * 60 + 25) * 1000,
            "skocko": (12 * 60 + 25) * 1000,
            "spojnice": (13 * 60 + 35) * 1000,
            "ko_zna_zna": (16 * 60 + 25) * 1000,
            "asocijacije": (19 * 60 + 5) * 1000,
        },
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
    parser.add_argument(
        "filename",
        type=str,
        nargs="?",
        help="Process only this video from DATA (default: all of them)",
    )
    args = parser.parse_args()
    BASE_DIR = Path(__file__).resolve().parent
    static_dir = BASE_DIR / "static"
    videos_dir = BASE_DIR / "static" / "videos"

    for f in videos_dir.iterdir():
        if not f.is_file():
            continue

        filepath = videos_dir / f.name
        if args.filename and filepath != BASE_DIR / args.filename:
            continue
        
        timestamps = DATA.get(f.name)
        if timestamps == None:
            continue

        print(f"\n===== {filepath.name} =====")
        print(f"\n{timestamps}\n")

        frames_dir = static_dir / "frames" / filepath.stem
        frames_dir.mkdir(parents=True, exist_ok=True)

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

        image_reader = PytesseractReader()
        image_reader.set_write_dir_path(frames_dir)

        for key, (game_name, game_class) in GAME_CLASSES.items():
            if key not in timestamps:
                continue

            print(f"\nGame: {game_name}")
            game_first_frame = timestamps[key]
            cap.set(cv2.CAP_PROP_POS_MSEC, game_first_frame)
            ok, image = cap.read()
            assert ok, "frame must be read"

            game = game_class(image, image_reader)

            # cv2.imshow(game_name, image)
            # if cv2.waitKey(0) & 0xFF == ord("q"):
            #     cv2.destroyAllWindows()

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
# #####################################################
