# Import necessary libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set a consistent visual style
sns.set(style="whitegrid")

# 1. Load the Dataset
# Ensure the CSV file (IMDb 5000 dataset) exists in your working directory
movies = pd.read_csv("movie_metadata.csv")

# Rename columns to match expected names
movies.rename(columns={
    'genres': 'Genre',
    'budget': 'Budget',
    'gross': 'Revenue',
    'imdb_score': 'Rating',
    'title_year': 'Release Year'
}, inplace=True)

# 2. Data Cleaning: Remove rows with missing values in key columns
movies.dropna(
    subset=["Genre", "Budget", "Revenue", "Rating", "Release Year"],
    inplace=True
)

# Convert Release Year to integer
movies["Release Year"] = movies["Release Year"].astype(int)

# 3. Data Transformation: Extract Primary Genre
# For movies with multiple genres, take only the first genre
movies["Primary Genre"] = movies["Genre"].apply(
    lambda x: x.split(",")[0].strip()
)

# ----- Genre Analysis -----
genre_counts = movies["Primary Genre"].value_counts().reset_index()
genre_counts.columns = ["Genre", "Count"]

plt.figure(figsize=(12, 6))
sns.barplot(data=genre_counts, x="Genre", y="Count", palette="viridis")
plt.title("Movie Count by Primary Genre")
plt.xlabel("Genre")
plt.ylabel("Number of Movies")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# ----- Budget vs Revenue Analysis -----
plt.figure(figsize=(12, 6))
sns.scatterplot(
    data=movies,
    x="Budget",
    y="Revenue",
    hue="Primary Genre",
    alpha=0.7,
    palette="deep"
)
plt.title("Budget vs Revenue")
plt.xlabel("Budget (USD)")
plt.ylabel("Revenue (USD)")
plt.legend(title="Genre", bbox_to_anchor=(1.05, 1), loc="upper left")
plt.tight_layout()
plt.show()

# ----- Rating Distribution Analysis -----
plt.figure(figsize=(12, 6))
sns.histplot(movies["Rating"], bins=20, kde=True, color="skyblue")
plt.title("Distribution of Movie Ratings")
plt.xlabel("Rating")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# ----- Average Rating Over Time -----
avg_rating_by_year = (
    movies.groupby("Release Year")["Rating"]
    .mean()
    .reset_index()
)

plt.figure(figsize=(12, 6))
sns.lineplot(
    data=avg_rating_by_year,
    x="Release Year",
    y="Rating",
    marker="o",
    color="coral"
)
plt.title("Average Movie Rating Over the Years")
plt.xlabel("Release Year")
plt.ylabel("Average Rating")
plt.tight_layout()
plt.show()
