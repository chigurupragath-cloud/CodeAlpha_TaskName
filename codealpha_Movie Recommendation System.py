# Telugu Movie Recommendation System

movies = {
    "Baahubali": "kingdom war throne battle action",
    "RRR": "freedom fighters friendship action revolution",
    "Pushpa": "smuggling sandalwood action crime",
    "Ala Vaikunthapurramuloo": "family drama romance entertainment",
    "Arjun Reddy": "love breakup emotions romance",
    "Eega": "revenge fantasy action fly",
    "Magadheera": "reincarnation love war action",
    "Jersey": "cricket sports inspiration family",
    "Pokiri": "undercover police crime action",
    "Srimanthudu": "village development family action"
}

def similarity(desc1, desc2):
    words1 = set(desc1.lower().split())
    words2 = set(desc2.lower().split())
    return len(words1.intersection(words2))

def get_recommendations(movie_name):
    if movie_name not in movies:
        print("Movie not found in the dataset.")
        return

    scores = []

    for movie, description in movies.items():
        if movie != movie_name:
            score = similarity(movies[movie_name], description)
            scores.append((movie, score))

    scores.sort(key=lambda x: x[1], reverse=True)

    print(f"\nRecommended Movies for '{movie_name}':\n")

    for movie, score in scores[:5]:
        print(f"{movie} (Similarity Score: {score})")

# User Input
movie = input("Enter a Telugu movie name: ")
get_recommendations(movie)