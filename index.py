import cv2
from pathlib import Path
import argparse
import pytesseract
from game4 import GameKorakPoKorak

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

    ## video data
    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_spread = 1 / fps
    width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
    height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    print(f"Frame data: Width={width} Height={height} Fps={fps} Frame Spread={frame_spread}")

    KORAK_PO_KORAK_ROUND_1_MSEC_OFFSET = ((9 * 60) + 45) * 1000
    cap.set(cv2.CAP_PROP_POS_MSEC, KORAK_PO_KORAK_ROUND_1_MSEC_OFFSET)

    game = GameKorakPoKorak()

    ok, mat = cap.read()
    if ok:
        data = game.main_frames(mat)
        steps = data["step_frames"]
        goal = data["goal_frame"]

        # cv2.imshow("goal crop", goal)
        cv2.imshow("main frame", mat)
        cv2.setMouseCallback("main frame", handle_mouse_event, mat)

        for id, frame in enumerate(steps):
            frame = game._normalize_frame(frame)
            cv2.imshow(f"step_{id}", frame)
            path = frames_dir / f"step_{id}_({game.image_to_string(frame)}).png"
            cv2.imwrite(
                path,
                frame
            )

        goal = game._normalize_frame(goal)
        cv2.imshow("goal", goal)
        cv2.imwrite(
            frames_dir / f"goal_{game.image_to_string(goal)}.png",
            goal 
        )

        if cv2.waitKey(0) & 0xFF == ord('q'):
            cv2.destroyAllWindows()
            cap.release()

if __name__ == "__main__":
    main()