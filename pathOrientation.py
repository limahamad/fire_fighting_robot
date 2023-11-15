import cv2
import numpy as np

# Initialize camera
cap = cv2.VideoCapture(
    r"C:\Users\limah\Downloads\video5935773866839250058.mp4" )
# cap=cv2.VideoCapture(0,cv2.CAP_DSHOW) 
# cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1800) 
# cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 1800) 
# cap.set(cv2.CAP_PROP_FPS, 30)  
# cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))

roi_top = 300  # Top edge of the ROI
roi_bottom = 400  # Bottom edge of the ROI
numframs = 0
avgAngles = []
avg_angle_deg_final = 0
while True:
    ret, frame = cap.read()
    if not ret:
        continue

    roi = frame[roi_top:roi_bottom, :]
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blurred_frame = cv2.GaussianBlur(gray_frame, (5, 5), 0)
 
    edges = cv2.Canny(blurred_frame, 50, 150)
    #Hough Line Transform
    lines = cv2.HoughLinesP(edges, 1, np.pi/180, threshold=100, minLineLength=100, maxLineGap=10)
    if lines is not None:
        for line in lines[0:2]:
            x1, y1, x2, y2 = line[0]
            cv2.line(frame, (x1, y1), (x2, y2), (0, 0, 255), 5)

        # frame = cv2.circle(frame, (650, 650), 10, (0, 0, 255), -1)
        angles = []
        for line in lines:
            x1, y1, x2, y2 = line[0]
            angle = np.arctan2(y2 - y1, x2 - x1)
            angles.append(angle)
        
        avg_angle_deg = np.degrees(np.mean(angles))
        avgAngles.append(avg_angle_deg)

        if numframs == 7:
            numframs = 0
            avg_angle_deg_final = (np.mean(avgAngles))
            print(f"Average Path Angle: {avg_angle_deg_final:.2f} degrees")
 
        else: numframs+=1
        cv2.putText(frame, "Path Orientation :"+ str(np.round(avg_angle_deg_final, 2)), (5, 50), cv2.FONT_HERSHEY_COMPLEX, 
        2, (0, 0, 255), 2) 


    cv2.imshow("Robot Vision", frame)
    cv2.waitKey(200)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()