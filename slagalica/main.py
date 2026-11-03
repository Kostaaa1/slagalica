import argparse, numpy as np
from pathlib import Path
from .games.episode import Episode
from .ocr.tesseract import PytesseractReader

def main():
    parser = argparse.ArgumentParser(description=".")
    parser.add_argument("filename",type=str,nargs="?",help="video filename to process",)
    parser.add_argument("v",type=str,nargs="?",help="some issue",)
    args = parser.parse_args()
    BASE_DIR = Path(__file__).resolve().parent.parent
    STATIC_DIR = BASE_DIR / "static"
    VIDEOS_DIR = STATIC_DIR / "videos"
    ASSETS_DIR = BASE_DIR / "assets"

    imreader = PytesseractReader(debug_mode=True)

    for f in VIDEOS_DIR.iterdir():
        if not f.is_file(): continue

        filepath = VIDEOS_DIR / f.name
        if args.filename and filepath != BASE_DIR / args.filename: continue

        episode = Episode(filepath=filepath, imreader=imreader, debug=True)
        episode.process()

if __name__ == "__main__":
    main()