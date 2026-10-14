import cv2, argparse, numpy as np, sys
from pathlib import Path
from pytesseract_reader import PytesseractReader
from episode import Episode

# DATA = {
#         "Slagalica 4.10.2026. ｜ 203. ciklus [5Cl9KorEM2Y].mp4": {
#             # "slagalica": (1 * 60 + 53) * 1000,
#             # "moj_broj": (5 * 60 + 1) * 1000,
#             # "moj_broj": (4 * 60 + 46) * 1000, # with answers
#             # "moj_broj": (6 * 60 + 28) * 1000, # with answers
#             "korak_po_korak": (8 * 60 + 24) * 1000,
#             # "korak_po_korak": (9 * 60 + 34) * 1000,
#             # "skocko": (11 * 60 + 33) * 1000,
#             # "spojnice": (13 * 60 + 41) * 1000,
#             # "ko_zna_zna": (16 * 60 + 11) * 1000,
#             # "asocijacije": (18 * 60 + 17) * 1000,
#         },
#         "Slagalica 3.10.2026. ｜ 203. ciklus [gMMR7Ei2R0k].mp4": {
#             # "slagalica": (2 * 60 + 20) * 1000,
#             # "moj_broj": (5 * 60 + 30) * 1000,
#             "korak_po_korak": (8 * 60 + 55) * 1000,
#             # "korak_po_korak": (9 * 60 + 59) * 1000,
#             # "skocko": (11 * 60 + 55) * 1000,
#             # "spojnice": (13 * 60 + 55) * 1000,
#             # "ko_zna_zna": (17 * 60 + 15) * 1000,
#             # "asocijacije": (19 * 60 + 55) * 1000,
#         },
#         "Slagalica 2.10.2026. ｜ 202. ciklus FINALE [iCd6gfEQv18].mp4": {
#             # "slagalica": (2 * 60 + 20) * 1000,
#             # "moj_broj": (5 * 60 + 45) * 1000,
#             "korak_po_korak": (8 * 60 + 25) * 1000,
#             # "skocko": (12 * 60 + 25) * 1000,
#             # "spojnice": (13 * 60 + 35) * 1000,
#             # "ko_zna_zna": (16 * 60 + 25) * 1000,
#             # "asocijacije": (19 * 60 + 5) * 1000,
#         },
#         "Slagalica 18.8.2026. ｜ 201. ciklus [danPyXTOIuc].mp4": {
#             "korak_po_korak": (8 * 60 + 4) * 1000,
#         },
#     }

def handle_mouse_event(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        bgr = param[y:y+1, x:x+1]
        hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)[0, 0]
        print(f"Left click event captured: X={x} Y={y} Hue={hsv[0]} Saturation={hsv[1]} Value={hsv[2]}")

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

        episode = Episode(
            video_filepath=VIDEOS_DIR / "Slagalica 4.10.2026. ｜ 203. ciklus [5Cl9KorEM2Y].mp4",
            image_reader=image_reader,
        )
        episode.process()

if __name__ == "__main__":
    main()