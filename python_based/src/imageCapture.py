import cv2

def get_contours(img):
    convert = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    threshold_val, threshold_img = cv2.threshold(convert, 182, 255, cv2.THRESH_BINARY)
    invert = cv2.bitwise_not(threshold_img)
    contour, hierarchy = cv2.findContours(invert, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    return contour