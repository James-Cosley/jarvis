import os
import io
import json
import time
import math
import ctypes
from collections import deque

import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import pyautogui
import win32gui
import win32con
import win32clipboard
from PIL import ImageGrab

# Disable PyAutoGUI corner fail-safe so air cursor can reach screen edges
pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0

HUD_STATE_FILE = "hud_state.json"
MODEL_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hand_landmarker.task")
WINDOW_NAME = "JARVIS_HUD_OVERLAY"

# Windows Virtual Key codes for global exit
VK_CONTROL = 0x11
VK_Q = 0x51
VK_ESCAPE = 0x1B

# Hand skeleton connections (21 MediaPipe landmarks)
HAND_CONNECTIONS = [
    (0, 1), (1, 2), (2, 3), (3, 4),
    (0, 5), (5, 6), (6, 7), (7, 8),
    (5, 9), (9, 10), (10, 11), (11, 12),
    (9, 13), (13, 14), (14, 15), (15, 16),
    (13, 17), (0, 17), (17, 18), (18, 19), (19, 20),
]

# Suit color palettes (BGR format for OpenCV)
THEMES = {
    "cyan": {
        "primary": (248, 189, 56),    # #38BDF8
        "secondary": (212, 114, 6),   # #06B6D4
        "accent": (255, 240, 180),
    },
    "stealth": {
        "primary": (68, 68, 239),     # #EF4444 Crimson
        "secondary": (38, 38, 185),   # #B91C1C
        "accent": (180, 180, 255),
    },
    "gold": {
        "primary": (36, 191, 251),    # #FBBF24 Mark XLII Gold
        "secondary": (11, 158, 245),  # #F59E0B
        "accent": (200, 245, 255),
    },
}


def is_quit_pressed():
    ctrl = ctypes.windll.user32.GetAsyncKeyState(VK_CONTROL) & 0x8000
    q = ctypes.windll.user32.GetAsyncKeyState(VK_Q) & 0x8000
    esc = ctypes.windll.user32.GetAsyncKeyState(VK_ESCAPE) & 0x8000
    return bool((ctrl and q) or esc)


def make_window_clickthrough(win_name, screen_w, screen_h):
    hwnd = win32gui.FindWindow(None, win_name)
    if not hwnd:
        return
    style = win32gui.GetWindowLong(hwnd, win32con.GWL_STYLE)
    style &= ~(win32con.WS_CAPTION | win32con.WS_THICKFRAME)
    style |= win32con.WS_POPUP
    win32gui.SetWindowLong(hwnd, win32con.GWL_STYLE, style)

    ex_style = win32gui.GetWindowLong(hwnd, win32con.GWL_EXSTYLE)
    ex_style |= (
        win32con.WS_EX_LAYERED
        | win32con.WS_EX_TRANSPARENT
        | win32con.WS_EX_TOPMOST
        | win32con.WS_EX_NOACTIVATE
    )
    win32gui.SetWindowLong(hwnd, win32con.GWL_EXSTYLE, ex_style)
    # Pure black pixels (0, 0, 0) become 100% transparent
    win32gui.SetLayeredWindowAttributes(hwnd, 0x000000, 255, win32con.LWA_COLORKEY)
    win32gui.SetWindowPos(
        hwnd,
        win32con.HWND_TOPMOST,
        0,
        0,
        screen_w,
        screen_h,
        win32con.SWP_FRAMECHANGED | win32con.SWP_NOACTIVATE,
    )


