import cv2
import mediapipe as mp
import time

def detect_gesture(hand_landmarks, handedness):
    """
    Detects a gesture from a list of hand landmarks.
    Recognizes: "Fist", "Open Hand", "Two Fingers Up", "Three Fingers Up".
    """
    landmarks = hand_landmarks.landmark

    # Get the state of the four fingers (index, middle, ring, pinky)
    finger_indices = [(8, 6), (12, 10), (16, 14), (20, 18)]
    fingers_up = [landmarks[tip].y < landmarks[pip].y for tip, pip in finger_indices]

    # Thumb detection (is it extended outwards?)
    is_thumb_up = False
    if handedness == 'Right':
        if landmarks[4].x < landmarks[3].x:
            is_thumb_up = True
    else: # Left Hand
        if landmarks[4].x > landmarks[3].x:
            is_thumb_up = True

    # Gesture mapping based on finger states
    if all(fingers_up) and is_thumb_up:
        return "Open Hand"
    elif sum(fingers_up) == 0 and not is_thumb_up:
        return "Fist"
    elif fingers_up[0] and fingers_up[1] and not fingers_up[2] and not fingers_up[3]:
        return "Two Fingers Up"
    elif fingers_up[0] and fingers_up[1] and fingers_up[2] and not fingers_up[3]:
        return "Three Fingers Up"

    return None

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
mp_draw = mp.solutions.drawing_utils

import local_control as lc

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
# (No initialization needed for local control)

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

            # Swipe detection (only if no static gesture is detected)
            if not gesture and len(hand_position_history) == SWIPE_FRAME_WINDOW:
                # Check if hand is open enough for a swipe
                finger_indices = [(8, 6), (12, 10), (16, 14), (20, 18)]
                fingers_up = [landmarks[tip].y < landmarks[pip].y for tip, pip in finger_indices]

                if sum(fingers_up) >= 3: # Must have at least 3 fingers up to swipe
                    start_x = hand_position_history[0]
                    end_x = hand_position_history[-1]
                    delta_x = end_x - start_x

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
                    print(f"Detected '{gesture}', performing action...")

                    if gesture == "Two Fingers Up":
                        lc.open_spotify()
                    elif gesture == "Three Fingers Up":
                        lc.open_youtube_in_firefox()
                    elif gesture == "Fist":
                        lc.toggle_play_pause()
                    elif gesture == "Open Hand":
                        lc.toggle_play_pause()
                    elif gesture == "Swipe Right":
                        lc.next_track()
                    elif gesture == "Swipe Left":
                        lc.previous_track()

                cv2.putText(image, gesture, (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2, cv2.LINE_AA)


    # Display the resulting frame
    cv2.imshow('Hand Tracking', image)

    if cv2.waitKey(5) & 0xFF == 27: # Press 'ESC' to exit
        break

cap.release()
cv2.destroyAllWindows()
