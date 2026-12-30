import requests
import os
from dotenv import load_dotenv
import sqlite3
import datetime
load_dotenv()
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")
CHANNEL_ID = os.getenv("CHANNEL_ID")
conn = sqlite3.connect("statistiche.db")
r = requests.get("https://www.googleapis.com/youtube/v3/channels", params={"part":"contentDetails","id":CHANNEL_ID,"key":YOUTUBE_API_KEY})
print(r.status_code)
dati = r.json()
canale = dati['items'][0]
uploads = canale['contentDetails']['relatedPlaylists']['uploads']
print(uploads)
r = requests.get("https://www.googleapis.com/youtube/v3/playlistItems", params={"part":"contentDetails","playlistId":uploads,"maxResults":50,"key":YOUTUBE_API_KEY})
print(r.status_code)
video_lista_codice = []
dati = r.json()
for dato_video in dati['items']:
    video_lista_codice.append(dato_video['contentDetails']['videoId'])
print(f"{video_lista_codice}\nLunghezza = {len(video_lista_codice)}")
print(f"\n{dati.get('nextPageToken')}")
string_id_video = ",".join(video_lista_codice)
r = requests.get("https://www.googleapis.com/youtube/v3/videos", params={"part": "snippet,statistics,contentDetails", "id":string_id_video, "key":YOUTUBE_API_KEY})
print(r.status_code)
dati = r.json()
video_canale = []
for video in dati['items']:
    dizionario_video = {'id': video['id'], 'titolo':video['snippet']['title'], 'pubblicato_il':video['snippet']['publishedAt'],
                        'durata':video['contentDetails']['duration'], 'views':int(video['statistics']['viewCount']), 'like': int(video['statistics'].get("likeCount", 0)),
                        'commenti':int(video['statistics'].get("commentCount", 0))}
    video_canale.append(dizionario_video)
data_rilevazione = datetime.datetime.now()
data_rilevazione = data_rilevazione.strftime("%Y-%m-%d")
for video in video_canale:
    conn.execute("""INSERT INTO video (id, piattaforma, titolo, pubblicato_il, durata) VALUES (?, ?, ?, ?, ?)
                ON CONFLICT (id, piattaforma) DO UPDATE SET titolo = excluded.titolo, durata = excluded.durata """,
                 (video['id'], 'YouTube', video['titolo'], video['pubblicato_il'], video['durata']))
    conn.execute("""INSERT INTO storico (id_video, piattaforma, views, likes, commenti, data) VALUES (?, ?, ?, ?, ?, ?)
                ON CONFLICT (id_video, piattaforma, data) DO UPDATE SET views = excluded.views, likes = excluded.likes, commenti = excluded.commenti""",
                 (video['id'], 'YouTube', video['views'], video['like'], video['commenti'], data_rilevazione))
    print(video)
conn.commit()
print(conn.execute("SELECT COUNT(*) FROM video").fetchone()[0])
print(conn.execute("SELECT COUNT(*) FROM storico").fetchone()[0])
print(f"totale video = {len(video_canale)}")
conn.close()
