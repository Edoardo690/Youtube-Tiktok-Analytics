from auth import rinnova_token_youtube
import requests
import sys
import datetime
import sqlite3
def chiedi_a_analytics(video, data_rilevazione):
    try:
        r = requests.get(
            "https://youtubeanalytics.googleapis.com/v2/reports",
            params={"ids": "channel==MINE", "startDate": "2026-12-01", "endDate": data_rilevazione, "dimensions": "elapsedVideoTimeRatio", "metrics": "audienceWatchRatio", "filters": f"video=={video}"},
            headers={"Authorization": f"Bearer {token_youtube['access_token']}"},
            timeout=30
        )
        dati = r.json()
    except requests.exceptions.RequestException:
        print("Errore: YouTube non raggiungibile o risposta non valida")
        sys.exit(1)
    if r.status_code != 200:
        print("Errore", r.status_code, dati["error"]["message"])
        sys.exit(1)

    return dati

conn = sqlite3.connect("statistiche.db")
lista_id = conn.execute("SELECT id FROM video WHERE piattaforma = 'YouTube'").fetchall()
data_rilevazione = datetime.datetime.now()
data_rilevazione = data_rilevazione.strftime("%Y-%m-%d")
token_youtube = rinnova_token_youtube()
for video in lista_id:
    curva = chiedi_a_analytics(video[0], data_rilevazione)
    for punto, percentuale in curva.get("rows", []):
        conn.execute("""INSERT INTO curva (id_video, punto, quota_che_guarda) VALUES (?, ?, ?)
        ON CONFLICT (id_video, punto) DO UPDATE SET quota_che_guarda = excluded.quota_che_guarda""",
        (video[0], punto, percentuale))
    conn.commit()
print(conn.execute("SELECT COUNT(*) FROM curva").fetchone()[0])
conn.close()

