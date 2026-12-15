import cv2
import pyautogui as py
import numpy as np
import time
import mss
from src.imageCapture import get_contours
from src.cv_detection import objects
from src.gamePlay import obstacle_position, game_decision, speedAdjust

print("Switch to Chrome")
time.sleep(3)

full_img = py.screenshot()
x, y, w, h = cv2.selectROI(
    "Game Area", 
    np.array(full_img),
    showCrosshair=True,
    fromCenter=False
)
cv2.destroyWindow("Game Area")
py.click(x + w//2, y + h//2)
time.sleep(1)

with mss.MSS() as sct:
    monitor = {
        "left": x,
        "top": y,
        "width": w,
        "height": h,
    }
    start = time.perf_counter()
    miss = 0
    while True:
        screenshot = sct.grab(monitor)
        img = np.array(screenshot)
        contour = get_contours(img)
        
        dino, bird, cactus, dino_y = objects(contour)
        if not dino:
            miss += 1
            # print("dino not found")
            if (miss > 15):
                print("Game Over")
                break
            continue
        miss = 0
        obstacle = bird + cactus
        obstacle.sort()

        action = obstacle_position(obstacle, dino_y)
        speed = speedAdjust(start)
        first_obs = obstacle[0] if len(obstacle) > 0 else None
        second_obs = obstacle[1] if len(obstacle) > 1 else None
        if (first_obs and second_obs):
            gap = second_obs[0] - first_obs[0] - first_obs[2]
            if (gap < speed*2.5):
                speed += 30
        game_decision(dino[0], action, speed, dino_y)

