import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sentiment_output.csv")

sentiment_counts = df['sentiment'].value_counts()

labels = sentiment_counts.index
sizes = sentiment_counts.values

plt.figure(figsize=(7, 7))
plt.pie(
    sizes,
    labels=labels,
    autopct='%1.1f%%',
    shadow=True,
    startangle=140
)

plt.title("Sentiment Analysis Pie Chart (YouTube Comments)")
plt.axis('equal')

plt.show(block=True)   # IMPORTANT FIX
