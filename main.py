import cv2
import numpy as np

# Open camera
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Camera not working")
    exit()

def identify_color(h, s, v):
    if v < 50:
        return "Black"
    if s < 40 and v > 200:
        return "White"
    if s < 40:
        return "Gray"

    if h < 10 or h >= 170:
        return "Red"
    elif 10 <= h < 20:
        return "Orange"
    elif 20 <= h < 35:
        return "Yellow"
    elif 35 <= h < 85:
        return "Green"
    elif 85 <= h < 100:
        return "Cyan"
    elif 100 <= h < 130:
        return "Blue"
    elif 130 <= h < 160:
        return "Purple"
    else:
        return "Pink"

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Resize for stability
    frame = cv2.resize(frame, (640, 480))

    # Center point
    h, w, _ = frame.shape
    cx, cy = w // 2, h // 2

    # Draw center box
    cv2.rectangle(frame, (cx-30, cy-30), (cx+30, cy+30), (255, 255, 255), 2)

    # Get pixel color
    bgr = frame[cy, cx]
    hsv = cv2.cvtColor(np.uint8([[bgr]]), cv2.COLOR_BGR2HSV)[0][0]

    color_name = identify_color(hsv[0], hsv[1], hsv[2])

    # Display info
    cv2.putText(frame, f"Color: {color_name}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.putText(frame, f"HSV: {tuple(hsv)}", (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

    cv2.imshow("Color Identifier (Press Q to Exit)", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
