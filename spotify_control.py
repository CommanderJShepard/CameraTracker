import spotipy
from spotipy.oauth2 import SpotifyOAuth
import os
import subprocess

# Set up your Spotify API credentials
# Make sure to set these environment variables in your system
SPOTIPY_CLIENT_ID = os.environ.get('SPOTIPY_CLIENT_ID')
SPOTIPY_CLIENT_SECRET = os.environ.get('SPOTIPY_CLIENT_SECRET')
SPOTIPY_REDIRECT_URI = os.environ.get('SPOTIPY_REDIRECT_URI', 'http://localhost:8888/callback')

# Scope for the permissions we need
SCOPE = "user-modify-playback-state user-read-playback-state"

sp = None

def initialize_spotify():
    """Initializes the Spotipy client. User will be prompted to authenticate if necessary."""
    global sp
    if not SPOTIPY_CLIENT_ID or not SPOTIPY_CLIENT_SECRET:
        print("Error: Spotify client ID and secret not found in environment variables.")
        print("Please set SPOTIPY_CLIENT_ID and SPOTIPY_CLIENT_SECRET.")
        return

    auth_manager = SpotifyOAuth(scope=SCOPE,
                                client_id=SPOTIPY_CLIENT_ID,
                                client_secret=SPOTIPY_CLIENT_SECRET,
                                redirect_uri=SPOTIPY_REDIRECT_URI,
                                open_browser=True) # Will open browser for first-time auth
    sp = spotipy.Spotify(auth_manager=auth_manager)
    try:
        # Make a test call to check if we are authenticated
        sp.current_user()
        print("Spotify authenticated successfully.")
    except Exception as e:
        print(f"Could not authenticate with Spotify. Please check your credentials. Error: {e}")
        sp = None

def open_spotify():
    """Opens the Spotify application. This is OS-dependent."""
    print("Attempting to open Spotify...")
    try:
        if os.name == 'nt': # Windows
            os.system("start spotify")
        elif os.name == 'darwin': # macOS
            subprocess.run(["open", "-a", "Spotify"], check=True)
        else: # Linux
            os.system("spotify &")
    except Exception as e:
        print(f"Failed to open Spotify: {e}")

def next_track():
    """Skips to the next track."""
    if sp:
        try:
            sp.next_track()
            print("Action: Next Track")
        except spotipy.exceptions.SpotifyException as e:
            print(f"Error: Could not skip to next track. Is a device active? Details: {e}")

def previous_track():
    """Skips to the previous track."""
    if sp:
        try:
            sp.previous_track()
            print("Action: Previous Track")
        except spotipy.exceptions.SpotifyException as e:
            print(f"Error: Could not skip to previous track. Is a device active? Details: {e}")

def pause_playback():
    """Pauses the current playback."""
    if sp:
        try:
            sp.pause_playback()
            print("Action: Pause Playback")
        except spotipy.exceptions.SpotifyException as e:
            print(f"Error: Could not pause playback. Is a device active? Details: {e}")

def close_spotify():
    """Closes the Spotify application. This is OS-dependent."""
    print("Attempting to close Spotify...")
    try:
        if os.name == 'nt': # Windows
            os.system("taskkill /f /im spotify.exe")
        elif os.name == 'darwin': # macOS
            os.system("osascript -e 'quit app \"Spotify\"'")
        else: # Linux
            # pkill is more robust for finding the process
            os.system("pkill -f spotify")
        print("Spotify closed.")
    except Exception as e:
        print(f"Failed to close Spotify: {e}")
