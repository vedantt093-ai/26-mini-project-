import cv2
import numpy as np
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import messagebox
from flask import Flask
from datetime import datetime

# ---------- SQLite ----------
conn = sqlite3.connect("attendance.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS attendance(
id INTEGER PRIMARY KEY AUTOINCREMENT,
date TEXT,
time TEXT,
status TEXT
)
""")
conn.commit()

# ---------- Flask ----------
app = Flask(__name__)

@app.route("/")
def home():
    return "Attendance System Running"

# ---------- Face Detector ----------
face = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

cap = cv2.VideoCapture(0)

attendance_saved = False

while True:

    ret, frame = cap.read()

    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face.detectMultiScale(gray,1.3,5)

    for (x,y,w,h) in faces:

        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)

        cv2.putText(frame,
                    "Attendance Marked",
                    (x,y-10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (255,0,0),
                    2)

        if not attendance_saved:

            now = datetime.now()

            date = now.strftime("%d-%m-%Y")
            time = now.strftime("%H:%M:%S")

            cur.execute(
                "INSERT INTO attendance(date,time,status) VALUES(?,?,?)",
                (date,time,"Present")
            )

            conn.commit()
            attendance_saved = True

    cv2.imshow("Attendance System",frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()

# ---------- Pandas ----------
df = pd.read_sql_query(
    "SELECT * FROM attendance",
    conn
)

print(df)

# ---------- Matplotlib ----------
plt.bar(df["id"], [1]*len(df))
plt.title("Attendance Report")
plt.xlabel("Student")
plt.ylabel("Present")
plt.show()

# ---------- Tkinter ----------
root = tk.Tk()
root.withdraw()

messagebox.showinfo(
    "Attendance",
    f"Attendance Saved\nTotal Records : {len(df)}"
)

conn.close()

# ---------- Flask ----------
if __name__=="__main__":
    app.run(debug=True)