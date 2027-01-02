import sys
from dotenv import load_dotenv
import os
import json
import requests
def rinnova_token_youtube():
    load_dotenv()
    GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
    GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET")
    with open("token_youtube.json", encoding="utf-8") as file:
        token_salvato = json.load(file)
    try:
        r = requests.post(
            "https://oauth2.googleapis.com/token",
            data={"client_id": GOOGLE_CLIENT_ID, "client_secret": GOOGLE_CLIENT_SECRET,
                  "grant_type": "refresh_token", "refresh_token": token_salvato['refresh_token']},
            timeout=30
        )
        token_nuovo = r.json()
    except requests.exceptions.RequestException:
        print("Errore: Google non raggiungibile o risposta non valida")
        sys.exit(1)

    if "error" in token_nuovo:
        print("Errore nel rinnovo del token:", token_nuovo.get("error_description", token_nuovo["error"]))
        sys.exit(1)

    # Il token nuovo non si salva: Google di solito non rimanda il refresh_token
    return token_nuovo