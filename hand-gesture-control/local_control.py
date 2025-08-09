import subprocess
import webbrowser
import platform

# Try to import pyautogui, but handle the case where it fails in a headless environment
try:
    import pyautogui
except (ImportError, KeyError):
    print("Warning: PyAutoGUI could not be imported. Media key controls will be disabled.")
    print("This is expected if you are running in an environment without a GUI.")
    pyautogui = None

def open_spotify():
    """Opens the Spotify application based on the operating system."""
    print("Attempting to open Spotify...")
    try:
        if platform.system() == "Darwin":  # macOS
            subprocess.run(["open", "-a", "Spotify"], check=True)
        elif platform.system() == "Windows":
            # 'start' command is used to open applications
            subprocess.run(["start", "spotify"], shell=True, check=True)
        else:  # Linux
            # Assumes 'spotify' is in the system's PATH
            subprocess.run(["spotify"], check=True)
        print("Successfully opened Spotify.")
    except (FileNotFoundError, subprocess.CalledProcessError) as e:
        print(f"Error: Could not open Spotify. Make sure it is installed and accessible from your system's PATH. Details: {e}")

def open_youtube_in_firefox():
    """Opens YouTube in the Firefox browser, with a fallback to the default browser."""
    print("Attempting to open YouTube in Firefox...")
    try:
        # Get the controller for Firefox
        browser = webbrowser.get('firefox')
        browser.open("https://www.youtube.com")
        print("Successfully opened YouTube in Firefox.")
    except webbrowser.Error:
        print("Warning: Could not find Firefox. Opening YouTube in your default browser instead.")
        webbrowser.open("https://www.youtube.com")

def next_track():
    """Presses the global 'next track' media key, if pyautogui is available."""
    if pyautogui:
        pyautogui.press('nexttrack')
        print("Action: Next Track")
    else:
        print("Skipping action: PyAutoGUI is not available in this environment.")

def previous_track():
    """Presses the global 'previous track' media key, if pyautogui is available."""
    if pyautogui:
        pyautogui.press('prevtrack')
        print("Action: Previous Track")
    else:
        print("Skipping action: PyAutoGUI is not available in this environment.")

def toggle_play_pause():
    """Presses the global 'play/pause' media key, if pyautogui is available."""
    if pyautogui:
        pyautogui.press('playpause')
        print("Action: Toggled Play/Pause")
    else:
        print("Skipping action: PyAutoGUI is not available in this environment.")
