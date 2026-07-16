# import cv2
# from pyzbar.pyzbar import decode

# cap = cv2.VideoCapture(0)

# while True:
#     ret, frame = cap.read()

#     if not ret:
#         break

#     for qr in decode(frame):
#         data = qr.data.decode("utf-8")

#         x, y, w, h = qr.rect

#         cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

#         cv2.putText(
#             frame,
#             data,
#             (x, y - 10),
#             cv2.FONT_HERSHEY_SIMPLEX,
#             0.7,
#             (0, 255, 0),
#             2,
#         )

#         print("QR Code:", data)

#     cv2.imshow("QR Code Scanner", frame)

#     if cv2.waitKey(1) & 0xFF == ord("q"):
#         break

# cap.release()
# cv2.destroyAllWindows()


import cv2

# Initialize QR Code detector
detector = cv2.QRCodeDetector()

# Open webcam
cap = cv2.VideoCapture(0)

print("Press 'Q' to exit.")

while True:
    ret, frame = cap.read()

    if not ret:
        break

    # Detect and decode QR code
    data, bbox, _ = detector.detectAndDecode(frame)

    if bbox is not None:
        # Draw bounding box
        bbox = bbox.astype(int)
        for i in range(len(bbox[0])):
            pt1 = tuple(bbox[0][i])
            pt2 = tuple(bbox[0][(i + 1) % len(bbox[0])])
            cv2.line(frame, pt1, pt2, (0, 255, 0), 2)

        if data:
            cv2.putText(
                frame,
                data,
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2,
            )
            print("QR Code:", data)

    cv2.imshow("QR Code Scanner", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()