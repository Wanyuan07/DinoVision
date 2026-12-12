import cv2

ground_y = -1
def objects(contour):
    global ground_y
    dino = []
    bird = []
    cactus = []
    for c in contour:
        x, y, w, h =  cv2.boundingRect(c)
        if (w > 10 and h > 20):
        #     print("RAW CONTOUR:", [x, y, w, h],
        #   "ASPECT RATIO:", round(w / h, 2))
            aspect_ratio = w/h
            if (aspect_ratio < 0.75):
                cactus.append([x, y, w, h])
            elif (1.25 <= aspect_ratio <= 1.75):
                bird.append([x, y, w, h])
            elif (0.75 <= aspect_ratio < 1.25 or
                2 <= aspect_ratio <= 2.1):
                dino.append([x, y, w, h])

    cactus.sort()
    i = len(cactus) - 1 
    while i > 0:
        w = cactus[i][0] - cactus[i-1][0] - cactus[i-1][2]
        if w < 5:
            cactus[i-1][2] = cactus[i-1][2] + w + cactus[i][2]
            cactus[i-1][1] = min(cactus[i-1][1], cactus[i][1])
            cactus[i-1][3] = max(cactus[i-1][3], cactus[i][3])
            cactus.pop(i)
        i -= 1
    # print(f"cactus: {cactus}")
    if (ground_y == -1 and dino):
        ground_y = dino[0][1]
    return dino, bird, cactus, ground_y

def boundingBox (dino, bird, cactus, img):
    for x, y, w, h in dino + cactus + bird:
        cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 1)
    return img
# cv2.imwrite("D:/Generalist-Gaming-Environment/data/dino_main.png", img)   