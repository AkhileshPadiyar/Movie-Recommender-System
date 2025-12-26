import streamlit as st
import pandas as pd;
import pickle
import requests
import time
from dotenv import load_dotenv
import os

load_dotenv()

session = requests.Session()


def fetch_poster(movie_id):
    API_KEY = os.getenv('API_KEY')
    ACCESS_TOKEN = os.getenv('ACCESS_TOKEN')
    url = url = "https://api.themoviedb.org/3/movie/{}?api_key={}&language=en-US".format(movie_id, API_KEY)
    # st.text(url)

    headers = {
        "accept": "application/json",
        "Authorization": ACCESS_TOKEN
    }

    response = session.get(url, headers=headers, timeout=10)

    data = response.json()
    time.sleep(0.4)
    poster_path = data.get("poster_path")
    if not poster_path:
        return ""
    return 'https://image.tmdb.org/t/p/w342/' + poster_path


movies_df = pickle.load(open('movies.pkl', 'rb'))
movies = movies_df['title']

similarity = pickle.load(open('similarity.pkl', 'rb'))

st.title('Movie Recommendation System')

def recommend(movie):
    movie_index = movies_df[movies_df['title'] == movie].index[0]
    distances = similarity[movie_index]
    indexes = sorted(list(enumerate(distances)), reverse = True, key = lambda x : x[1])[1: 6]

    recommended_movies = []
    movies_poster = []
    for i in indexes:
        recommended_movies.append(movies_df.iloc[i[0]]['title'])
        movies_poster.append(fetch_poster(movies_df.iloc[i[0]]['movie_id']))
    return recommended_movies, movies_poster



movie_name = st.selectbox('Select a movie',
movies)


if st.button('recommend'):
    recommend_movies, movies_posters = recommend(movie_name)
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.image(movies_posters[0])
        st.caption(recommend_movies[0])
    with col2:
        st.image(movies_posters[1])
        st.caption(recommend_movies[1])
    with col3:
        st.image(movies_posters[2])
        st.caption(recommend_movies[2])
    with col4:
        st.image(movies_posters[3])
        st.caption(recommend_movies[3])
    with col5:
        st.image(movies_posters[4])
        st.caption(recommend_movies[4])
