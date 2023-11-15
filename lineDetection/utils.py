import numpy as np
import cv2

width = 480
height = 240
numOfCurves = 20
curvesList = []
eps = 1e-9
fontType = cv2.FONT_HERSHEY_COMPLEX
fontSize = 1
fontThickness = 1
fontColor = (255, 255, 255)
import matplotlib.pyplot as plt


def convertBGRToHSV(frame):
    return cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)


def threshHold(
        frameHSV, heuLow, satLow,
        valLow, heuHigh, satHigh, valHigh):
    lowerHSVRange = np.array([heuLow, satLow, valLow])
    upperHSVRange = np.array([heuHigh, satHigh, valHigh])
    threshHoldFrame = cv2.inRange(frameHSV, lowerHSVRange, upperHSVRange)
    return threshHoldFrame


def wrapFrame(
        frame, points, width,
        height, inverse=False):
    points1 = np.float32(points)
    points2 = np.float32([[0, 0], [width, 0], [0, height], [width, height]])
    if inverse:
        transformationMatrix = cv2.getPerspectiveTransform(points2, points1)
    else:
        transformationMatrix = cv2.getPerspectiveTransform(points1, points2)
    wrapedFrame = cv2.warpPerspective(frame, transformationMatrix,(width, height))
    return wrapedFrame


def nothing (val):
    pass

def initializePointsTrackBars(
        initialVals, widthVal=480,
        heightVal=240):
    cv2.namedWindow("trackBars")
    cv2.resizeWindow("trackBars", width, height)
    cv2.createTrackbar("widthTop", "trackBars", initialVals[0], widthVal//2, nothing)
    cv2.createTrackbar("heightTop", "trackBars", initialVals[1], heightVal, nothing)
    cv2.createTrackbar("widthTBottom", "trackBars", initialVals[2], widthVal//2, nothing)
    cv2.createTrackbar("heightBottom", "trackBars", initialVals[3], heightVal, nothing)


def getPointsTrackBarVals(width=480, height=240):
    widthTop = cv2.getTrackbarPos("widthTop", "trackBars")
    heightTop = cv2.getTrackbarPos("heightTop", "trackBars")
    widthTBottom = cv2.getTrackbarPos("widthTBottom", "trackBars")
    heightBottom = cv2.getTrackbarPos("heightBottom", "trackBars")
    points = np.float32([(widthTop, heightTop), (width - widthTop, heightTop),
        (widthTBottom, heightBottom), (width - widthTBottom, heightBottom)])
    return points 


def drawWrapingPointsOnFrame(frame,points):
    for x in range (4):
        cv2.circle(frame, (int(points[x][0]), int(points[x][1])), 15, (255,0,0), -1)
    return frame


def displayHistogram(frame, region, histVals, basePoint):
    frameHeight=frame.shape[0]
    frameWidth=frame.shape[1]
    histFrame = np.zeros((frameHeight, frameWidth, 3), np.uint8)
    for xCoordinate, intensity in enumerate(histVals):
            cv2.line(histFrame, (xCoordinate, frameHeight),
                    (xCoordinate, frameHeight - intensity//255//region), (255, 0, 255), 1)
            cv2.circle(histFrame, (basePoint, frameHeight), 20, (0, 255, 255), -1)
    return histFrame


def get_vertical_Histogram(frame, minPerc=0.1, region=1, display=1):
    if region == 1:
        histVals = np.sum(frame, axis = 1)
    # else:
    #     histVals = np.sum(frame[frame.shape[0]//region:, :], axis = 0) 

    maxHistVal = np.max(histVals)
    if(maxHistVal - histVals[-1] < 5000 and maxHistVal>1000):
        print("Stop here little fighter!")
        frame = cv2.putText(frame, "Stop here little fighter!", (5, 50), 
                fontType, fontSize, fontColor, fontThickness) 
        # obstacle increment and call robot movement 

    # maxValQualified = minHistVal*minPerc
    # indArray = np.where(histVals <= maxValQualified)
    basePoint = int(np.average(histVals))
    # print(f"histAVG{basePoint}")
    if display:
        histFrame = displayHistogram(frame, region, histVals, basePoint)
    return basePoint, histFrame


def getHistogram(frame, minPerc=0.1, region=1, display=1):
    if region == 1:
        histVals = np.sum(frame, axis = 0)
    else:
        histVals = np.sum(frame[frame.shape[0]//region:, :], axis = 0) 

 
    maxHistVal = np.max(histVals)
    minValQualified = maxHistVal*minPerc
    indArray = np.where(histVals >= minValQualified)

    basePoint = int(np.average(indArray))
    # plt.figure(figsize=(7, 4))
    # plt.plot(histVals)
    # plt.title('Histogram of Pixel Values Along Columns')
    # plt.xlabel('Column Index')
    # plt.ylabel('Sum of Pixel Values')
    # plt.show()
    if display:
        histFrame = displayHistogram(frame, region, histVals, basePoint)
    return basePoint, histFrame


def findCurvesAvg(curve):
    curvesList.append(curve)
    if len(curvesList) > numOfCurves:
        curvesList.pop(0)
    curveAvg = int(sum(curvesList) / len(curvesList))
    return curveAvg

        
    