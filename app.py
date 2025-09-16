from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# ------------------------------
# Load Indian movie dataset
# ------------------------------
movies = pd.read_csv(r"C:\\Users\\suhani\\OneDrive\\Desktop\\SUHANI\\PROJECTS\\movie_recommender\\data\\indian movies.csv")

# Fill missing values
movies["Genre"] = movies["Genre"].fillna("")
movies["Language"] = movies["Language"].fillna("Unknown")

# ------------------------------
# Recommendation function
# ------------------------------
def get_recommendations(selected_genre=None, selected_language=None, top_n=10):
    df = movies.copy()

    if selected_genre:
        df = df[df["Genre"].str.contains(selected_genre, case=False, na=False)]

    if selected_language:
        df = df[df["Language"].str.lower() == selected_language.lower()]

    # Return top_n movies by rating (fallback: random if too few)
    if not df.empty:
        df = df.sort_values(by="Rating(10)", ascending=False).head(top_n)
        return df["Movie Name"].tolist()
    else:
        return []


# ------------------------------
# Flask routes
# ------------------------------
@app.route("/", methods=["GET", "POST"])
def index():
    recommendations = []
    selected_genre = ""
    selected_language = ""

    # Unique genres
    all_genres = sorted({g.strip() for sublist in movies["Genre"].str.split("|") for g in sublist if g})

    # Unique languages
    all_languages = sorted(movies["Language"].unique())

    if request.method == "POST":
        selected_genre = request.form.get("genre")
        selected_language = request.form.get("language")
        recommendations = get_recommendations(selected_genre, selected_language, top_n=10)

    return render_template(
        "index.html",
        recommendations=recommendations,   # ✅ just a list
        all_genres=all_genres,
        selected_genre=selected_genre,
        all_languages=all_languages,
        selected_language=selected_language
    )


# ------------------------------
# Run the app
# ------------------------------
if __name__ == "__main__":
    app.run(debug=True)
