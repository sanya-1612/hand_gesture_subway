# 🖐️ Hand Gesture Subway Surfers

Control Subway Surfers (or any keyboard game) using **hand gestures** via webcam.

---

## 🚀 Features
- Real-time hand tracking
- Finger-based gestures (hand fixed, fingers move)
- Works with Poki / Emulator / PC games
- Smooth actions with idle state

---

## 🧰 Tech Stack
- Python 3.10
- OpenCV
- MediaPipe
- PyAutoGUI

---

## ✋ Gesture Controls

| Gesture | Action |
|------|------|
| ☝️ 1 finger | Left (<-) |
| ✌️ 2 fingers | Right (->) |
| 🤟 3 fingers (index+middle+sidering) | Relaxed |
| ✊ Closed hand | Duck (↓) |
| ✋ Relaxed hand or 4 fingures | jump (↑) |

> Thumb & pinky ignored

---

## ⚙️ Setup (Windows)

### 1️⃣ Python Install
Download Python **3.10.11**  
✔ Add Python to PATH

Check:
```bash
python --version
2️⃣ Clone Repo
git clone https://github.com/USERNAME/hand_gesture_subway.git
cd hand_gesture_subway
3️⃣ Virtual Environment
python -m venv subway_env
subway_env\Scripts\activate
4️⃣ Install Libraries
pip install opencv-python mediapipe pyautogui
▶️ Run
Open the game (keep it focused)

Run:

python gesture_subway.py
Use gestures in front of webcam

📝 Notes
Good lighting required

Use only one hand

Fingers move, hand stays steady

👤 Author
sanya-1612

