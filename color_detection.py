import cv2
import numpy as np
from tkinter import Tk, filedialog

# -----------------------------
# Select Image
# -----------------------------
Tk().withdraw()

image_path = filedialog.askopenfilename(
    title="Select an Image",
    filetypes=[
        ("Image Files", "*.jpg *.jpeg *.png *.bmp")
    ]
)

if not image_path:
    print("No image selected.")
    exit()

img = cv2.imread(image_path)

if img is None:
    print("Failed to load image.")
    exit()

display = img.copy()

font = cv2.FONT_HERSHEY_SIMPLEX


# -----------------------------
# Basic Color Detection
# -----------------------------
def get_color_name(r, g, b):

    if r > 200 and g < 80 and b < 80:
        return "Red"

    elif g > 200 and r < 80 and b < 80:
        return "Green"

    elif b > 200 and r < 80 and g < 80:
        return "Blue"

    elif r > 200 and g > 200 and b < 80:
        return "Yellow"

    elif r > 220 and g > 120 and b < 80:
        return "Orange"

    elif r > 200 and g > 200 and b > 200:
        return "White"

    elif r < 50 and g < 50 and b < 50:
        return "Black"

    elif r > 150 and b > 150:
        return "Purple"

    elif g > 150 and b > 150:
        return "Cyan"

    elif r > 180 and g > 100 and b > 150:
        return "Pink"

    else:
        return "Unknown"


# -----------------------------
# Mouse Event
# -----------------------------
def mouse(event, x, y, flags, param):

    global display

    if event == cv2.EVENT_MOUSEMOVE:

        display = img.copy()

        b, g, r = img[y, x]

        hsv = cv2.cvtColor(
            np.uint8([[[b, g, r]]]),
            cv2.COLOR_BGR2HSV
        )[0][0]

        color_name = get_color_name(r, g, b)

        # Dark panel
        cv2.rectangle(display, (0, 0), (display.shape[1], 140), (40, 40, 40), -1)

        # Color Preview Box
        cv2.rectangle(display, (20, 20), (100, 100), (int(b), int(g), int(r)), -1)
        cv2.rectangle(display, (20, 20), (100, 100), (255, 255, 255), 2)

        cv2.putText(display,
                    f"Color : {color_name}",
                    (130, 35),
                    font,
                    0.8,
                    (255, 255, 255),
                    2)

        cv2.putText(display,
                    f"RGB : ({r}, {g}, {b})",
                    (130, 65),
                    font,
                    0.7,
                    (0, 255, 255),
                    2)

        cv2.putText(display,
                    f"HSV : ({hsv[0]}, {hsv[1]}, {hsv[2]})",
                    (130, 95),
                    font,
                    0.7,
                    (0, 255, 0),
                    2)

        cv2.putText(display,
                    f"HEX : #{r:02X}{g:02X}{b:02X}",
                    (500, 35),
                    font,
                    0.7,
                    (255, 255, 255),
                    2)

        cv2.putText(display,
                    f"Pixel : ({x}, {y})",
                    (500, 70),
                    font,
                    0.7,
                    (255, 255, 0),
                    2)


# -----------------------------
# Window
# -----------------------------
cv2.namedWindow("Professional Color Detector")

cv2.setMouseCallback("Professional Color Detector", mouse)

while True:

    cv2.imshow("Professional Color Detector", display)

    key = cv2.waitKey(1) & 0xFF

    if key == ord("q"):
        break

cv2.destroyAllWindows()