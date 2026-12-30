import time
import os
import spotipy
from dotenv import load_dotenv
from spotipy.oauth2 import SpotifyOAuth
from datetime import datetime
load_dotenv()

client_id = os.getenv("SPOTIPY_CLIENT_ID")
client_secret = os.getenv("SPOTIPY_CLIENT_SECRET")
redirect_uri = os.getenv("SPOTIPY_REDIRECT_URI")

scope = "user-read-currently-playing"

auth_manager = SpotifyOAuth(
    client_id = client_id,
    client_secret = client_secret,
    redirect_uri = redirect_uri,
    scope = scope
)
sp = spotipy.Spotify(auth_manager=auth_manager)
while True:
    current_track = sp.current_user_playing_track()
    if current_track is not None and current_track["item"] is not None and current_track["is_playing"] is True:
        song_name = current_track["item"]["name"]
        artists = current_track["item"]["artists"]
        album_name = current_track["item"]["album"]["name"]
        progress_ms = current_track["progress_ms"]
        duration_ms = current_track["item"]["duration_ms"]
        progress_seconds = progress_ms // 1000
        progress_minutes = progress_seconds // 60
        progress_leftover_seconds = progress_seconds % 60
        duration_seconds = duration_ms // 1000
        duration_minutes = duration_seconds // 60
        duration_leftover_seconds = duration_seconds % 60
        artist_name = []
        for artist in artists:
            artist_name.append(artist["name"])
        artist_text = ", ".join(artist_name)
        print("Song:", song_name)
        print("Artists:", artist_text)
        print("Album:", album_name)
        print(f"Progress: {progress_minutes}:{progress_leftover_seconds:02d} / {duration_minutes}:{duration_leftover_seconds:02d}")
    else:
        print("No banger is currently playing :(")
        now = datetime.now()
        print(now.strftime("%I:%M:%S %p"))
    time.sleep(5)


