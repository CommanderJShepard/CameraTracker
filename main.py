import cv2
import mediapipe as mp
import time

def detect_gesture(hand_landmarks, handedness):
    landmarks = hand_landmarks.landmark

    # Helper to check if a finger is extended (tip is above pip)
    def is_finger_up(tip_index, pip_index):
        return landmarks[tip_index].y < landmarks[pip_index].y

    # Check for "Two Fingers Up"
    if (is_finger_up(8, 6) and is_finger_up(12, 10) and
            not is_finger_up(16, 14) and not is_finger_up(20, 18)):
        return "Two Fingers Up"

    # Check for "Fist"
    if (not is_finger_up(8, 6) and not is_finger_up(12, 10) and
            not is_finger_up(16, 14) and not is_finger_up(20, 18)):
        
        is_thumb_closed = False
        if handedness == 'Right':
            if landmarks[4].x < landmarks[5].x:
                 is_thumb_closed = True
        else: # Left Hand
            if landmarks[4].x > landmarks[5].x:
                 is_thumb_closed = True
        
        if is_thumb_closed:
             return "Fist"

    return None

def is_hand_open(hand_landmarks):
    landmarks = hand_landmarks.landmark
    def is_finger_up(tip_index, pip_index):
        return landmarks[tip_index].y < landmarks[pip_index].y

    return (is_finger_up(8, 6) and
            is_finger_up(12, 10) and
            is_finger_up(16, 14) and
            is_finger_up(20, 18))

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
mp_draw = mp.solutions.drawing_utils

import spotify_control as sp_control

# Initialize Webcam
cap = cv2.VideoCapture(0)

# --- Configuration ---
# Variables for swipe gesture detection
hand_position_history = []
SWIPE_THRESHOLD = 0.07  # Min horizontal distance change to trigger a swipe
SWIPE_FRAME_WINDOW = 10   # Number of frames to analyze for a swipe

# Variables for action cooldown
last_action_time = 0
ACTION_COOLDOWN = 2.0  # Seconds to wait between actions

# --- Initialization ---
# Initialize Spotify Control
sp_control.initialize_spotify()

while True:
    success, image = cap.read()
    if not success:
        print("Ignoring empty camera frame.")
        continue

    image = cv2.cvtColor(cv2.flip(image, 1), cv2.COLOR_BGR2RGB)
    results = hands.process(image)
    image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

    if results.multi_hand_landmarks:
        for i, hand_landmarks in enumerate(results.multi_hand_landmarks):
            mp_draw.draw_landmarks(image, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            
            handedness = results.multi_handedness[i].classification[0].label
            gesture = detect_gesture(hand_landmarks, handedness)

            # Swipe detection
            wrist_x = hand_landmarks.landmark[mp_hands.HandLandmark.WRIST].x
            hand_position_history.append(wrist_x)
            if len(hand_position_history) > SWIPE_FRAME_WINDOW:
                hand_position_history.pop(0)

            if not gesture and len(hand_position_history) == SWIPE_FRAME_WINDOW:
                start_x = hand_position_history[0]
                end_x = hand_position_history[-1]
                delta_x = end_x - start_x

                if is_hand_open(hand_landmarks):
                    if delta_x > SWIPE_THRESHOLD:
                        gesture = "Swipe Right"
                        hand_position_history.clear()
                    elif delta_x < -SWIPE_THRESHOLD:
                        gesture = "Swipe Left"
                        hand_position_history.clear()

            # Perform action based on gesture
            if gesture:
                current_time = time.time()
                if current_time - last_action_time > ACTION_COOLDOWN:
                    last_action_time = current_time
                    print(f"Detected {gesture}, performing action...")
                    if gesture == "Two Fingers Up":
                        sp_control.open_spotify()
                    elif gesture == "Fist":
                        sp_control.pause_playback()
                    elif gesture == "Swipe Right":
                        sp_control.next_track()
                    elif gesture == "Swipe Left":
                        sp_control.previous_track()
                
                cv2.putText(image, gesture, (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2, cv2.LINE_AA)


    # Display the resulting frame
    cv2.imshow('Hand Tracking', image)

    if cv2.waitKey(5) & 0xFF == 27: # Press 'ESC' to exit
        break

cap.release()
cv2.destroyAllWindows()
