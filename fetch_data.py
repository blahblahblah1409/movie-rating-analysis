import requests

API_KEY = "81c4c20b"


def get_movie_data(movie_name):
    url = f"http://www.omdbapi.com/?t={movie_name}&apikey={API_KEY}"

    response = requests.get(url)
    data = response.json()

    if data["Response"] == "True":
        return data
    else:
        return None


def extract_ratings(data):
    ratings = {}

    for item in data["Ratings"]:
        source = item["Source"]
        value = item["Value"]

        if "/10" in value:
            ratings[source] = float(value.split("/")[0]) * 10

        elif "%" in value:
            ratings[source] = float(value.replace("%", ""))

        elif "/100" in value:
            ratings[source] = float(value.split("/")[0])

    return ratings




def extract_ratings(data):

    ratings = {}

    for item in data["Ratings"]:

        source = item["Source"]
        value = item["Value"]

        # check /100 FIRST
        if "/100" in value:
            ratings[source] = float(value.split("/")[0])

        elif "/10" in value:
            ratings[source] = float(value.split("/")[0]) * 10

        elif "%" in value:
            ratings[source] = float(value.replace("%", ""))

    return ratings



# temporary test
movie = get_movie_data("Inception")

ratings = extract_ratings(movie)

print(ratings)