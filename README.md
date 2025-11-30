# 🎧 Billboard Hot 100 → Spotify Playlist Creator

This project scrapes the **Billboard Hot 100** songs for any selected date and automatically creates a **private Spotify playlist** containing all found tracks.

Built using:
- Python
- BeautifulSoup (for web scraping)
- Spotipy (Spotify Web API)
- Requests

---

## 🚀 Features

- Scrapes Billboard Hot 100 from any date (YYYY-MM-DD)
- Authenticates using Spotify OAuth
- Searches all 100 songs on Spotify
- Creates a private playlist in your account
- Adds all available songs automatically
- Saves Spotify token locally for quicker logins

---

## 📦 Requirements

Install dependencies:

### bash
pip install requests beautifulsoup4 spotipy

## ▶️ How to Run
Go to the Spotify Developer Dashboard
https://developer.spotify.com/dashboard

Create an app

Add Redirect URI:


http://127.0.0.1:8888/callback (RECOMMENDED)

Copy Client ID and Client Secret

Add them in your main.py

Run the script:

### bash
python main.py

Enter any date like:
1999-12-25\
Playlist will appear in Spotify → Your Library → Playlists

## 📁 Project Structure

📦 spotify-playlist-creator\
 ┣ 📜 main.py\
 ┣ 📜 README.md\
 ┣ 📜 .gitignore\
 ┣ 📜 token.txt\
 ┗ 📁 venv/  (optional)

## 📌 Notes
Some songs may not be available on Spotify

Billingboard may change HTML structure; adjust selectors if needed

## 🔐 Environment Variables (IMPORTANT)

Create a `.env` file in the project root with:

SPOTIFY_CLIENT_ID=your_client_id
SPOTIFY_CLIENT_SECRET=your_client_secret
SPOTIFY_REDIRECT_URI=your_redirect_url


These values are required for Spotify OAuth.

⚠️ Never upload your `.env` file or `token.txt` to GitHub.

# 📝 Author
Tejaswini Madarapu\
[🔗 LinkedIn](https://www.linkedin.com/in/tejaswini-madarapu)\
[🐙 GitHub](https://github.com/tejaswini-madarapu)

