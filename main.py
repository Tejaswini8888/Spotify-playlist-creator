import os
import requests
from bs4 import BeautifulSoup
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv

# -------------------------
# LOAD SECRET KEYS
# -------------------------
load_dotenv()  # loads data from .env file

CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID")
CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET")
REDIRECT_URI = os.getenv("SPOTIFY_REDIRECT_URI")

# -------------------------
# ASK USER FOR DATE
# -------------------------
date = input("Which year do you want to travel to? (YYYY-MM-DD): ")
year = date.split("-")[0]

billboard_url = f"https://www.billboard.com/charts/hot-100/{date}/"

# -------------------------
# SCRAPE BILLBOARD
# -------------------------
response = requests.get(billboard_url)
soup = BeautifulSoup(response.text, "html.parser")

song_tags = soup.select("li ul li h3")
songs = [s.getText().strip() for s in song_tags]

print(f"Found {len(songs)} songs from Billboard.")

# -------------------------
# SPOTIFY AUTHENTICATION
# -------------------------
sp = spotipy.Spotify(
    auth_manager=SpotifyOAuth(
        scope="playlist-modify-private",
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET,
        redirect_uri=REDIRECT_URI,
        cache_path="token.txt",
        show_dialog=True
    )
)

user_id = sp.current_user()["id"]
print("Logged in as:", user_id)

# -------------------------
# SEARCH SONGS ON SPOTIFY
# -------------------------
uris = []

for song in songs:
    result = sp.search(q=f"track:{song} year:{year}", type="track")
    try:
        uri = result["tracks"]["items"][0]["uri"]
        uris.append(uri)
    except IndexError:
        print(f"❌ Not found on Spotify: {song}")

print(f"Found {len(uris)} songs on Spotify.")

# -------------------------
# CREATE PLAYLIST
# -------------------------
playlist = sp.user_playlist_create(
    user=user_id,
    name=f"{date} Billboard 100",
    public=False
)

print("Playlist created:", playlist["id"])

# -------------------------
# ADD SONGS TO PLAYLIST
# -------------------------
sp.playlist_add_items(playlist_id=playlist["id"], items=uris)

print("🎉 Playlist completed! Check your Spotify.")


#http://127.0.0.1:8888/callback
