import os
import requests
from dotenv import load_dotenv

load_dotenv()

CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID")
CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET")

def obtener_token():
    url = "https://accounts.spotify.com/api/token"
    datos = {
        "grant_type": "client_credentials"
    }
    response = requests.post(
        url,
        data=datos,
        auth=(CLIENT_ID, CLIENT_SECRET),
        timeout=10
    )
    response.raise_for_status()

    return response.json()["access_token"]

def obtener_cancion(id_cancion):
    token = obtener_token()

    url = f"https://api.spotify.com/v1/tracks/{id_cancion}"

    headers = {
        "Authorization": f"Bearer {token}"
    }
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()

    return response.json()

def obtener_artista(id_artista):
    token = obtener_token()
    url = f"https://api.spotify.com/v1/artists/{id_artista}"

    headers = {
        "Authorization": f"Bearer {token}"
    }
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()

    return response.json()