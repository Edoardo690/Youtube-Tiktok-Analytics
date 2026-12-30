import os
import requests
from dotenv import load_dotenv
load_dotenv()
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")
ID_VIDEO = "mU6pfiw9_kc"
r = requests.get("https://www.googleapis.com/youtube/v3/videos", params={"part": "snippet,statistics,contentDetails", "id":ID_VIDEO, "key":YOUTUBE_API_KEY})
print(r.status_code)
dati = r.json()
video = dati['items'][0]
pubblicato_il = video['snippet']['publishedAt']
title = video['snippet']['title']
tags = video['snippet']['tags']
durata = video['contentDetails']['duration']
views = video['statistics']['viewCount']
like = video['statistics']['likeCount']
comment = video['statistics']['commentCount']
print(f"""
pubblicato_il = {pubblicato_il}
titolo = {title}
tags = {tags}
durata = {durata}
views = {views}
like = {like}
commenti = {comment}
""")