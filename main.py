from fetch_data import *
from sentiment_analysis import *
from visualization import *
from recommendation import *


def calculate_average(ratings):
    total = sum(ratings.values())
    avg = total / len(ratings)
    return avg


movie_name = input("Enter movie name: ")


data = get_movie_data(movie_name)


if data:

    ratings = extract_ratings(data)

    average_rating = calculate_average(ratings)

    sentiment_score = analyze_sentiment()

    # final score formula
    final_score = (average_rating * 0.8) + (sentiment_score * 20)

    result = recommend(final_score)

    print("\nMovie:", movie_name)
    print("\nRatings:")

    for platform, score in ratings.items():
        print(platform, ":", score)

    print("\nAverage Rating:", round(average_rating, 2))
    print("Sentiment Score:", round(sentiment_score, 2))
    print("Final Score:", round(final_score, 2))
    print("Recommendation:", result)

    plot_ratings(ratings)

else:
    print("Movie not found")