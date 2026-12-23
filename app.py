import streamlit as st
import pickle
import pandas as pd
import requests
import os


# Fetch movie poster from TMDB
def fetch_poster(movie_id):

    url = f"https://api.themoviedb.org/3/movie/{movie_id}"

    params = {
        "api_key": st.secrets["TMDB_API_KEY"],
        "language": "en-US"
    }

    response = requests.get(url, params=params, timeout=15)

    response.raise_for_status()

    data = response.json()

    poster_path = data.get('poster_path')

    if poster_path:
        return "https://image.tmdb.org/t/p/w500" + poster_path

    return None


# Recommend 10 similar movies
def recommend(movie):

    movie_index = movies[movies['title'] == movie].index[0]

    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:11]

    recommended_movies = []
    recommended_movies_posters = []

    for i in movies_list:

        movie_id = movies.iloc[i[0]].movie_id

        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_movies_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_movies_posters


# Display individual movie
def display_movie(name, poster):

    if poster:
        st.image(poster, use_container_width=True)
    else:
        st.write("Poster unavailable")

    st.text(name)


# Load saved model files
movies_dict = pickle.load(open('data/model/movie_dict.pkl', 'rb'))

movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open('data/model/similarity.pkl', 'rb'))


# Streamlit interface
st.title("Movie recommender systems 🎬")

selected_movie_name = st.selectbox(
    'Select a movie to discover similar movies',
    movies['title'].values
)


if st.button('Recommend'):

    names, posters = recommend(selected_movie_name)

    # Display recommendations in rows of five
    for start in range(0, len(names), 5):

        col = st.columns(5)

        for j in range(5):

            index = start + j

            if index < len(names):

                with col[j]:
                    display_movie(names[index], posters[index])
