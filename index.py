import cv2
from pathlib import Path
import argparse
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

def main():
    parser = argparse.ArgumentParser(description=".")
    parser.add_argument("filename", type=str, help="The name of the file to process")
    args = parser.parse_args()

    BASE_DIR = Path(__file__).resolve().parent
    static_dir = BASE_DIR / "static"
    filepath = BASE_DIR / args.filename
    frames_dir = static_dir / "frames" / filepath.stem
    frames_dir.mkdir(parents=True, exist_ok=True)

    # data = {
    #     "video_path": "",
    #     "timestamps": {
    #         "slgalica": 
    #     },
    # }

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

    image_reader = PytesseractReader()

    print("\nGame: Slagalica")
    game_first_frame = (1 * 60 + 53) * 1000
    cap.set(cv2.CAP_PROP_POS_MSEC, game_first_frame)
    ok, image = cap.read()
    kpk = GameSlagalica(image, image_reader)
    # winname = "Slagalica"
    # cv2.imshow(winname, image)
    # cv2.setMouseCallback(winname, handle_mouse_event, image)

    print("\nGame: Moj broj")
    game_first_frame = ((5 * 60 + 1) * 1000)
    cap.set(cv2.CAP_PROP_POS_MSEC, game_first_frame)
    ok, image = cap.read()
    kpk = GameMojBroj(image, image_reader)
    # winname = "Moj broj"
    # cv2.imshow(winname, image)
    # cv2.setMouseCallback(winname, handle_mouse_event, image)

    print("\nGame: Korak po korak")
    game_first_frame = (8 * 60 + 24) * 1000
    cap.set(cv2.CAP_PROP_POS_MSEC, game_first_frame)
    ok, image = cap.read()
    kpk = GameKorakPoKorak(image, image_reader)
    # winname = "Korak po korak"
    # cv2.imshow(winname, image)
    # cv2.setMouseCallback(winname, handle_mouse_event, image)

    print("\nGame: Skocko")
    game_first_frame = (11 * 60 + 33) * 1000
    cap.set(cv2.CAP_PROP_POS_MSEC, game_first_frame)
    ok, image = cap.read()
    kpk = GameSkocko(image, image_reader) 
    # winname = "Skocko"
    # cv2.imshow(winname, image)
    # cv2.setMouseCallback(winname, handle_mouse_event, image)

    print("\nGame: Spojnice")
    game_first_frame = (13 * 60 + 41) * 1000
    cap.set(cv2.CAP_PROP_POS_MSEC, game_first_frame)
    ok, image = cap.read()
    kpk = GameSpojnice(image, image_reader) 
    # winname = "Spojnice"
    # cv2.imshow(winname, image)
    # cv2.setMouseCallback(winname, handle_mouse_event, image)

    print("\nGame: Ko zna zna")
    game_first_frame = (16 * 60 + 11) * 1000
    cap.set(cv2.CAP_PROP_POS_MSEC, game_first_frame)
    ok, image = cap.read()
    kpk = GameKoZnaZna(image, image_reader) 
    # winname = "Ko zna zna"
    # cv2.imshow(winname, image)
    # cv2.setMouseCallback(winname, handle_mouse_event, image)

    print("\nGame: Asocijacije")
    game_first_frame = (18 * 60 + 17) * 1000
    cap.set(cv2.CAP_PROP_POS_MSEC, game_first_frame)
    ok, image = cap.read()
    kpk = GameAsocijacije(image, image_reader) 
    # winname = "Asocijacije"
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
#     i+=1
# #####################################################