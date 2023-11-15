import cv2
import numpy as np

def stackFrames(frames, width=600 , height=300):
    numOfRows = len(frames)
    numOfCols = len(frames[0])

    for i in range (0, numOfRows):
        for j in range (0, numOfCols):
            if len(frames[i][j].shape) == 2:
                frames[i][j] = cv2.cvtColor(frames[i][j], cv2.COLOR_GRAY2RGB)
            cv2.resize(frames[i][j], (width, height))

    blanckFrame = np.zeros((height, width, 3), np.uint8)
    rows = [blanckFrame]*numOfRows
    for i in range(0, numOfRows):
        rows[i] = np.hstack(frames[i])

    finalFrame = np.vstack(rows)        
    return finalFrame
            

        

