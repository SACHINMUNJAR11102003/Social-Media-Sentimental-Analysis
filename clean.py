import pandas as pd
import re
import nltk
nltk.download('stopwords')
from nltk.corpus import stopwords

df = pd.read_csv("youtube_comments_raw.csv")

stop_words = set(stopwords.words('english'))

def clean_text(t):
    t = t.lower()
    t = re.sub(r"http\S+|www\S+|https\S+", "", t)
    t = re.sub(r"[^a-zA-Z ]", "", t)
    t = " ".join([w for w in t.split() if w not in stop_words])
    return t

df["cleaned"] = df["comment"].apply(clean_text)
df.to_csv("youtube_comments_clean.csv", index=False)

print("Cleaning Completed!")
