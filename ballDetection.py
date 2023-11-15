import cv2
import numpy as np

image = cv2.imread(r"C:\Users\limah\OneDrive\Desktop\fireFighter\Screenshot 2023-11-03 165218.png")
hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
lower_color = np.array([0, 0, 160])
upper_color = np.array([255, 255, 255])
mask = cv2.inRange(hsv_image, lower_color, upper_color)

cv2.imshow('w', mask)
cv2.waitKey(0)
contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
for contour in contours:        

    if cv2.contourArea(contour):  # Adjust the area threshold as needed
        print(cv2.contourArea(contour))
        (x, y), radius = cv2.minEnclosingCircle(contour)
        center = (int(x), int(y))
        radius = int(radius)
        if  radius < 20: 
            cv2.circle(image, center, radius, (0, 255, 0), 2)

cv2.imshow("Ping Pong Ball Detection", image)
cv2.waitKey(0)
cv2.destroyAllWindows()