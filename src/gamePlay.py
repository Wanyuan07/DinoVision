import pyautogui as py
import time
py.PAUSE = 0  

def speedAdjust(start_time):
    elapsed = time.perf_counter() - start_time
    change_speed = 65 + elapsed*1.25
    return min (200, change_speed)

def obstacle_position(obstacle, ground_y):
    obstacle_info = {}
    for o in obstacle:
        o = tuple(o)
        if (o[3] > 33):
            obstacle_info[o] = ["cactus", "low"]
        else:
            bird_pos = o[1] + o[3]
            # print("bird point", bird_pos)
            # print("dino", ground_y)
            if (bird_pos > ground_y + 30):
                obstacle_info[o] = ["bird", "low"]
            else:
                obstacle_info[o] = ["bird", "high"]
    return obstacle_info

def jump():
    py.keyDown('space')
    py.sleep(0.2)
    py.keyUp('space')
def low():
    py.keyDown('down')
    py.sleep(0.5)
    py.keyUp('down')

def game_decision(dino, action, speed, dino_y):
    for coord, info in action.items():
        x, y, w, h = dino
        distance = coord[0] - x - w
        # print("Distance:", distance)
        # print("Obstacle:", info)
        if (0 <= distance <= speed):
            if (y < dino_y - 5):
                continue
            print("ACTION TRIGGERED:", info)
            object_ahead, position = info[0], info[1]
            if (object_ahead == "cactus"):
                jump()
            elif (object_ahead == "bird" and position == "low"):
                jump()
            elif (object_ahead == "bird" and position == "high"):
                low()
            break

