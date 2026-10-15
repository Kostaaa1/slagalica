import cv2 as cv

def handle_mouse_event(event, x, y, flags, param):
    if event == cv.EVENT_LBUTTONDOWN:
        bgr = param[y:y+1, x:x+1]
        hsv = cv.cvtColor(bgr, cv.COLOR_BGR2HSV)[0, 0]
        print(f"Left click event captured: X={x} Y={y} Hue={hsv[0]} Saturation={hsv[1]} Value={hsv[2]}")