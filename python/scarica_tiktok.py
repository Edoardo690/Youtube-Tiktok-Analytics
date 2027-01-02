import json
import requests
import sys
import os
from dotenv import load_dotenv
import sqlite3
import datetime
load_dotenv()
TIKTOK_CLIENT_KEY = os.getenv("TIKTOK_CLIENT_KEY")
TIKTOK_CLIENT_SECRET = os.getenv("TIKTOK_CLIENT_SECRET")

def rinnova_token():
    with open("token_tiktok.json", encoding="utf-8") as file:
        token_salvato = json.load(file)
    try:
        r = requests.post(
            "https://open.tiktokapis.com/v2/oauth/token/",
            data={"client_key": TIKTOK_CLIENT_KEY, "client_secret": TIKTOK_CLIENT_SECRET,
                  "grant_type": "refresh_token", "refresh_token": token_salvato['refresh_token']},
            timeout=30
        )
        token_nuovo = r.json()
    except requests.exceptions.RequestException:
        print("Errore: TikTok non raggiungibile o risposta non valida")
        sys.exit(1)

    if "error" in token_nuovo:
        print("Errore nel rinnovo del token:", token_nuovo['error_description'])
        sys.exit(1)

    with open("token_tiktok.json.tmp", "w", encoding="utf-8") as file:
        json.dump(token_nuovo, file)
    os.replace("token_tiktok.json.tmp", "token_tiktok.json")
    return token_nuovo

def chiedi_a_tiktok(cursor = None):
    corpo = {"max_count": 20}
    if cursor is not None:
        corpo["cursor"] = cursor 
    try:
        r = requests.post(
            "https://open.tiktokapis.com/v2/video/list/",
            params={"fields": "id,title,create_time,duration,view_count,like_count,comment_count,share_count"},
            headers={"Authorization": f"Bearer {token_tiktok['access_token']}"},
            json=corpo,
            timeout=30
        )
        dati = r.json()
        if ("ok" != dati['error']['code']):
            print(dati['error']['code'], dati['error']['message'])
            sys.exit(1)
    except requests.exceptions.RequestException:
        print("Errore: Tiktok non raggiungibile o risposta non valida")
        sys.exit(1)


    return dati



token_tiktok = rinnova_token()
video_tiktok = []
has_more = True
cursor = None
while has_more:
    risposta_tiktok = chiedi_a_tiktok(cursor)
    for video in risposta_tiktok['data']['videos']:
        momento = datetime.datetime.fromtimestamp(video['create_time'], tz=datetime.timezone.utc)
        uscita = momento.strftime("%Y-%m-%dT%H:%M:%SZ")
        durata = f"PT{video['duration']}S"
        dizionario_video = {"id": video['id'], "titolo": video['title'], "uscita": uscita, "durata": durata,
                           "views": int(video['view_count']), "like": int(video['like_count']), "commenti": int(video['comment_count']), "condivisioni": int(video['share_count'])}
        video_tiktok.append(dizionario_video)
    has_more = risposta_tiktok['data']['has_more']
    cursor = risposta_tiktok['data']['cursor']

data_rilevazione = datetime.datetime.now()
data_rilevazione = data_rilevazione.strftime("%Y-%m-%d %H:00")
conn = sqlite3.connect("statistiche.db")

for video in video_tiktok:
    conn.execute("""INSERT INTO video (id, piattaforma, titolo, pubblicato_il, durata) VALUES (?, ?, ?, ?, ?)
                ON CONFLICT (id, piattaforma) DO UPDATE SET titolo = excluded.titolo, durata = excluded.durata, pubblicato_il = excluded.pubblicato_il """,
                 (video['id'], 'TikTok', video['titolo'], video['uscita'], video['durata']))
    conn.execute("""INSERT INTO storico (id_video, piattaforma, views, likes, commenti, data) VALUES (?, ?, ?, ?, ?, ?)
                ON CONFLICT (id_video, piattaforma, data) DO UPDATE SET views = excluded.views, likes = excluded.likes, commenti = excluded.commenti""",
                 (video['id'], 'TikTok', video['views'], video['like'], video['commenti'], data_rilevazione))
conn.commit()
print(conn.execute("SELECT COUNT(*) FROM video WHERE piattaforma = 'TikTok' ").fetchone()[0])
print(conn.execute("SELECT COUNT(*) FROM storico WHERE piattaforma = 'TikTok' ").fetchone()[0])
print(f"totale video = {len(video_tiktok)}")
conn.close()