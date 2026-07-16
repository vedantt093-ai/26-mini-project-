import cv2

image = cv2.imread("input.jpg")

resized = cv2.resize(image, (500, 500))

cropped = image[100:400, 100:400]

cv2.imshow("Original", image)
cv2.imshow("Resized", resized)
cv2.imshow("Cropped", cropped)

cv2.imwrite("resized_image.jpg", resized)
cv2.imwrite("cropped_image.jpg", cropped)

cv2.waitKey(0)
cv2.destroyAllWindows()