import sqlite3
import pandas as pd

conn = sqlite3.connect("statistiche.db")
dati_analytics = pd.read_sql_query("""SELECT video.titolo, analytics.id_video, analytics.views, durata_visualizzazione_media, analytics.iscritti_ottenuti, percentuale_visualizzazione_media, condivisioni, analytics.data FROM analytics
                                    JOIN video ON analytics.id_video = video.id
                                    WHERE analytics.data = (SELECT MAX(data) FROM analytics)""", conn)
conn.close()
print(f"Visualizzazioni medie: {dati_analytics['views'].mean()}")
print(f"Visualizzazioni mediane: {dati_analytics['views'].median()}")
dati_analytics["iscritti_ogni_1000_views"] = dati_analytics["iscritti_ottenuti"] / dati_analytics["views"] * 1000

video_classifica = dati_analytics[dati_analytics["views"] >= 1000]
colonne_utili = ["titolo", "views", "iscritti_ottenuti", "iscritti_ogni_1000_views"]
print(video_classifica.sort_values("iscritti_ogni_1000_views", ascending=False)[colonne_utili].head(5))
