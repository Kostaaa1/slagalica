import cv2
from pathlib import Path
import argparse
from game_korak_po_korak import GameKorakPoKorak
from game_slagalica import GameSlagalica
from game_moj_broj import GameMojBroj
from game_skocko import GameSkocko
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

def main():
    parser = argparse.ArgumentParser(description=".")
    parser.add_argument("filename", type=str, help="The name of the file to process")
    args = parser.parse_args()

    BASE_DIR = Path(__file__).resolve().parent
    static_dir = BASE_DIR / "static"
    filepath = BASE_DIR / args.filename
    frames_dir = static_dir / "frames" / filepath.stem
    frames_dir.mkdir(parents=True, exist_ok=True)

    cap = cv2.VideoCapture(filepath)
    if not cap.isOpened():
        print(f"File could not pe opened: {filepath}")
        exit()
        return

    # Video Data
    fps = cap.get(cv2.CAP_PROP_FPS)
    frames_per_second = round(fps / 1)
    width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
    height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    print(f"Frame data: Width={width} Height={height} Fps={fps} Frames Per Second={frames_per_second}")

    ##### TESTING #####
    ## started_at 08:20
    ## got answer at 09:25
    # answered_at_msec = ((9 * 60) + 25) * 1000
    ## ended_at 09:53
    ended_at_msec = ((9 * 60) + 53) * 1000
    ###################

    image_reader = PytesseractReader()

    game_first_frame = (11 * 60 + 33) * 1000
    cap.set(cv2.CAP_PROP_POS_MSEC, game_first_frame)
    ok, image = cap.read()
    kpk = GameSkocko(image, game_first_frame, ended_at_msec, image_reader) # winname = "Skocko"
    # winname = "Skocko"
    # cv2.imshow(winname, image)
    # cv2.setMouseCallback(winname, handle_mouse_event, image)

    game_first_frame = (1 * 60 + 53) * 1000
    cap.set(cv2.CAP_PROP_POS_MSEC, game_first_frame)
    ok, image = cap.read()
    kpk = GameSlagalica(image, game_first_frame, ended_at_msec, image_reader)
    # winname = "Slagalica"
    # cv2.imshow(winname, image)
    # cv2.setMouseCallback(winname, handle_mouse_event, image)

    game_first_frame = (8 * 60 + 24) * 1000
    cap.set(cv2.CAP_PROP_POS_MSEC, game_first_frame)
    ok, image = cap.read()
    kpk = GameKorakPoKorak(image, game_first_frame, ended_at_msec, image_reader)
    # winname = "Korak po korak"
    # cv2.imshow(winname, image)
    # cv2.setMouseCallback(winname, handle_mouse_event, image)

    game_first_frame = ((5 * 60 + 1) * 1000)
    cap.set(cv2.CAP_PROP_POS_MSEC, game_first_frame)
    ok, image = cap.read()
    kpk = GameMojBroj(image, game_first_frame, ended_at_msec, image_reader)
    # winname = "Moj broj"
    # cv2.imshow(winname, image)
    # cv2.setMouseCallback(winname, handle_mouse_event, image)

    if cv2.waitKey(0) & 0xFF == ord('q'):
        cv2.destroyAllWindows()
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
#             cap.release()
#     i+=1
# #####################################################

