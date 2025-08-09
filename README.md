# Hand Gesture Control for Spotify

This project allows you to control Spotify using hand gestures via your webcam. It uses OpenCV for video capture and MediaPipe for hand tracking and gesture recognition.

## Features

- **Open Spotify**: Hold up two fingers.
- **Next Song**: Swipe your hand to the right.
- **Previous Song**: Swipe your hand to the left.
- **Pause Playback**: Make a fist.

The application displays a live feed from your webcam with hand landmarks overlaid, and it will print the detected gesture and the action being taken to the console.

## Setup and Installation

### 1. Prerequisites

- Python 3.6+
- A webcam

### 2. Install Dependencies

Clone the repository and install the required Python packages using pip:

```bash
git clone <repository-url>
cd hand-gesture-control
pip install -r requirements.txt
```

### 3. Configure Spotify API Credentials

To allow this application to control your Spotify account, you need to register it on the Spotify Developer Dashboard.

1.  **Go to the [Spotify Developer Dashboard](https://developer.spotify.com/dashboard/)** and log in with your Spotify account.

2.  **Create a new App.** You can name it whatever you like (e.g., "Hand Gesture Control"). Provide a short description.

3.  **Find your credentials.** Once the app is created, you will see your **Client ID** and **Client Secret**. You will need these in the next step.

4.  **Set the Redirect URI.** Go to your app's settings and add a **Redirect URI**. For this project, set it to:
    `http://localhost:8888/callback`

5.  **Set Environment Variables.** You need to make your Client ID and Secret available to the application as environment variables.

    -   **On macOS/Linux:**
        ```bash
        export SPOTIPY_CLIENT_ID='Your_Client_ID'
        export SPOTIPY_CLIENT_SECRET='Your_Client_Secret'
        ```

    -   **On Windows:**
        ```powershell
        $env:SPOTIPY_CLIENT_ID = 'Your_Client_ID'
        $env:SPOTIPY_CLIENT_SECRET = 'Your_Client_Secret'
        ```
    *Note: You need to set these variables every time you open a new terminal, or you can add them to your shell's profile file (e.g., `.bashrc`, `.zshrc`) for persistence.*

## How to Run

1.  **First-time Authentication:** The first time you run the application, Spotipy will open a browser window asking you to authorize the application to access your Spotify account. After you approve, you will be redirected to the localhost address you configured. You can then close the browser tab.

2.  **Run the application:**
    ```bash
    python main.py
    ```

3.  A window will appear showing your webcam feed. Perform the gestures in front of the camera to control Spotify.

4.  To quit the application, press the `ESC` key.
