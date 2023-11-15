import cv2
import matplotlib.pyplot as plt

# Load your image
# image = cv2.imread(r"C:\Users\limah\Downloads\photo1699462329.jpeg")

def plot_hsv(image):
    # Convert the image to HSV color space
    hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # Extract the channels
    hue_channel = hsv_image[:, :, 0]
    saturation_channel = hsv_image[:, :, 1]

    # Create a 2D scatter plot
    plt.figure(figsize=(8, 6))
    plt.scatter(hue_channel, saturation_channel, c='b', s=1)
    plt.xlabel('Hue')
    plt.ylabel('Saturation')
    plt.title('2D HSV Color Space Visualization')
    plt.xlim(0, 179)  # Hue values range from 0 to 179 in OpenCV
    plt.ylim(0, 255)  # Saturation values range from 0 to 255
    plt.show()

# plot_hsv(image)


