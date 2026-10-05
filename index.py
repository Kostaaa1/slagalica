import cv2, os
from pathlib import Path
import argparse
from game_korak_po_korak import GameKorakPoKorak
from slagalica import Slagalica
import numpy

def handle_mouse_event(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        print(f"Left click event captured: X={x} Y={y}")
        cv2.circle(param, (x, y), 20, (255, 0, 0), -1)

# Prep:
# 1. process all videos from dedicated 
# loop:
    # intro:
    # 1.) intro - detect ep number, cyclus, host/presenter name
    # 2.) intro - detect players names and their starting points

    # detect end of each round - this indicates that snapshot should happened and collecting all/missing data
    # when 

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
    started_at_msec = (8 * 60 + 20) * 1000
    ## got answer at 09:25
    answered_at_msec = ((9 * 60) + 25) * 1000
    ## ended_at 09:53
    ended_at_msec = ((9 * 60) + 53) * 1000
    ###################

    cap.set(cv2.CAP_PROP_POS_MSEC, started_at_msec)


    ######### PLAY EVERY_N FRAMES PER SECOND #########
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
    ######################################################

    # _, img = cap.read()
    # img = cv2.imread()
    # boxes = cv2.selectROIs("Draw boxes", img, showCrosshair=False)
    # cv2.destroyAllWindows()
    # for i, (x, y, w, h) in enumerate(boxes):
    #     print(f"box {i}: crop={w}:{h}:{x}:{y}")

    # slagalica = GameKorakPoKorak()
    # game = Slagalica()

    ok, mat = cap.read()
    ok, mat = cap.read()
    ok, mat = cap.read()
    ok, mat = cap.read()
    if ok:
        try:
            kpk = GameKorakPoKorak(mat, started_at_msec, ended_at_msec)
            cv2.imshow("main frame", mat)
            cv2.setMouseCallback("main frame", handle_mouse_event, mat)

            path = frames_dir / f"board_korak_po_korak.png"
            cv2.imwrite(path, mat)

            if cv2.waitKey(0) & 0xFF == ord('q'):
                cv2.destroyAllWindows()
                cap.release()

        except ValueError as e:
            print(e)

        # data = slagalica.crop_frames(mat)
        # steps = data["step_frames"]
        # goal = data["goal_frame"]
        # data = kpk.crop_points(mat)
        # cv2.imshow("player1", data["player_1"])
        # cv2.imshow("player2", data["player_2"])

    #     for id, frame in enumerate(steps):
    #         id += 1
    #         frame = game._normalize_frame(frame)
    #         cv2.imshow(f"step_{id}", frame)
    #         path = frames_dir / f"step_{id}_({game.image_to_string(frame)}).png"
            # cv2.imwrite(path, frame)

    #     goal = game._normalize_frame(goal)
    #     cv2.imshow("goal crop", goal)
    #     goal_path = frames_dir / f"goal_{game.image_to_string(goal)}.png"
    #     cv2.imwrite(goal_path, goal)

if __name__ == "__main__":
    main()