import os, math, time, urllib.request
import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "hand_landmarker.task")

if not os.path.exists(MODEL_PATH):
    print("Downloading hand_landmarker.task...")
    urllib.request.urlretrieve(
        "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task",
        MODEL_PATH
    )

detector = vision.HandLandmarker.create_from_options(
    vision.HandLandmarkerOptions(
        base_options=python.BaseOptions(model_asset_path=MODEL_PATH),
        num_hands=1
    )
)

def classify_pose(lm):
    index_up  = lm[8].y  < lm[6].y
    middle_up = lm[12].y < lm[10].y
    ring_up   = lm[16].y < lm[14].y
    pinky_up  = lm[20].y < lm[18].y

    if index_up and middle_up and ring_up and pinky_up:
        return "OPEN_PALM"
    if index_up and middle_up and not ring_up and not pinky_up:
        return "PEACE_SIGN"
    if index_up and pinky_up and not middle_up and not ring_up:
        return "HORNS"
    if not index_up and not middle_up and not ring_up and not pinky_up:
        return "FIST"
    return "CONTROL"

verts = np.array([[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]], dtype=float)
edges = [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7)]

cap = cv2.VideoCapture(0)
angle_x, angle_y, scale = 0.4, 0.4, 120.0
last_trigger = 0.0
status_msg = "READY"

while cap.isOpened():
    ok, frame = cap.read()
    if not ok:
        break
    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape
    hud = np.zeros_like(frame)

    mp_img = mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
    res = detector.detect(mp_img)

    pose = "NONE"
    if res.hand_landmarks:
        lm = res.hand_landmarks[0]
        pose = classify_pose(lm)

        if pose == "CONTROL":
            angle_y = (lm[8].x - 0.5) * 6.0
            angle_x = (lm[8].y - 0.5) * 6.0
            pinch = math.hypot(lm[4].x - lm[8].x, lm[4].y - lm[8].y)
            scale = max(50.0, min(300.0, pinch * 600.0))
        elif time.time() - last_trigger > 2.0:
            last_trigger = time.time()
            if pose == "OPEN_PALM":
                angle_x, angle_y, scale = 0.4, 0.4, 120.0
                status_msg = "CMD: RESET HOLOGRAM"
            elif pose == "PEACE_SIGN":
                status_msg = "CMD: SYSTEM DIAGNOSTIC"
            elif pose == "FIST":
                status_msg = "CMD: TOGGLE MEDIA"
            elif pose == "HORNS":
                status_msg = "CMD: HOUSE PARTY PROTOCOL"
            print(status_msg, flush=True)

        for pt in lm:
            cv2.circle(hud, (int(pt.x * w), int(pt.y * h)), 4, (255, 200, 0), -1)

    rx = np.array([[1,0,0],[0,math.cos(angle_x),-math.sin(angle_x)],[0,math.sin(angle_x),math.cos(angle_x)]])
    ry = np.array([[math.cos(angle_y),0,math.sin(angle_y)],[0,1,0],[-math.sin(angle_y),0,math.cos(angle_y)]])
    pts_2d = []
    for v in verts:
        r = ry @ (rx @ v)
        z = r[2] + 4.0
        pts_2d.append((int(w/2 + (r[0]*scale*2.5)/z), int(h/2 + (r[1]*scale*2.5)/z)))

    for a, b in edges:
        cv2.line(hud, pts_2d[a], pts_2d[b], (255, 255, 0), 2)

    cv2.putText(hud, f"POSE: {pose} | {status_msg}", (20, h - 25), cv2.FONT_HERSHEY_SIMPLEX, 0.65, (255, 255, 0), 2)
    cv2.imshow("Jarvis Gesture HUD", hud)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()