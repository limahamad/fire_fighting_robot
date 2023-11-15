import cv2
import numpy as np


cap = cv2.VideoCapture(
    r"C:\Users\limah\Downloads\video5935773866839250058.mp4" )

# cap = cv2.VideoCapture(r"C:\Users\limah\OneDrive\Desktop\fireFighter\lineDetectionProject\vid1.mp4")  # Replace '0' with the camera's device ID
# cap=cv2.VideoCapture(0,cv2.CAP_DSHOW) 
# cap.set(cv2.CAP_PROP_FRAME_WIDTH, 900) 
# cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 900) 
# cap.set(cv2.CAP_PROP_FPS, 30)  
# cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))

roi_top = 300  # Top edge of the ROI
roi_bottom = 400  # Bottom edge of the ROI

kp = 0.2  # Proportional gain
ki = 0.0  # Integral gain
kd = 0.0  # Derivative gain

prev_error = 0  
integral = 0 

while True:
    ret, frame = cap.read()
    roi = frame[roi_top:roi_bottom, :]
    gray_frame = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
    _, binary_frame = cv2.threshold(gray_frame, 128, 255, cv2.THRESH_BINARY)
    contours, _ = cv2.findContours(binary_frame, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    if len(contours) > 0:
        largest_contour = max(contours, key=cv2.contourArea)
        M = cv2.moments(largest_contour)
        if M["m00"] != 0:
            cx = int(M["m10"] / M["m00"])
            cy = int(M["m01"] / M["m00"])
            
            # (difference between the centroid and the center of the ROI)
            error = cx - (roi.shape[1] // 2)
            control_output = kp * error + ki * integral + kd * (error - prev_error)
            integral += error
            prev_error = error
            print(f"Error: {error}, Control Output: {control_output}")
        else:
            control_output = 0  # No line detected, stop the robot
            

    cv2.imshow("Line-Following Robot", roi)
    cv2.waitKey(200)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
