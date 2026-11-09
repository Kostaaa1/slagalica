import cv2 as cv, numpy as np
from cv2.typing import MatLike
from typing import Any

def handle_mouse_event(event: int, x: int, y: int, flags: int, param: Any | None):
    assert param is not None, "param must be provided"

    if event == cv.EVENT_LBUTTONDOWN:
        img: MatLike = param
        bgr = img[y:y+1, x:x+1]
        hsv = cv.cvtColor(bgr, cv.COLOR_BGR2HSV)[0, 0]
        print(
            f"X={x} Y={y} "
            f"BGR={bgr} "
            f"HSV={hsv}"
        )

def imshow(winname: str, img: MatLike):
    cv.imshow(winname, img)
    cv.setMouseCallback(winname, handle_mouse_event, param=img)
    if cv.waitKey(0) & 0xFF == 27: exit();

def is_mostly_white(img: MatLike) -> bool:
    hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)
    mask = cv.inRange(hsv, np.array([0,0,170]), np.array([179, 80, 255]))
    share = cv.countNonZero(mask) / mask.size
    return share >= 0.9 and share <= 1.0

def get_white_px_share(img: MatLike) -> float:
    gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
    _, mask = cv.threshold(gray, 200, 255, cv.THRESH_BINARY)
    return cv.countNonZero(mask) / mask.size

def normalize_question(q: str):
    q = q.removesuffix("2").removesuffix(":").strip()
    return q if q.endswith("?") else q + "?"

CYR_TO_LAT = {
    "А": "A", "Б": "B", "В": "V", "Г": "G", "Д": "D", "Ђ": "Đ", "Е": "E", "Ж": "Ž",
    "З": "Z", "И": "I", "Ј": "J", "К": "K", "Л": "L", "Љ": "LJ", "М": "M", "Н": "N",
    "Њ": "NJ", "О": "O", "П": "P", "Р": "R", "С": "S", "Т": "T", "Ћ": "Ć", "У": "U",
    "Ф": "F", "Х": "H", "Ц": "C", "Ч": "Č", "Џ": "DŽ", "Ш": "Š",
}

def crl_to_lat(word: str) -> str:
    out: list[str] = []
    for ch in word:
        lat = CYR_TO_LAT.get(ch)
        if lat: out.append(lat)
        else: out.append(ch)

    return "".join(out)