import cv2
import numpy as np
import requests
import imutils
import utils
import whiteHSV
import stackFrames
import plot

width = 480
height = 240
fontType = cv2.FONT_HERSHEY_COMPLEX
fontSize = 1
fontThickness = 1
fontColor = (255, 255, 255)

def line_contour(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, threshold1=30, threshold2=100)  # You can adjust the threshold values

    ret, thresholded = cv2.threshold(edges, 127, 255, cv2.THRESH_BINARY)

    contours, _ = cv2.findContours(thresholded, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if len(contours) > 0:
        largest_contour = max(contours, key=cv2.contourArea)

        M = cv2.moments(largest_contour)
        if M['m00'] != 0:
            line_position = int(M['m10'] / M['m00'])
            print(f'move robot {line_position}')


    result = frame.copy()
    cv2.drawContours(result, contours, -1, (0, 0, 255), 2)  # You can change the color and line thickness as needed
    line_color = (0, 255, 0)  # Green color
    
    # Display the result
    cv2.imshow('Black Lines', result)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


def getLaneCurve(
        frame, heuLow, satLow, valLow,
        heuHigh, satHigh, valHigh,  heuLow2, satLow2, valLow2,
        heuHigh2, satHigh2, valHigh2,
        heuLow_green, satLow_green, valLow_green,
        heuHigh_green, satHigh_green, valHigh_green):
        
    FrameHSV = utils.convertBGRToHSV(frame)
    threshHoldedFrame = utils.threshHold(FrameHSV, heuLow, satLow, valLow,
                                         heuHigh, satHigh, valHigh)
    
    threshHoldedFrame_red = utils.threshHold(FrameHSV, heuLow2, satLow2, valLow2,
                                         heuHigh2, satHigh2, valHigh2)
    
    threshHoldedFrame_green = utils.threshHold(FrameHSV, heuLow_green, satLow_green, 
                                               valLow_green, heuHigh_green, satHigh_green, valHigh_green )
    
    points = utils.getPointsTrackBarVals()
    warpedFrame = utils.wrapFrame(threshHoldedFrame, points, 
                                  width = 480, height = 240)
    
    points_red = utils.getPointsTrackBarVals()
    warpedFrame_red = utils.wrapFrame(threshHoldedFrame_red, points_red, 
                                  width = 480, height = 240)
    
    points_green = utils.getPointsTrackBarVals()
    warpedFrame_green = utils.wrapFrame(threshHoldedFrame_green, points_green, 
                                  width = 480, height = 240)
    
    
    WarpingPointsFrame = utils.drawWrapingPointsOnFrame(frame, points)
    WarpingPointsFrame_red = utils.drawWrapingPointsOnFrame(frame, points_red)
    WarpingPointsFrame_green = utils.drawWrapingPointsOnFrame(frame, points_green)

    basePoint_red, histogramFrame_red = utils.get_vertical_Histogram(warpedFrame_red, minPerc = 0.9, region = 1, display=1)
    basePoint_green, histogramFrame_green = utils.get_vertical_Histogram(warpedFrame_green, minPerc = 0.9, region = 1, display=1)

    cv2.imshow('red', threshHoldedFrame_red)

    midBasePoint, histogramFrame = utils.getHistogram(warpedFrame, minPerc = 0.5, region = 4)
    curveAvgPoint, histogramFrame = utils.getHistogram(warpedFrame, minPerc = 0.9, region = 1)
    curve = curveAvgPoint-midBasePoint
    # center = width//2
    # curve = midBasePoint - center

    cv2.putText(histogramFrame, str(curve), (5, 50), 
                fontType, fontSize, fontColor, fontThickness) 

    return curve, [[[threshHoldedFrame, warpedFrame],[WarpingPointsFrame, histogramFrame]],
                   [[threshHoldedFrame_red, warpedFrame_red], [WarpingPointsFrame_red, histogramFrame_red]],
                   [[threshHoldedFrame_green, warpedFrame_green], [WarpingPointsFrame_green, histogramFrame_green]]]

if __name__=='__main__':
    # cam=cv2.VideoCapture(0,cv2.CAP_DSHOW) 
    # cam.set(cv2.CAP_PROP_FRAME_WIDTH, width) 
    # cam.set(cv2.CAP_PROP_FRAME_HEIGHT, height) 
    # cam.set(cv2.CAP_PROP_FPS, 30)  
    # cam.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))   

    cam = cv2.VideoCapture(
        r"C:\Users\limah\Downloads\video5935773866839250058.mp4" )
    isSuccessfulRead, frame = cam.read() 
    # for i in range(0, 200):
    #     isSuccessfulRead, frame = cam.read() 

    # heuLow_red, satLow_red, valLow_red, heuHigh_red, satHigh_red, valHigh_red = whiteHSV.getWhtieHSV(frame)
    heuLow, satLow, valLow, heuHigh, satHigh, valHigh = 0, 0, 0, 179, 255, 94

    #  180, 255, 40
    heuLow_red, satLow_red, valLow_red, heuHigh_red, satHigh_red, valHigh_red = 170, 70, 50, 180, 255, 255
    heuLow_green, satLow_green, valLow_green, heuHigh_green, satHigh_green, valHigh_green = 40, 40, 40, 80, 255, 255

    initialTrackBarsVal = [120, 20, 140, 230]
    utils.initializePointsTrackBars(initialTrackBarsVal)

    while True:
        isSuccessfulRead, frame = cam.read() 
        frame = cv2.resize(frame, (width, height))
        curve, allFrames = getLaneCurve(
            frame, heuLow, satLow, valLow, 
            heuHigh, satHigh, valHigh,
            heuLow_red, satLow_red, valLow_red,
            heuHigh_red, satHigh_red, valHigh_red,
            heuLow_green, satLow_green, valLow_green,
            heuHigh_green, satHigh_green, valHigh_green)

        curveAvg=utils.findCurvesAvg(curve)
        cv2.putText(frame, str(curveAvg), (5, 50), fontType, 
                    fontSize, fontColor, fontThickness) 

        finalFrame = stackFrames.stackFrames(allFrames[0])
        finalFrame_red = stackFrames.stackFrames(allFrames[1])
        finalFrame_green = stackFrames.stackFrames(allFrames[2])

        cv2.imshow('processWindows_green', finalFrame_green)  
        cv2.imshow('processWindows_line', finalFrame)  
        cv2.imshow('processWindows_red', finalFrame_red)  

        cv2.imshow('myCam', frame)  
        cv2.moveWindow('myCam', 0, 0)   
        cv2.waitKey(200)

        # warpedFrame = allFrames[0][0]
        # cv2.imshow("w", warpedFrame)
        # cv2.waitKey(0)

        if cv2.waitKey(1) & 0xff == ord('q'): 
            break

cv2.destroyAllWindows()
cam.release()