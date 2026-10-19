import cv2 as cv, numpy as np
from cv2.typing import MatLike

def handle_mouse_event(event, x, y, flags, param):
    if event == cv.EVENT_LBUTTONDOWN:
        bgr = param[y:y+1, x:x+1]
        hsv = cv.cvtColor(bgr, cv.COLOR_BGR2HSV)[0, 0]
        print(
            f"X={x} Y={y} "
            f"BGR={bgr[0, 0]} "
            f"HSV={hsv}"
        )

def imshow(winname: str, img: MatLike):
    cv.imshow(winname, img)
    if cv.waitKey(0) & 0xFF == 27: exit();

def is_mostly_white(img: MatLike) -> bool:
    hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)
    mask = cv.inRange(hsv, np.array([0,0,170]), np.array([179, 80, 255]))
    share = cv.countNonZero(mask) / mask.size
    return share >= 0.9 and share <= 1.0