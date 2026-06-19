from textblob import TextBlob


reviews = [
    "Amazing movie with brilliant acting",
    "The storyline was a little slow",
    "Excellent cinematography and soundtrack"
]


def analyze_sentiment():

    scores = []

    for review in reviews:
        sentiment = TextBlob(review).sentiment.polarity
        scores.append(sentiment)

    average_sentiment = sum(scores) / len(scores)

    return average_sentiment


print(analyze_sentiment())