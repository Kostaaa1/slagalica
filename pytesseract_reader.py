import cv2, pytesseract, re

def handle_mouse_event(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        print(f"Left click event captured: X={x} Y={y}")
        cv2.circle(param, (x, y), 20, (255, 0, 0), -1)

def selectROI(img: cv2.typing.MatLike):
    boxes = cv2.selectROIs("Draw boxes", img, showCrosshair=False)
    cv2.destroyAllWindows()
    for i, (x, y, w, h) in enumerate(boxes):
        print(f"box {i}: crop={w}:{h}:{x}:{y}")

class PytesseractReader:
    def __init__(self):
        self.count = 0

    ## converts image to black text on white background for easier reading
    def normalize_img(self, mat: cv2.typing.MatLike) -> cv2.typing.MatLike:
        mat = cv2.cvtColor(mat, cv2.COLOR_BGR2GRAY)
        mat = cv2.resize(mat, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
        _, mat = cv2.threshold(mat, 180, 255, cv2.THRESH_BINARY)
        mat = cv2.bitwise_not(mat)
        return mat

    ## normalize image for easier reading
    ## display if setup
    def image_to_string(self, img: cv2.typing.MatLike) -> str:
        img = self.normalize_img(img)
        self.count+=1

        cv2.imshow(f"frame_{self.count}", img)

        str = pytesseract.image_to_string(
            image=img,
            lang='srp',
            config="--psm 6",
            timeout=5
        )

        return re.sub(r'[\x00-\x1f\x7f]', '', str).strip()

