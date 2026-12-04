import os
import time
import cv2

BASE_DIR = "dataset/raw"
CLASSES = {
    ord("1"): "pen",
    ord("2"): "banknote",
    ord("3"): "cap",
}

for folder in CLASSES.values():
    os.makedirs(os.path.join(BASE_DIR, folder), exist_ok=True)

counts = {
    name: len(os.listdir(os.path.join(BASE_DIR, name)))
    for name in CLASSES.values()
}

cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

print("Teclas: [1] Pen | [2] Banknote | [3] Cap | [Q] Sair")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    display = frame.copy()
    status = f"Pen: {counts['pen']} | Banknote: {counts['banknote']} | Cap: {counts['cap']}"
    cv2.putText(display, status, (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
    cv2.putText(display, "[1] Pen  [2] Banknote  [3] Cap  [Q] Quit", (20, 75),
                cv2.FONT_HERSHEY_SIMPLEX, 0.65, (255, 255, 255), 2)

    cv2.imshow("Dataset Capture", display)
    key = cv2.waitKey(1) & 0xFF

    if key in CLASSES:
        label = CLASSES[key]
        filename = f"{label}_{int(time.time() * 1000)}.jpg"
        filepath = os.path.join(BASE_DIR, label, filename)
        cv2.imwrite(filepath, frame)
        counts[label] += 1
    elif key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()