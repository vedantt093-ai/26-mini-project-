import cv2
import numpy as np
from tkinter import Tk, filedialog

Tk().withdraw()

path = filedialog.askopenfilename(
    title="Select Image",
    filetypes=[("Images","*.jpg *.jpeg *.png")]
)

if not path:
    exit()

img = cv2.imread(path)

mask = np.zeros(img.shape[:2], np.uint8)

bgdModel = np.zeros((1,65), np.float64)
fgdModel = np.zeros((1,65), np.float64)

rect = (20,20,img.shape[1]-40,img.shape[0]-40)

cv2.grabCut(
    img,
    mask,
    rect,
    bgdModel,
    fgdModel,
    5,
    cv2.GC_INIT_WITH_RECT
)

mask2 = np.where((mask==2)|(mask==0),0,1).astype("uint8")

result = img*mask2[:,:,np.newaxis]

cv2.imshow("Original",img)
cv2.imshow("Background Removed",result)

key=cv2.waitKey(0)

if key==ord("s"):
    save=filedialog.asksaveasfilename(
        defaultextension=".png"
    )
    if save:
        cv2.imwrite(save,result)

cv2.destroyAllWindows()