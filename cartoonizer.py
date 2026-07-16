import cv2

# Read image
image = cv2.imread("input.jpg")

if image is None:
    print("Image not found!")
    exit()

# Resize while maintaining quality
image = cv2.resize(image, (800, 600))

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Reduce noise
gray = cv2.medianBlur(gray, 7)

# Detect edges
edges = cv2.adaptiveThreshold(
    gray,
    255,
    cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
    cv2.THRESH_BINARY,
    9,
    2
)

# Smooth colors
color = image.copy()

for _ in range(2):
    color = cv2.bilateralFilter(color, 9, 200, 200)

# Combine
cartoon = cv2.bitwise_and(color, color, mask=edges)

cv2.imwrite("output_cartoon.jpg", cartoon)

cv2.imshow("Original", image)
cv2.imshow("Edges", edges)
cv2.imshow("Cartoon", cartoon)

cv2.waitKey(0)
cv2.destroyAllWindows()