import matplotlib.pyplot as plt


def plot_ratings(ratings):

    platforms = list(ratings.keys())
    values = list(ratings.values())

    plt.bar(platforms, values)

    plt.title("Movie Rating Comparison")
    plt.xlabel("Platforms")
    plt.ylabel("Ratings out of 100")

    plt.show()

