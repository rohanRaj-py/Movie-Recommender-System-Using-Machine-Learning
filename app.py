import pickle
import streamlit as st
import requests
import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("TMDB_API_KEY")

# fetch poster
def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}&language=en-US"

    try:
        data = requests.get(url)
        data.raise_for_status()
        data = data.json()

        poster_path = data.get('poster_path')

        if poster_path:
            return "https://image.tmdb.org/t/p/w500/" + poster_path

    except:
        pass

    return "https://placehold.co/500x750?text=No+Poster"


# Recommend
def recommend(movie):
    try:
        index = movies[movies['title'] == movie].index[0]
    except:
        return [], []

    distances = sorted(
        list(enumerate(similarity[index])),
        reverse=True,
        key=lambda x: x[1]
    )

    names = []
    posters = []

    for i in distances[1:6]:
        movie_row = movies.iloc[i[0]]

        names.append(movie_row.title)
        posters.append(fetch_poster(movie_row.movie_id))

    return names, posters


# UI
st.set_page_config(layout="wide")
st.title("🎬 Movie Recommender System")

# Load files
try:
    movies = pickle.load(open('artifacts/movie_list1.pkl', 'rb'))
    similarity = pickle.load(open('artifacts/similarity1.pkl', 'rb'))
except:
    st.error("Run model.py first!")
    st.stop()

movie_list = movies['title'].values

selected_movie = st.selectbox(
    "Select a movie",
    movie_list
)

if st.button("Recommend"):
    names, posters = recommend(selected_movie)

    if len(names) == 0:
        st.error("No recommendations found")
    else:
        cols = st.columns(len(names))

        for col, name, poster in zip(cols, names, posters):
            with col:
                st.text(name)
                st.image(poster)