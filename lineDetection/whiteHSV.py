# colors tracking 
import cv2
import numpy as np

fontType = cv2.FONT_HERSHEY_COMPLEX
fontSize = 1
fontThickness = 1
fontColor = (255, 255, 255)
heulow = 0
heuhigh = 0
sathigh = 0
satlow = 0
valhigh = 0
vallow = 0

def fun(val):
    global huelow
    huelow = val
    print (huelow)

def fun2(val):
    global heuhigh
    heuhigh = val
    print (heuhigh)

def fun3(val):
    global satlow
    satlow = val
    print (satlow)

def fun4(val):
    global sathigh
    sathigh = val
    print (sathigh)

def fun5(val):
    global vallow
    vallow = val
    print (vallow)

def fun6(val):
    global valhigh
    valhigh = val
    print (valhigh)

def getWhtieHSV(frame):
    width = 700
    height = 300
    cv2.namedWindow('Detect Color')
    cv2.resizeWindow('Detect Color', width, height)
    cv2.createTrackbar('hue low', 'Detect Color', 10, 179, fun)
    cv2.createTrackbar('hue high', 'Detect Color', 20, 179, fun2)
    cv2.createTrackbar('sat low', 'Detect Color', 10, 255, fun3)
    cv2.createTrackbar('sat high', 'Detect Color', 250, 255, fun4)
    cv2.createTrackbar('val low', 'Detect Color', 10, 255, fun5)
    cv2.createTrackbar('val high', 'Detect Color', 250, 255, fun6)

    while True:
        frame2 = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV) 
        lower = np.array([heulow, satlow, vallow])
        upper = np.array([heuhigh, sathigh, valhigh])
        mask = cv2.inRange(frame, lower, upper)    
        cv2.resize(mask, (width, height))
        maskCopy = mask
        cv2.putText(maskCopy, "press 'd' when done ....", (5, 25), 
                    fontType, fontSize, fontColor, fontThickness) 
        cv2.imshow('mask', maskCopy)
        if cv2.waitKey(1) & 0xff == ord('d'): 
            break
    cv2.destroyAllWindows()
    return (heulow, satlow, vallow, heuhigh, sathigh, valhigh)

 