def read_hud_state():
    default_state = {"voice_status": "IDLE", "theme": "cyan"}
    if not os.path.exists(HUD_STATE_FILE):
        return default_state
    try:
        with open(HUD_STATE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            default_state.update(data)
    except Exception:
        pass
    return default_state


def update_hud_state(updates):
    state = read_hud_state()
    state.update(updates)
    tmp_file = HUD_STATE_FILE + ".tmp"
    try:
        with open(tmp_file, "w", encoding="utf-8") as f:
            json.dump(state, f)
        os.replace(tmp_file, HUD_STATE_FILE)
    except Exception:
        pass


def copy_image_to_clipboard(pil_img):
    output = io.BytesIO()
    pil_img.convert("RGB").save(output, "BMP")
    data = output.getvalue()[14:]
    output.close()
    win32clipboard.OpenClipboard()
    try:
        win32clipboard.EmptyClipboard()
        win32clipboard.SetClipboardData(win32clipboard.CF_DIB, data)
    finally:
        win32clipboard.CloseClipboard()


def get_finger_states(lm):
    """Returns [index, middle, ring, pinky] booleans (True = extended)."""
    tips = [8, 12, 16, 20]
    pips = [6, 10, 14, 18]
    return [lm[tip].y < lm[pip].y for tip, pip in zip(tips, pips)]


class TwoHandFrameCapture:
    def __init__(self):
        self.prev_diag = None
        self.cooldown_until = 0.0
        self.flash_until = 0.0
        self.last_box = None

    @staticmethod
    def _is_l_pose(lm):
        index_open = lm[8].y < lm[6].y
        others_curled = (
            lm[12].y > lm[10].y
            and lm[16].y > lm[14].y
            and lm[20].y > lm[18].y
        )
        thumb_spread = math.hypot(lm[4].x - lm[5].x, lm[4].y - lm[5].y) > 0.08
        return index_open and others_curled and thumb_spread

    def update(self, hand_landmarks_list, screen_w, screen_h, frame, theme):
        now = time.time()
        primary = theme["primary"]
        accent = theme["accent"]

        if now < self.flash_until and self.last_box:
            x1, y1, x2, y2 = self.last_box
            cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 255, 255), 4)
            cv2.putText(
                frame,
                "CAPTURED TO CLIPBOARD",
                (x1, max(32, y1 - 12)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 255),
                2,
            )
            return True

        if not hand_landmarks_list or len(hand_landmarks_list) < 2:
            self.prev_diag = None
            return False

        h1 = hand_landmarks_list[0]
        h2 = hand_landmarks_list[1]

        if not (self._is_l_pose(h1) and self._is_l_pose(h2)):
            self.prev_diag = None
            return False

        p1 = (int((1.0 - h1[8].x) * screen_w), int(h1[8].y * screen_h))
        p2 = (int((1.0 - h2[8].x) * screen_w), int(h2[8].y * screen_h))

        x1, x2 = min(p1[0], p2[0]), max(p1[0], p2[0])
        y1, y2 = min(p1[1], p2[1]), max(p1[1], p2[1])

        if (x2 - x1) < 60 or (y2 - y1) < 60:
            return True

        cv2.rectangle(frame, (x1, y1), (x2, y2), primary, 2)
        b = 24
        for cx, cy, dx, dy in [
            (x1, y1, 1, 1),
            (x2, y1, -1, 1),
            (x1, y2, 1, -1),
            (x2, y2, -1, -1),
        ]:
            cv2.line(frame, (cx, cy), (cx + dx * b, cy), accent, 3)
            cv2.line(frame, (cx, cy), (cx, cy + dy * b), accent, 3)

        cv2.putText(
            frame,
            f"FRAME [{x2 - x1}x{y2 - y1}] - SPREAD TO CAPTURE",
            (x1, max(28, y1 - 10)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            primary,
            2,
        )

        diag = math.hypot(x2 - x1, y2 - y1)

        if (
            self.prev_diag is not None
            and (diag - self.prev_diag) > 95
            and now > self.cooldown_until
        ):
            self.cooldown_until = now + 2.0
            self.flash_until = now + 0.6
            self.last_box = (x1, y1, x2, y2)
            self.prev_diag = None

            shot = ImageGrab.grab(bbox=(x1, y1, x2, y2))
            shot.save("last_hud_capture.png")
            copy_image_to_clipboard(shot)
            update_hud_state({"last_capture": "last_hud_capture.png", "capture_ts": now})
            return True

        self.prev_diag = diag
        return True


class TwoHandPinchZoom:
    """Pull two open palms apart to zoom in (Ctrl + +) or push together to zoom out (Ctrl + -)."""

    def __init__(self):
        self.anchor_dist = None
        self.last_zoom_time = 0.0
        self.status_label = ""
        self.label_until = 0.0

    @staticmethod
    def _is_open_palm(lm):
        return all(get_finger_states(lm))

    def update(self, hand_landmarks_list, screen_w, screen_h, frame, theme):
        now = time.time()
        primary = theme["primary"]
        secondary = theme["secondary"]
        accent = theme["accent"]

        if not hand_landmarks_list or len(hand_landmarks_list) < 2:
            self.anchor_dist = None
            return False

        h1 = hand_landmarks_list[0]
        h2 = hand_landmarks_list[1]

        if not (self._is_open_palm(h1) and self._is_open_palm(h2)):
            self.anchor_dist = None
            return False

        # Palm centers (landmark 9 = middle MCP)
        p1 = (int((1.0 - h1[9].x) * screen_w), int(h1[9].y * screen_h))
        p2 = (int((1.0 - h2[9].x) * screen_w), int(h2[9].y * screen_h))
        mid = ((p1[0] + p2[0]) // 2, (p1[1] + p2[1]) // 2)
        dist = math.hypot(p2[0] - p1[0], p2[1] - p1[1])

        if self.anchor_dist is None:
            self.anchor_dist = dist

        # Draw holographic zoom bridge between palms
        cv2.line(frame, p1, p2, primary, 2)
        cv2.circle(frame, p1, 22, accent, 2)
        cv2.circle(frame, p2, 22, accent, 2)
        cv2.circle(frame, mid, 8, secondary, -1)

        delta = dist - self.anchor_dist
        step_threshold = 65  # pixels of spread/pinch per zoom tick

        if abs(delta) >= step_threshold and (now - self.last_zoom_time) > 0.14:
            if delta > 0:
                pyautogui.hotkey("ctrl", "add")
                self.status_label = "ZOOM IN (+)"
            else:
                pyautogui.hotkey("ctrl", "subtract")
                self.status_label = "ZOOM OUT (-)"

            self.anchor_dist = dist
            self.last_zoom_time = now
            self.label_until = now + 0.5

        label = self.status_label if now < self.label_until else "TWO-HAND ZOOM READY"
        cv2.putText(
            frame,
            label,
            (mid[0] - 95, max(32, mid[1] - 24)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            accent,
            2,
        )
        return True


class FistWindowGrabber:
    """Quick fist tap clears laser strokes; holding a fist grabs and moves the active window."""

    def __init__(self):
        self.fist_start = None
        self.dragging = False
        self.target_hwnd = None
        self.grab_offset = (0, 0)
        self.win_size = (0, 0)
        self.smooth_wx = 0
        self.smooth_wy = 0

    def reset(self):
        was_tap = (
            self.fist_start is not None
            and not self.dragging
            and (time.time() - self.fist_start) < 0.35
        )
        self.fist_start = None
        self.dragging = False
        self.target_hwnd = None
        return was_tap

    def update(self, palm_x, palm_y, screen_w, screen_h, frame, theme):
        now = time.time()
        primary = theme["primary"]
        accent = theme["accent"]

        if self.fist_start is None:
            self.fist_start = now
            return

        hold_duration = now - self.fist_start

        # Charge ring before locking onto the active window
        if not self.dragging:
            progress = min(1.0, hold_duration / 0.35)
            cv2.ellipse(
                frame,
                (palm_x, palm_y),
                (28, 28),
                -90,
                0,
                int(360 * progress),
                accent,
                3,
            )
            if hold_duration >= 0.35:
                hwnd = win32gui.GetForegroundWindow()
                overlay_hwnd = win32gui.FindWindow(None, WINDOW_NAME)
                if hwnd and hwnd != overlay_hwnd and win32gui.IsWindowVisible(hwnd):
                    # Restore window if maximized so it can be freely dragged
                    placement = win32gui.GetWindowPlacement(hwnd)
                    if placement[1] == win32con.SW_SHOWMAXIMIZED:
                        win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
                    rect = win32gui.GetWindowRect(hwnd)
                    win_x, win_y = rect[0], rect[1]
                    win_w, win_h = rect[2] - rect[0], rect[3] - rect[1]
                    self.target_hwnd = hwnd
                    self.grab_offset = (palm_x - win_x, palm_y - win_y)
                    self.win_size = (win_w, win_h)
                    self.smooth_wx, self.smooth_wy = win_x, win_y
                    self.dragging = True
            return

        if self.dragging and self.target_hwnd:
            target_x = palm_x - self.grab_offset[0]
            target_y = palm_y - self.grab_offset[1]

            # Keep at least 80px of the window inside screen bounds
            win_w, win_h = self.win_size
            target_x = max(-win_w + 80, min(screen_w - 80, target_x))
            target_y = max(0, min(screen_h - 80, target_y))

            self.smooth_wx = int(0.35 * target_x + 0.65 * self.smooth_wx)
            self.smooth_wy = int(0.35 * target_y + 0.65 * self.smooth_wy)

            try:
                win32gui.MoveWindow(
                    self.target_hwnd,
                    self.smooth_wx,
                    self.smooth_wy,
                    win_w,
                    win_h,
                    True,
                )
            except Exception:
                self.reset()
                return

            # Draw holographic anchor around grabbed window & fist
            cv2.rectangle(
                frame,
                (self.smooth_wx, self.smooth_wy),
                (self.smooth_wx + win_w, self.smooth_wy + win_h),
                primary,
                2,
            )
            cv2.circle(frame, (palm_x, palm_y), 20, accent, 3)
            cv2.putText(
                frame,
                "WINDOW LOCKED // MOVE FIST TO DRAG",
                (self.smooth_wx + 12, max(28, self.smooth_wy - 10)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                accent,
                2,
            )


def draw_arc_reactor(frame, center, t, voice_status, theme):
    cx, cy = center
    primary = theme["primary"]
    secondary = theme["secondary"]
    accent = theme["accent"]

    if voice_status == "SPEAKING":
        pulse = int(6 * math.sin(t * 14.0))
        core_color = accent
    elif voice_status == "LISTENING":
        pulse = int(3 * math.sin(t * 5.0))
        core_color = primary
    elif voice_status == "MIC_ERR":
        pulse = 0
        core_color = (60, 60, 255)
    else:
        pulse = 0
        core_color = secondary

    angle1 = int((t * 65) % 360)
    angle2 = int((-t * 95) % 360)
    cv2.ellipse(frame, (cx, cy), (44, 44), angle1, 0, 110, primary, 2)
    cv2.ellipse(frame, (cx, cy), (44, 44), angle1, 180, 290, primary, 2)
    cv2.ellipse(frame, (cx, cy), (33, 33), angle2, 30, 150, secondary, 2)
    cv2.ellipse(frame, (cx, cy), (33, 33), angle2, 210, 330, secondary, 2)

    cv2.circle(frame, (cx, cy), max(10, 16 + pulse), core_color, 2)
    cv2.circle(frame, (cx, cy), max(5, 8 + pulse // 2), accent, -1)

    cv2.putText(
        frame,
        f"J.A.R.V.I.S // {voice_status}",
        (cx + 56, cy - 4),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        primary,
        2,
    )
    cv2.putText(
        frame,
        "CTRL+Q OR ESC TO EXIT",
        (cx + 56, cy + 18),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.42,
        secondary,
        1,
    )


def draw_hud_brackets(frame, w, h, theme):
    c = theme["primary"]
    m = 18
    ln = 45
    corners = [
        ((m, m), (m + ln, m), (m, m + ln)),
        ((w - m, m), (w - m - ln, m), (w - m, m + ln)),
        ((m, h - m), (m + ln, h - m), (m, h - m - ln)),
        ((w - m, h - m), (w - m - ln, h - m), (w - m, h - m - ln)),
    ]
    for p0, p1, p2 in corners:
        cv2.line(frame, p0, p1, c, 2)
        cv2.line(frame, p0, p2, c, 2)


def main():
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(
            f"Missing {MODEL_PATH}. Download hand_landmarker.task into your AI folder first."
        )

    screen_w, screen_h = pyautogui.size()

    base_options = python.BaseOptions(model_asset_path=MODEL_PATH)
    options = vision.HandLandmarkerOptions(
        base_options=base_options,
        running_mode=vision.RunningMode.VIDEO,
        num_hands=2,
        min_hand_detection_confidence=0.65,
        min_hand_presence_confidence=0.65,
        min_tracking_confidence=0.65,
    )
    landmarker = vision.HandLandmarker.create_from_options(options)

    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    cv2.namedWindow(WINDOW_NAME, cv2.WINDOW_NORMAL)
    cv2.imshow(WINDOW_NAME, np.zeros((screen_h, screen_w, 3), dtype=np.uint8))
    cv2.waitKey(1)
    make_window_clickthrough(WINDOW_NAME, screen_w, screen_h)

    smooth_x, smooth_y = screen_w // 2, screen_h // 2
    alpha = 0.28
    last_click_time = 0.0
    horns_origin = None
    last_horns_action = 0.0

    laser_strokes = []
    current_stroke = deque(maxlen=120)
    frame_capture = TwoHandFrameCapture()
    pinch_zoom = TwoHandPinchZoom()
    fist_grabber = FistWindowGrabber()

    last_state_poll = 0.0
    hud_state = read_hud_state()
    start_time = time.time()
    frame_count = 0

    try:
        while cap.isOpened():
            if is_quit_pressed():
                break

            ret, cam_frame = cap.read()
            if not ret:
                time.sleep(0.01)
                continue

            frame_count += 1
            if frame_count == 2:
                make_window_clickthrough(WINDOW_NAME, screen_w, screen_h)

            now = time.time()
            if now - last_state_poll > 0.15:
                hud_state = read_hud_state()
                last_state_poll = now

            theme_name = hud_state.get("theme", "cyan").lower()
            theme = THEMES.get(theme_name, THEMES["cyan"])
            voice_status = hud_state.get("voice_status", "IDLE")

            hud = np.zeros((screen_h, screen_w, 3), dtype=np.uint8)
            draw_hud_brackets(hud, screen_w, screen_h, theme)
            draw_arc_reactor(hud, (72, 72), now, voice_status, theme)

            rgb = cv2.cvtColor(cam_frame, cv2.COLOR_BGR2RGB)
            mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
            timestamp_ms = int((now - start_time) * 1000)
            result = landmarker.detect_for_video(mp_image, timestamp_ms)
            detected_hands = result.hand_landmarks

            two_hand_active = False
            if detected_hands:
                two_hand_active = frame_capture.update(
                    detected_hands, screen_w, screen_h, hud, theme
                )
                if not two_hand_active:
                    two_hand_active = pinch_zoom.update(
                        detected_hands, screen_w, screen_h, hud, theme
                    )

            if two_hand_active:
                fist_grabber.reset()

            if detected_hands and not two_hand_active:
                lm = detected_hands[0]
                index_up, middle_up, ring_up, pinky_up = get_finger_states(lm)

                ix = int((1.0 - lm[8].x) * screen_w)
                iy = int(lm[8].y * screen_h)
                tx = int((1.0 - lm[4].x) * screen_w)
                ty = int(lm[4].y * screen_h)
                palm_x = int((1.0 - lm[9].x) * screen_w)
                palm_y = int(lm[9].y * screen_h)

                pts = [
                    (int((1.0 - p.x) * screen_w), int(p.y * screen_h))
                    for p in lm
                ]
                for a, b in HAND_CONNECTIONS:
                    cv2.line(hud, pts[a], pts[b], theme["secondary"], 1)
                for p in pts:
                    cv2.circle(hud, p, 3, theme["primary"], -1)

                # 1. Closed Fist: Quick tap clears laser; Hold >= 0.35s drags active window
                if not any([index_up, middle_up, ring_up, pinky_up]):
                    horns_origin = None
                    if current_stroke:
                        laser_strokes.append(list(current_stroke))
                        current_stroke.clear()
                    fist_grabber.update(palm_x, palm_y, screen_w, screen_h, hud, theme)

                else:
                    if fist_grabber.reset():
                        laser_strokes.clear()
                        current_stroke.clear()

                    # 2. 4-Way Horns Pose (Index + Pinky up, Middle + Ring curled)
                    if index_up and pinky_up and not middle_up and not ring_up:
                        if horns_origin is None:
                            horns_origin = (ix, iy)
                        dx = ix - horns_origin[0]
                        dy = iy - horns_origin[1]

                        cv2.circle(hud, horns_origin, 22, theme["accent"], 2)
                        cv2.line(hud, horns_origin, (ix, iy), theme["primary"], 2)

                        if now - last_horns_action > 0.75:
                            if abs(dx) > 110 and abs(dx) > abs(dy):
                                if dx > 0:
                                    pyautogui.hotkey("ctrl", "tab")
                                else:
                                    pyautogui.hotkey("ctrl", "shift", "tab")
                                last_horns_action = now
                                horns_origin = (ix, iy)
                            elif abs(dy) > 110 and abs(dy) > abs(dx):
                                if dy < 0:
                                    pyautogui.hotkey("win", "up")
                                else:
                                    pyautogui.hotkey("win", "down")
                                last_horns_action = now
                                horns_origin = (ix, iy)

                    # 3. 3-Finger Laser Drawing (Index + Middle + Ring up, Pinky curled)
                    elif index_up and middle_up and ring_up and not pinky_up:
                        horns_origin = None
                        current_stroke.append((ix, iy))
                        cv2.circle(hud, (ix, iy), 10, theme["accent"], -1)

                    # 4. Air Cursor & Pinch Click (Index up)
                    elif index_up:
                        horns_origin = None
                        if current_stroke:
                            laser_strokes.append(list(current_stroke))
                            current_stroke.clear()

                        smooth_x = int(alpha * ix + (1 - alpha) * smooth_x)
                        smooth_y = int(alpha * iy + (1 - alpha) * smooth_y)
                        pyautogui.moveTo(smooth_x, smooth_y)

                        cv2.circle(hud, (smooth_x, smooth_y), 14, theme["primary"], 2)
                        cv2.circle(hud, (smooth_x, smooth_y), 3, theme["accent"], -1)

                        pinch_dist = math.hypot(ix - tx, iy - ty)
                        if pinch_dist < 42 and (now - last_click_time) > 0.45:
                            pyautogui.click()
                            last_click_time = now
                            cv2.circle(hud, (smooth_x, smooth_y), 26, (255, 255, 255), 3)
                    else:
                        horns_origin = None
                        if current_stroke:
                            laser_strokes.append(list(current_stroke))
                            current_stroke.clear()
            else:
                fist_grabber.reset()
                horns_origin = None
                if current_stroke:
                    laser_strokes.append(list(current_stroke))
                    current_stroke.clear()

            for stroke in laser_strokes:
                if len(stroke) > 1:
                    cv2.polylines(
                        hud, [np.array(stroke, dtype=np.int32)], False, theme["primary"], 3
                    )
            if len(current_stroke) > 1:
                cv2.polylines(
                    hud,
                    [np.array(list(current_stroke), dtype=np.int32)],
                    False,
                    theme["accent"],
                    3,
                )

            cv2.imshow(WINDOW_NAME, hud)
            if (cv2.waitKey(1) & 0xFF) == ord("q"):
                break

    finally:
        cap.release()
        landmarker.close()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()