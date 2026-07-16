import cv2
import numpy as np
from tkinter import Tk, filedialog
import os


def order_points(points):
    rect = np.zeros((4, 2), dtype="float32")

    s = points.sum(axis=1)
    rect[0] = points[np.argmin(s)]      # Top-left
    rect[2] = points[np.argmax(s)]      # Bottom-right

    diff = np.diff(points, axis=1)
    rect[1] = points[np.argmin(diff)]   # Top-right
    rect[3] = points[np.argmax(diff)]   # Bottom-left

    return rect


# Hide tkinter root window
Tk().withdraw()

# Select image
image_path = filedialog.askopenfilename(
    title="Select Document Image",
    filetypes=[
        ("Image Files", "*.jpg *.jpeg *.png *.bmp")
    ]
)

if not image_path:
    print("No image selected.")
    exit()

image = cv2.imread(image_path)

if image is None:
    print("Failed to load image.")
    exit()

original = image.copy()

# Resize for processing
height = 700
ratio = image.shape[0] / height
image = cv2.resize(image, (int(image.shape[1] / ratio), height))

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (5, 5), 0)

edges = cv2.Canny(blur, 75, 200)

contours, _ = cv2.findContours(
    edges,
    cv2.RETR_LIST,
    cv2.CHAIN_APPROX_SIMPLE
)

contours = sorted(contours, key=cv2.contourArea, reverse=True)

document = None

for contour in contours:

    perimeter = cv2.arcLength(contour, True)

    approx = cv2.approxPolyDP(
        contour,
        0.02 * perimeter,
        True
    )

    if len(approx) == 4:
        document = approx
        break

if document is None:
    print("Document not detected.")
    cv2.imshow("Edges", edges)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    exit()

cv2.drawContours(image, [document], -1, (0, 255, 0), 3)

pts = document.reshape(4, 2) * ratio
rect = order_points(pts)

(tl, tr, br, bl) = rect

widthA = np.linalg.norm(br - bl)
widthB = np.linalg.norm(tr - tl)
maxWidth = max(int(widthA), int(widthB))

heightA = np.linalg.norm(tr - br)
heightB = np.linalg.norm(tl - bl)
maxHeight = max(int(heightA), int(heightB))

destination = np.array([
    [0, 0],
    [maxWidth - 1, 0],
    [maxWidth - 1, maxHeight - 1],
    [0, maxHeight - 1]
], dtype="float32")

matrix = cv2.getPerspectiveTransform(rect, destination)

scanned = cv2.warpPerspective(
    original,
    matrix,
    (maxWidth, maxHeight)
)

# Optional black & white effect
gray_scan = cv2.cvtColor(scanned, cv2.COLOR_BGR2GRAY)

bw = cv2.adaptiveThreshold(
    gray_scan,
    255,
    cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
    cv2.THRESH_BINARY,
    11,
    2
)

# Save output
save_path = filedialog.asksaveasfilename(
    title="Save Scanned Document",
    defaultextension=".jpg",
    initialfile="scanned_document.jpg",
    filetypes=[
        ("JPEG Image", "*.jpg"),
        ("PNG Image", "*.png")
    ]
)

if save_path:
    cv2.imwrite(save_path, bw)
    print(f"\nDocument saved successfully!\n{save_path}")

cv2.imshow("Detected Document", image)
cv2.imshow("Edges", edges)
cv2.imshow("Scanned Document", bw)

cv2.waitKey(0)
cv2.destroyAllWindows()