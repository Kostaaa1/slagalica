import numpy as np

SPOJNICE_HSV_BG_RANGE = (np.array([111, 220, 126]), np.array([115, 229, 133]))
WHITE_TEXT_PX_RANGE = (np.array([200, 200, 200]), np.array([255,255,255]))
WHITE_TEXT_HSV_RANGE = (np.array([0, 0, 200]), np.array([179, 55, 255]))
YELLOW_TEXT_HSV_RANGE = (np.array([25, 80, 120]), np.array([40, 255, 255]))
BLUE_SKOCKO_HSV_RANGE = (np.array([112, 250, 210]), np.array([115, 255, 255]))
BLUE_SCORE_HSV_RANGE = [np.array([90, 120, 120]), np.array([110, 255, 255])]
RED_SCORE_LOW_HSV_RANGE = [np.array([0, 120, 120]), np.array([10, 255, 255])]
RED_SCORE_HIGH_HSV_RANGE = [np.array([170, 120, 120]), np.array([179, 255, 255])]
BLUE_SHARE_THRESHOLD = 0.35
RED_SHARE_THRESHOLD = 0.35