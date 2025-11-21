import pandas as pd
from textblob import TextBlob

def get_sentiment(text):
    if not isinstance(text, str):   # Prevent crash on NaN/None/float
        text = ""
    polarity = TextBlob(text).sentiment.polarity
    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"


df = pd.read_csv("youtube_comments_clean.csv")

# Replace NaN with empty string
df["cleaned"] = df["cleaned"].fillna("")

df["sentiment"] = df["cleaned"].apply(get_sentiment)

df.to_csv("sentiment_output.csv", index=False)

print("Sentiment analysis completed!")
