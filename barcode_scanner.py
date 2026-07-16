import cv2
from pyzbar.pyzbar import decode

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    for barcode in decode(frame):
        x, y, w, h = barcode.rect

        data = barcode.data.decode("utf-8")
        barcode_type = barcode.type

        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

        text = f"{barcode_type}: {data}"
        cv2.putText(frame, text, (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6,
                    (0, 255, 0), 2)

    cv2.imshow("Barcode Scanner", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()