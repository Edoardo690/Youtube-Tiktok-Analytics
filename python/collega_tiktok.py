import hashlib
import os
from dotenv import load_dotenv
import secrets
import sys
import webbrowser
import requests
import json
from urllib.parse import urlencode, urlparse, parse_qs
load_dotenv()
TIKTOK_CLIENT_KEY = os.getenv("TIKTOK_CLIENT_KEY")
TIKTOK_CLIENT_SECRET = os.getenv("TIKTOK_CLIENT_SECRET")
segreto = secrets.token_urlsafe(48)
impronta = hashlib.sha256(segreto.encode()).hexdigest()
state_inviato = secrets.token_urlsafe(16)
indirizzo_ritorno = "http://localhost:3455/callback/"
parametri = {"client_key": TIKTOK_CLIENT_KEY, "response_type": "code", "scope": "user.info.basic,video.list", "redirect_uri":indirizzo_ritorno,
             "state":state_inviato, "code_challenge":impronta, "code_challenge_method":"S256"}
webbrowser.open("https://www.tiktok.com/v2/auth/authorize/?" + urlencode(parametri))

indirizzo = input("Incolla qui l'indirizzo: ")
valori = parse_qs(urlparse(indirizzo).query)
if "error" in valori:
    print("Errore: accesso a TikTok rifiutato o non riuscito")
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
    r = requests.post("https://open.tiktokapis.com/v2/oauth/token/", data={"client_key": TIKTOK_CLIENT_KEY, "client_secret": TIKTOK_CLIENT_SECRET, "code": codice,
                    "grant_type": "authorization_code", "redirect_uri": indirizzo_ritorno, "code_verifier": segreto}, timeout=30)
    tokenTiktok = r.json()
    if ("error" in tokenTiktok):
        print(tokenTiktok['error_description'])
        sys.exit(1)
except requests.exceptions.RequestException:
    print("Errore: TikTok non raggiungibile o risposta non valida")
    sys.exit(1)

with open("token_tiktok.json", "w", encoding="utf-8") as file:
    json.dump(tokenTiktok, file)
print("token salvato")


