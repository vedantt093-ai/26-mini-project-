import cv2

# Load image
image = cv2.imread("input.jpg")

if image is None:
    print("Error: input.jpg not found!")
    exit()

# Resize image
image = cv2.resize(image, (800, 600))

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Invert image
inverted = 255 - gray

# Blur inverted image
blur = cv2.GaussianBlur(inverted, (21, 21), 0)

# Invert blurred image
inverted_blur = 255 - blur

# Create pencil sketch
sketch = cv2.divide(gray, inverted_blur, scale=256)

# Save output
cv2.imwrite("output_sketch.jpg", sketch)

# Display images
cv2.imshow("Original Image", image)
cv2.imshow("Pencil Sketch", sketch)

cv2.waitKey(0)
cv2.destroyAllWindows()