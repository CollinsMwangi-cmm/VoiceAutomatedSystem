import requests
from dotenv import load_dotenv
import os
import base64
import json
import spotipy
from spotipy.oauth2 import SpotifyOAuth

load_dotenv()
scope = "user-modify-playback-state user-read-playback-state user-library-read"
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    scope=scope,
))

def liked_playlist():
    try:
        results = sp.current_user_saved_tracks(limit=3)
        if not results:
            return "you do not have any liked songs in your library"
        speech = "your most recent songs are: "


        for item in results(['items']):
            track = item['track']
            artist = track['artists'][0]['name']
            song = track['name']

            speech += f"{song} by {artist}"

        return speech
    except Exception as e:
        return "I had trouble accessing your liked songs"



