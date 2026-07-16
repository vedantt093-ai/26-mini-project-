import cv2
import mediapipe as mp
import pyautogui

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
draw = mp.solutions.drawing_utils

screen_w, screen_h = pyautogui.size()

cap = cv2.VideoCapture(0)

while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    h, w, _ = frame.shape

    if result.multi_hand_landmarks:
        hand = result.multi_hand_landmarks[0]
        draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

        lm = hand.landmark

        index_x = int(lm[8].x * w)
        index_y = int(lm[8].y * h)

        screen_x = screen_w / w * index_x
        screen_y = screen_h / h * index_y

        pyautogui.moveTo(screen_x, screen_y)

        thumb_x = int(lm[4].x * w)
        thumb_y = int(lm[4].y * h)

        distance = ((index_x - thumb_x) ** 2 + (index_y - thumb_y) ** 2) ** 0.5

        if distance < 30:
            pyautogui.click()

        cv2.circle(frame, (index_x, index_y), 10, (0, 255, 0), -1)

    cv2.imshow("Virtual Mouse", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()