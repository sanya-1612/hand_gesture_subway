import cv2
import mediapipe as mp
import pyautogui
import time

# -------- SETTINGS --------
ACTION_DELAY = 0.2  # fast response
FONT = cv2.FONT_HERSHEY_SIMPLEX

# -------- MEDIAPIPE --------
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.6,
    min_tracking_confidence=0.6
)

# -------- CAMERA --------
cap = cv2.VideoCapture(0)

last_action = "IDLE"
last_time = time.time()

# -------- FINGER COUNT (thumb ignored) --------
def count_fingers(hand):
    tips = [8, 12, 16, 20]  # index → pinky
    count = 0
    for tip in tips:
        if hand.landmark[tip].y < hand.landmark[tip - 2].y:
            count += 1
    return count

# -------- MAIN LOOP --------
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        continue

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    action = "IDLE"

    if result.multi_hand_landmarks:
        hand = result.multi_hand_landmarks[0]
        mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

        finger_count = count_fingers(hand)

        if finger_count == 0:
            action = "DUCK"
        elif finger_count == 1:
            action = "LEFT"
        elif finger_count == 2:
            action = "RIGHT"
        elif finger_count == 4:
            action = "JUMP"
        else:
            action = "IDLE"

    # -------- KEY ACTION --------
    if action != last_action and time.time() - last_time > ACTION_DELAY:
        if action == "LEFT":
            pyautogui.press("left")
        elif action == "RIGHT":
            pyautogui.press("right")
        elif action == "JUMP":
            pyautogui.press("up")
        elif action == "DUCK":
            pyautogui.press("down")

        last_action = action
        last_time = time.time()

    # -------- UI TEXT (NO BLINK, NO BG) --------
    cv2.putText(
        frame,
        f"ACTION: {last_action}",
        (20, 40),
        FONT,
        1.2,
        (0, 255, 0),
        3
    )

    cv2.imshow("Subway Surfers Hand Control", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

#cd C:\Users\Dell\OneDrive\Desktop\hand_gesture_subway
#subway_env\Scripts\activate
#python gesture_subway.py
