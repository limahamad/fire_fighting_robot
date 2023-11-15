import requests
import imutils
import numpy as np
import cv2

url = "http://192.168.1.106:8080/shot.jpg"

img_resp = requests.get(url)
img_arr = np.array(bytearray(img_resp.content), dtype=np.uint8)
frame = cv2.imdecode(img_arr, -1)
frame = imutils.resize(frame, width=1000, height=1800)

img_resp = requests.get(url)
img_arr = np.array(bytearray(img_resp.content), dtype=np.uint8)
frame = cv2.imdecode(img_arr, -1)
frame = imutils.resize(frame, width=1000, height=1800)



