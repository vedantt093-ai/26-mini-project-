import cv2
from tkinter import Tk, filedialog

# -----------------------------
# Select Image
# -----------------------------
Tk().withdraw()

image_path = filedialog.askopenfilename(
    title="Select an Image",
    filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp")]
)

if not image_path:
    print("No image selected.")
    exit()

image = cv2.imread(image_path)

if image is None:
    print("Failed to load image.")
    exit()

# -----------------------------
# Blur Detection
# -----------------------------
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

blur_score = cv2.Laplacian(gray, cv2.CV_64F).var()

THRESHOLD = 100

if blur_score < THRESHOLD:
    status = "BLURRY"
    color = (0, 0, 255)
else:
    status = "SHARP"
    color = (0, 255, 0)

display = image.copy()

cv2.rectangle(display, (10, 10), (560, 100), (40, 40, 40), -1)

cv2.putText(
    display,
    f"Image Status : {status}",
    (25, 45),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.8,
    color,
    2
)

cv2.putText(
    display,
    f"Blur Score : {blur_score:.2f}",
    (25, 80),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.8,
    (255, 255, 255),
    2
)

cv2.imshow("Blur Detection System", display)

print("\n========== RESULT ==========")
print("Status     :", status)
print("Blur Score :", round(blur_score, 2))

key = cv2.waitKey(0)

if key == ord("s"):

    save_path = filedialog.asksaveasfilename(
        title="Save Result",
        defaultextension=".jpg",
        initialfile="blur_result.jpg",
        filetypes=[
            ("JPEG", "*.jpg"),
            ("PNG", "*.png")
        ]
    )

    if save_path:
        cv2.imwrite(save_path, display)
        print("Result saved successfully!")

cv2.destroyAllWindows()