import cv2
from tkinter import Tk, filedialog

Tk().withdraw()

path = filedialog.askopenfilename(
    title="Select Image"
)

if not path:
    exit()

img = cv2.imread(path)

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

blur = cv2.GaussianBlur(gray, (5, 5), 0)

_, thresh = cv2.threshold(
    blur,
    60,
    255,
    cv2.THRESH_BINARY
)

contours, _ = cv2.findContours(
    thresh,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)

output = img.copy()

for contour in contours:

    area = cv2.contourArea(contour)

    if area < 500:
        continue

    peri = cv2.arcLength(contour, True)

    approx = cv2.approxPolyDP(
        contour,
        0.02 * peri,
        True
    )

    x, y, w, h = cv2.boundingRect(approx)

    sides = len(approx)

    if sides == 3:
        shape = "Triangle"

    elif sides == 4:

        ratio = w / float(h)

        if 0.95 <= ratio <= 1.05:
            shape = "Square"
        else:
            shape = "Rectangle"

    elif sides == 5:
        shape = "Pentagon"

    elif sides == 6:
        shape = "Hexagon"

    else:
        shape = "Circle"

    cv2.drawContours(
        output,
        [approx],
        -1,
        (0, 255, 0),
        2
    )

    cv2.putText(
        output,
        shape,
        (x, y - 10),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 0, 0),
        2
    )

cv2.imshow("Shape Detection", output)

if cv2.waitKey(0) == ord("s"):

    save = filedialog.asksaveasfilename(
        defaultextension=".jpg"
    )

    if save:
        cv2.imwrite(save, output)

cv2.destroyAllWindows()