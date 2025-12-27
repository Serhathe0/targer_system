import cv2

def mouse_event(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        print(f"clicked: ({x}, {y})")

cap = cv2.VideoCapture(0)
cv2.namedWindow("camera")
cv2.setMouseCallback("camera", mouse_event)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("camera", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
