import cv2
from ultralytics import YOLO

model = YOLO('yolov8n.pt')
cap = cv2.VideoCapture(0)

trackers = cv2.legacy.MultiTracker_create()
targets = []  
auto_targets = [] 

def mouse_event(event, x, y, flags, param):
    global targets, trackers, frame, auto_targets

    if event == cv2.EVENT_LBUTTONDOWN:
        for i, box in enumerate(auto_targets):
            x1, y1, x2, y2 = box
            if x1 <= x <= x2 and y1 <= y <= y2:
               
                already_selected = False
                for tx1, ty1, tx2, ty2 in targets:
                  
                    if (x1 == tx1 and y1 == ty1 and x2 == tx2 and y2 == ty2):
                        already_selected = True
                        break
                if not already_selected:
                    w, h = x2 - x1, y2 - y1
                    tracker = cv2.legacy.TrackerCSRT_create()
                    trackers.add(tracker, frame, (x1, y1, w, h))
                    targets.append((x1, y1, x2, y2))
                    auto_targets.pop(i)
                    print(f"targetted(turned red): {x1},{y1},{x2},{y2}")
                else:
                    print("this target already targtted")
                break


cv2.namedWindow("follow")
current_boxes = []

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame)
    current_boxes = []
    auto_targets.clear()

    for result in results:
        boxes = result.boxes.xyxy.cpu().numpy()
        class_ids = result.boxes.cls.cpu().numpy()

        for box, cls in zip(boxes, class_ids):
            x1, y1, x2, y2 = box.astype(int)
            # Sadece 'person' sınıfı
            if model.names[int(cls)] == 'person':
                auto_targets.append((x1, y1, x2, y2))
            current_boxes.append((x1, y1, x2, y2))

    cv2.setMouseCallback("follow", mouse_event, auto_targets)

    
    success, boxes = trackers.update(frame)

    for i, newbox in enumerate(boxes):
        x, y, w, h = [int(v) for v in newbox]
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 3)
        cv2.putText(frame, f"ENEMY {i+1}", (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

    # Yeşil otomatik kutuları çiz
    for box in auto_targets:
        x1, y1, x2, y2 = box
        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(frame, "HUMAN", (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    cv2.imshow("follow", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
