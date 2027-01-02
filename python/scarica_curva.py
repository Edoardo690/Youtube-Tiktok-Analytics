from auth import rinnova_token_youtube
import requests
import sys
import datetime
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
        print("Errore: Tiktok non raggiungibile o risposta non valida")
        sys.exit(1)
    if r.status_code != 200:
        print("Errore", r.status_code, dati["error"]["message"])
        sys.exit(1)

    return dati

data_rilevazione = datetime.datetime.now()
data_rilevazione = data_rilevazione.strftime("%Y-%m-%d")
token_youtube = rinnova_token_youtube()
curva = chiedi_a_analytics("We86JXkUGuQ", data_rilevazione)
for punto, percentuale in curva['rows']:
    print(f"Punto: {punto}, percentuale: {percentuale}")
