import cv2
from pathlib import Path
import pytesseract

def handle_mouse_event(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        print(f"Left click event captured: X={x} Y={y}")
        cv2.circle(param, (x, y), 20, (255, 0, 0), -1)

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

def normalize_frame():
    return

def crop_slagalica_frame():
    return 

def crop_moj_broj_frame():
    return 

def crop_korak_po_korak(frame: cv2.typing.MatLike) -> dict[cv2.typing.MatLike]:
    yoffset = 110
    rows_count = 7

    clues = []

    min_y = 98
    max_y = 183 
    min_x = 180
    max_x = 1474

    for _ in range(rows_count):
        crop = frame[min_y:max_y, min_x:max_x]
        clues.append(crop)
        min_y += yoffset
        max_y += yoffset

    target = frame[898:994, 445:1473]

    return {
        "target": target,
        "clues": clues,
    }

def crop_frame():
    match CURRENT_GAME:
        case "GAME_SLAGALICA":
            print()
        case "GAME_MOJ_BROJ":
            print()
        case "GAME_KORAK_PO_KORAK":
            print()
        case "GAME_SKOCKO":
            print()
        case "GAME_SPOJNICE":
            print()
        case "GAME_KO_ZNA_ZNA":
            print()
        case "GAME_ASOCIJACIJE":
            print("Unknown game type!")
        case _:
            print("Unknown game type!")

def main():
    static_dir = Path("/home/kosta/work/projects/slagalica/static")
    videos_dir = static_dir / "videos"
    video_path = videos_dir / "Slagalica 1.10.2026. ｜ 202. ciklus.webm"
    frames_dir = static_dir / "frames"

    cap = cv2.VideoCapture(video_path, cv2.CAP_FFMPEG)

    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_spread = 1 / fps
    width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
    height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    print(f"Frame data: Width={width} Height={height} Fps={fps} Frame Spread={frame_spread}")

    SLAGALICA_ROUND_1_MSEC_OFFSET = ((9 * 60) + 45) * 1000
    cap.set(cv2.CAP_PROP_POS_MSEC, SLAGALICA_ROUND_1_MSEC_OFFSET)

    winname = "frame window"

    ok, frame = cap.read()
    if ok:
        cropped = crop_korak_po_korak(frame)
        clues = cropped["clues"]

        target = cropped["target"]
        # gray_target = cv2.cvtColor(target, cv2.COLOR_BGR2GRAY)

        _, binary = cv2.threshold(target, 127, 255, cv2.THRESH_BINARY, None)
        cv2.imshow(winname, binary)
        # cv2.imwrite(frames_dir / "test_gray.png", gray_target)

        target_str = pytesseract.image_to_string(
            image=binary,
            lang='eng',
            config=r'--psm 6',
            timeout=5
        )
        print(target_str)

        # for cropped in clues:
        #     text = pytesseract.image_to_string(cropped, lang="srp")
        #     if text == "":
        #         print("couldn't extract text from cropped frame")
        #         exit()
        #     print(text)
        # cv2.imshow(winname, frame)
        # cv2.setMouseCallback(winname, handle_mouse_event, frame)

        if cv2.waitKey(0) & 0xFF == ord('q'):
            cv2.destroyAllWindows()
            cap.release()

if __name__ == "__main__":
    main()