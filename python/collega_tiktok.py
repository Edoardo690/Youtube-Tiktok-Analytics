import hashlib
import os
from dotenv import load_dotenv
import secrets
import sys
import webbrowser
from urllib.parse import urlencode, urlparse, parse_qs
load_dotenv()
TIKTOK_CLIENT_KEY = os.getenv("TIKTOK_CLIENT_KEY")
TIKTOK_CLIENT_SECRET = os.getenv("TIKTOK_CLIENT_SECRET")
segreto = secrets.token_urlsafe(48)
impronta = hashlib.sha256(segreto.encode()).hexdigest()
state_inviato = secrets.token_urlsafe(16)

parametri = {"client_key": TIKTOK_CLIENT_KEY, "response_type": "code", "scope": "user.info.basic,video.list", "redirect_uri":"http://localhost:3455/callback/",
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
