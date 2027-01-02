import matplotlib.pyplot as plt
import sqlite3
conn = sqlite3.connect("statistiche.db")

def disegna_video(id_video):
    datiCurva = conn.execute("SELECT id_video, punto, quota_che_guarda FROM curva WHERE id_video = ? ORDER BY punto", (id_video,)).fetchall()
    dati_video = conn.execute("SELECT durata, titolo FROM video WHERE id = ?", (id_video,)).fetchone()
    durata_video = dati_video[0]
    durata_video = durata_video.replace('PT', '')
    durata_video = durata_video.replace('S', '')
    if('M' in durata_video):
        minuti, secondi = durata_video.split("M", maxsplit=1)
        if(secondi == ""):
            secondi = 0
        durata_video = (int(minuti)*60) + int(secondi)
    else:
        durata_video = int(durata_video)
    punti = []
    quota_che_guarda = []
    for dato in datiCurva:
        punti.append(dato[1] * durata_video)
        quota_che_guarda.append(dato[2] * 100)

    plt.plot(punti, quota_che_guarda, label=dati_video[1])
    plt.xlabel("Secondi")
    plt.ylabel("Percentuale visualizzazione")
    plt.legend()
disegna_video("We86JXkUGuQ")
disegna_video("8nFKPuhydk0")
disegna_video("HX6W78BEj_c")
plt.grid()
plt.show()
conn.close()