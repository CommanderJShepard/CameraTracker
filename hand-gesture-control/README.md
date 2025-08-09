# Universal Hand Gesture Media Control

This project allows you to control media playback and launch applications on your computer using hand gestures from your webcam. It uses OpenCV for video capture and MediaPipe for robust hand tracking. All controls are local and do not require any API authentications.

## Features & Gestures

The application recognizes the following gestures to perform actions:

- **Two Fingers Up**: Opens the Spotify desktop application.
- **Three Fingers Up**: Opens YouTube in the Firefox browser.
- **Fist**: Toggles play/pause for any active media player (e.g., Spotify, VLC, YouTube).
- **Open Hand**: Toggles play/pause for any active media player.
- **Swipe Right**: Skips to the next track.
- **Swipe Left**: Skips to the previous track.

A UI window displays the live feed from your webcam with hand landmarks overlaid, and the console will show which gestures are detected.

## Setup and Installation

### 1. Prerequisites

- Python 3.6+
- A webcam
- Firefox browser (for the "Three Fingers Up" gesture)

### 2. Install Dependencies

Clone this repository and install the required Python packages:

```bash
git clone <repository-url>
cd hand-gesture-control
pip install -r requirements.txt
```

**Note for Linux users:** `pyautogui` may require additional system packages to be installed. You can install them using your package manager. For Debian/Ubuntu, the command is:
```bash
sudo apt-get install scrot python3-tk python3-dev
```

### 3. No API Setup Required!

This version of the project works entirely with local controls, so you do not need to register for any API keys.

## How to Run

1.  Make sure no other application is using your webcam.
2.  Run the application from the project's root directory:
    ```bash
    python main.py
    ```
3.  A window will appear showing your webcam feed. Perform the gestures in front of the camera to control your media.
4.  To quit the application, make sure the webcam window is active and press the `ESC` key.
