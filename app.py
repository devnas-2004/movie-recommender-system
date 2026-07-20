import streamlit as st
import pickle
import pandas as pd
import requests

def fetch_poster(movie_id):

    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=c00d927111a1bc0608b8cc62cde44cfe"

    response = requests.get(url)
    data = response.json()

    print(movie_id)
    print(data)

    poster_path = data.get("poster_path")

    if poster_path:
        print("Poster URL:", "https://image.tmdb.org/t/p/w500" + data["poster_path"])
        return "https://image.tmdb.org/t/p/w500" + poster_path
    else:
        return "https://via.placeholder.com/500x750?text=No+Poster"

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]

    # return index of specific movie passed to function
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    recommended_movies=[]
    recommended_movies_posters=[]
    # printing indexes of most similar 5 movies
    for i in movies_list:
        movie_id=movies.iloc[i[0]].movie_id
        #fetch poster from API

        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_movies_posters.append(fetch_poster(movie_id))
    return recommended_movies, recommended_movies_posters


import pickle
import gzip

movies = pickle.load(open("movies.pkl", "rb"))

with gzip.open("similarity.pkl.gz", "rb") as f:
    similarity = pickle.load(f)

st.title("Movie Recommender System")
selected_movie_name = st.selectbox(
'Select a movie for similar recommendations',
movies['title'].values)

if st.button('Recommend'):
    names,posters = recommend(selected_movie_name)

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
            st.text(names[0])
            st.image(posters[0])

    with col2:
         st.text(names[1])
         st.image(posters[1])

    with col3:
        st.text(names[2])
        st.image(posters[2])

    with col4:
        st.text(names[3])
        st.image(posters[3])

    with col5:
        st.text(names[4])
        st.image(posters[4])