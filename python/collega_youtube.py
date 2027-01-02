import hashlib
import os
from dotenv import load_dotenv
import secrets
import sys
import base64
import webbrowser
import requests
import json
from urllib.parse import urlencode, urlparse, parse_qs
load_dotenv()
GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET")
segreto = secrets.token_urlsafe(48)
impronta = hashlib.sha256(segreto.encode()).digest()
impronta = base64.urlsafe_b64encode(impronta).rstrip(b"=").decode()
state_inviato = secrets.token_urlsafe(16)
indirizzo_ritorno = "http://127.0.0.1:3456"
parametri = {"client_id": GOOGLE_CLIENT_ID, "response_type": "code", "scope": "https://www.googleapis.com/auth/yt-analytics.readonly https://www.googleapis.com/auth/youtube.readonly", "redirect_uri":indirizzo_ritorno,
             "state":state_inviato, "code_challenge":impronta, "code_challenge_method":"S256", "access_type": "offline", "prompt": "consent"}
webbrowser.open("https://accounts.google.com/o/oauth2/v2/auth?" + urlencode(parametri))

indirizzo = input("Incolla qui l'indirizzo: ")
valori = parse_qs(urlparse(indirizzo).query)
if "error" in valori:
    print("Errore: accesso a Youtube rifiutato o non riuscito")
    sys.exit(1)

if "state" not in valori or valori["state"][0] != state_inviato:
    print("Errore: lo state non corrisponde, riprova da capo")
    sys.exit(1)

if "code" not in valori:
    print("Errore: nell'indirizzo manca il codice")
    sys.exit(1)

codice = valori["code"][0]
print("Codice ricevuto")
try:
    r = requests.post("https://oauth2.googleapis.com/token", data={"client_id": GOOGLE_CLIENT_ID, "client_secret": GOOGLE_CLIENT_SECRET, "code": codice,
                    "grant_type": "authorization_code", "redirect_uri": indirizzo_ritorno, "code_verifier": segreto}, timeout=30)
    token_youtube = r.json()
    if ("error" in token_youtube):
        print(token_youtube['error_description'])
        sys.exit(1)
except requests.exceptions.RequestException:
    print("Errore: YouTube non raggiungibile o risposta non valida")
    sys.exit(1)

with open("token_youtube.json", "w", encoding="utf-8") as file:
    json.dump(token_youtube, file)
print("token salvato")


