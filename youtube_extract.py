from googleapiclient.discovery import build
import pandas as pd

API_KEY = "AIzaSyCAeM-M8g6srMZD7Vhhk6Q1Xa6LvBQ8dvs"
VIDEO_ID = "Wu4JHqSOzyE"

youtube = build("youtube", "v3", developerKey=API_KEY)

comments = []

def get_comments(video_id, token=None):
    request = youtube.commentThreads().list(
        part="snippet",
        videoId=video_id,
        maxResults=100,
        pageToken=token,
        textFormat="plainText"
    )
    return request.execute()

res = get_comments(VIDEO_ID)

while True:
    for item in res["items"]:
        comment = item["snippet"]["topLevelComment"]["snippet"]["textDisplay"]
        comments.append(comment)

    if "nextPageToken" in res:
        res = get_comments(VIDEO_ID, res["nextPageToken"])
    else:
        break

df = pd.DataFrame({"comment": comments})
df.to_csv("youtube_comments_raw.csv", index=False)

print("Comments extracted:", len(df))
