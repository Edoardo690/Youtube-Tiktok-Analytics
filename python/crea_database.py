import sqlite3
conn = sqlite3.connect("statistiche.db")
conn.execute("""
    CREATE TABLE IF NOT EXISTS video (
        id TEXT NOT NULL,
        piattaforma TEXT NOT NULL,
        titolo TEXT,
        pubblicato_il TEXT,
        durata TEXT,
        PRIMARY KEY(id, piattaforma)
    )
""")
conn.execute("""
    CREATE TABLE IF NOT EXISTS storico (
        id_video TEXT NOT NULL NOT NULL,
        piattaforma TEXT NOT NULL,
        views INTEGER,
        likes INTEGER,
        commenti INTEGER,
        data TEXT NOT NULL,
        PRIMARY KEY (data, id_video, piattaforma)
    )
""")
conn.execute("""
    CREATE TABLE IF NOT EXISTS analytics (
        id_video TEXT NOT NULL,
        views INTEGER,
        durata_visualizzazione_media FLOAT,
        percentuale_visualizzazione_media FLOAT,
        iscritti_ottenuti INTEGER,
        condivisioni INTEGER,
        data TEXT NOT NULL,
        PRIMARY KEY (data, id_video)
    )
""")
conn.execute("""
    CREATE TABLE IF NOT EXISTS curva (
        id_video TEXT NOT NULL,
        punto FLOAT,
        quota_che_guarda FLOAT,
        PRIMARY KEY (id_video, punto)
    )
""")
conn.commit()
conn.close()