def recommend(score):

    if score >= 80:
        return "WATCH"

    elif score >= 60:
        return "AVERAGE"

    else:
        return "SKIP"

