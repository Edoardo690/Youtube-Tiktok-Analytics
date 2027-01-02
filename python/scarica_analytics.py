import requests
import sys
import sqlite3
import datetime
from auth import rinnova_token_youtube


def chiedi_a_analytics(data_rilevazione):
    try:
        r = requests.get(
            "https://youtubeanalytics.googleapis.com/v2/reports",
            params={"ids": "channel==MINE", "startDate": "2026-12-01", "endDate": data_rilevazione, "dimensions": "video", "metrics":"views,averageViewDuration,averageViewPercentage,subscribersGained,shares",
                    "sort": "-views", "maxResults": 200},
            headers={"Authorization": f"Bearer {token_youtube['access_token']}"},
            timeout=30
        )
        dati = r.json()
    except requests.exceptions.RequestException:
        print("Errore: Tiktok non raggiungibile o risposta non valida")
        sys.exit(1)
    if r.status_code != 200:
        print("Errore", r.status_code, dati["error"]["message"])
        sys.exit(1)

    return dati


data_rilevazione = datetime.datetime.now()
data_rilevazione = data_rilevazione.strftime("%Y-%m-%d")
token_youtube = rinnova_token_youtube()
video_analytics = []
risposta_analytics = chiedi_a_analytics(data_rilevazione)
for id_video, views, visualizzazione_media, percentuale_visua_media, iscritti_ottenuti, condivisioni in risposta_analytics["rows"]:
    dizionario_video = {"id": id_video, "visualizzazione_media": visualizzazione_media, "percentuale_visua_media": percentuale_visua_media, 
                        "iscritti_ottenuti": int(iscritti_ottenuti), "condivisioni": int(condivisioni), "views": views}
    video_analytics.append(dizionario_video)


conn = sqlite3.connect("statistiche.db")

for video in video_analytics:
    conn.execute("""INSERT INTO analytics (id_video, durata_visualizzazione_media, percentuale_visualizzazione_media, iscritti_ottenuti, condivisioni, data, views) VALUES (?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT (id_video, data) DO UPDATE SET durata_visualizzazione_media = excluded.durata_visualizzazione_media,
                condivisioni = excluded.condivisioni, iscritti_ottenuti = excluded.iscritti_ottenuti,
                percentuale_visualizzazione_media = excluded.percentuale_visualizzazione_media, views = excluded.views""",
                 (video['id'], video['visualizzazione_media'], video['percentuale_visua_media'], video['iscritti_ottenuti'], video['condivisioni'], data_rilevazione, video['views']))
conn.commit()
print(f"totale video = {len(video_analytics)}")
conn.close()