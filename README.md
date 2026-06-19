# Movie Rating Analysis 🎬

A Python-based project that analyzes movie ratings from multiple platforms and provides an overall recommendation based on rating comparison and sentiment analysis.

## Features

* Fetches movie data using OMDb API
* Extracts ratings from IMDb, Rotten Tomatoes, and Metacritic
* Converts ratings to a common scale out of 100
* Performs sentiment analysis on sample user reviews using TextBlob
* Displays rating comparison using Matplotlib bar charts
* Calculates overall movie score
* Gives recommendation: Watch / Average / Skip

## Technologies Used

* Python
* Requests
* Matplotlib
* TextBlob
* Git & GitHub

## Project Workflow

User Input → Fetch API Data → Extract Ratings → Sentiment Analysis → Average Rating Calculation → Final Score → Recommendation → Visualization

## Sample Output

Movie: Inception

IMDb: 88
Rotten Tomatoes: 87
Metacritic: 74

Average Rating: 83
Sentiment Score: 0.42
Final Score: 74.8

Recommendation: AVERAGE
