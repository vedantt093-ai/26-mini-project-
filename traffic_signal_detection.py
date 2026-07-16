import cv2
import numpy as np

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    red_lower1 = np.array([0, 120, 70])
    red_upper1 = np.array([10, 255, 255])

    red_lower2 = np.array([170, 120, 70])
    red_upper2 = np.array([180, 255, 255])

    yellow_lower = np.array([20, 100, 100])
    yellow_upper = np.array([35, 255, 255])

    green_lower = np.array([40, 50, 50])
    green_upper = np.array([90, 255, 255])

    red_mask = cv2.inRange(hsv, red_lower1, red_upper1) + cv2.inRange(hsv, red_lower2, red_upper2)
    yellow_mask = cv2.inRange(hsv, yellow_lower, yellow_upper)
    green_mask = cv2.inRange(hsv, green_lower, green_upper)

    red = cv2.countNonZero(red_mask)
    yellow = cv2.countNonZero(yellow_mask)
    green = cv2.countNonZero(green_mask)

    if red > yellow and red > green and red > 300:
        text = "RED SIGNAL"
        color = (0, 0, 255)
    elif yellow > red and yellow > green and yellow > 300:
        text = "YELLOW SIGNAL"
        color = (0, 255, 255)
    elif green > red and green > yellow and green > 300:
        text = "GREEN SIGNAL"
        color = (0, 255, 0)
    else:
        text = "NO SIGNAL"
        color = (255, 255, 255)

    cv2.putText(frame, text, (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1, color, 2)

    cv2.imshow("Traffic Signal Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()