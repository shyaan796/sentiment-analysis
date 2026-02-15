
from textblob import TextBlob

with open("texts.txt", "r") as file:
    lines = file.readlines()

print("Sentiment Analysis Results:\n")

for line in lines:
    text = line.strip()
    if text == "":
        continue

    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    if polarity > 0:
        label = "Positive"
    elif polarity < 0:
        label = "Negative"
    else:
        label = "Neutral"

    print(f"Text: {text}")
    print(f"Sentiment: {label}")
    print(f"Polarity: {polarity}")
    print("-" * 40)
