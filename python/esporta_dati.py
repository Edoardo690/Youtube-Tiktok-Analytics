import csv
import sqlite3
import os
conn = sqlite3.connect("statistiche.db")
righeStorico = conn.execute("SELECT id_video, piattaforma, views, likes, commenti, data FROM storico ORDER BY data").fetchall()
righeVideo = conn.execute("SELECT id, piattaforma, titolo, pubblicato_il, durata FROM video ORDER BY pubblicato_il").fetchall()
righeCurva = conn.execute("SELECT id_video, punto, quota_che_guarda FROM curva ORDER BY id_video, punto").fetchall()
righeAnalytics = conn.execute("SELECT id_video, views, durata_visualizzazione_media, percentuale_visualizzazione_media, iscritti_ottenuti, condivisioni, data FROM analytics ORDER BY data").fetchall()
conn.close()
os.makedirs("dati", exist_ok=True)
def scriviDati(nomeFile: str, colonne: list, righe: list):
    with open(f"dati/{nomeFile}.csv", "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(colonne)
        for riga in righe:
            writer.writerow(riga)
scriviDati("storico", ["id_video", "piattaforma", "views", "likes", "commenti", "data"], righeStorico)

scriviDati("video", ["id", "piattaforma", "titolo", "pubblicato_il", "durata"], righeVideo)

scriviDati("curva", ["id_video", "punto", "quota_che_guarda"], righeCurva)

scriviDati("analytics", ["id_video", "views", "durata_visualizzazione_media", "percentuale_visualizzazione_media", "iscritti_ottenuti", "condivisioni", "data"], righeAnalytics)


print(f"Lunghezza righe video: {len(righeVideo)} \t Lunghezza righe storico: {len(righeStorico)}\nLunghezza righe Curva: {len(righeCurva)} \t Lunghezza righe analytics: {len(righeAnalytics)}")
