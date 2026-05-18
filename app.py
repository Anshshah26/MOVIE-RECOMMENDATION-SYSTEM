import streamlit as st
import pickle
import pandas as pd
import requests
import os

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="Movie Recommender System", page_icon="🎬", layout="wide", initial_sidebar_state="expanded")

# --- CUSTOM CSS FOR MODERN UI ---
st.markdown("""
<style>
    /* Dark Theme & Typography */
    body {
        color: #ffffff;
        background-color: #0e1117;
    }
    
    /* Header */
    .main-title {
        text-align: center;
        font-size: 3.5rem;
        font-weight: 800;
        background: -webkit-linear-gradient(45deg, #FF4B2B, #FF416C);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0;
        padding-bottom: 20px;
    }
    
    .sub-title {
        text-align: center;
        font-size: 1.2rem;
        color: #a0aec0;
        margin-bottom: 40px;
    }

    /* Movie Cards */
    .movie-card {
        background-color: #1a202c;
        border-radius: 12px;
        padding: 15px;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        margin-bottom: 20px;
    }
    
    .movie-card:hover {
        transform: translateY(-10px);
        box-shadow: 0 10px 20px rgba(255, 65, 108, 0.3);
    }
    
    .movie-card img {
        border-radius: 8px;
        width: 100%;
        max-height: 350px;
        object-fit: cover;
    }
    
    .movie-title {
        font-size: 1.1rem;
        font-weight: 600;
        margin-top: 15px;
        margin-bottom: 5px;
        color: #f7fafc;
        min-height: 50px; /* Aligns titles if lengths differ */
    }
    
    .movie-rating {
        font-size: 0.9rem;
        color: #f6e05e;
        font-weight: 500;
    }
    
    /* Buttons */
    .stButton>button {
        background: linear-gradient(90deg, #FF416C 0%, #FF4B2B 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 10px 24px;
        font-size: 1.1rem;
        font-weight: bold;
        transition: all 0.3s ease;
        width: 100%;
    }
    
    .stButton>button:hover {
        opacity: 0.9;
        transform: scale(1.02);
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 30px;
        margin-top: 50px;
        border-top: 1px solid #2d3748;
        color: #a0aec0;
    }
</style>
""", unsafe_allow_html=True)

# --- HELPER FUNCTIONS ---
@st.cache_data
def load_data():
    try:
        movies_dict = pickle.load(open('movies_dict.pkl', 'rb'))
        movies = pd.DataFrame(movies_dict)
        similarity = pickle.load(open('similarity.pkl', 'rb'))
        return movies, similarity
    except FileNotFoundError:
        st.error("Data files not found. Please run preprocessing first.")
        return None, None

def fetch_poster_and_details(movie_id, api_key):
    if not api_key:
        return "https://via.placeholder.com/500x750?text=No+API+Key", "N/A"
    
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}&language=en-US"
    try:
        response = requests.get(url, timeout=5)
        data = response.json()
        if 'poster_path' in data and data['poster_path']:
            poster_path = data['poster_path']
            full_path = "https://image.tmdb.org/t/p/w500/" + poster_path
        else:
            full_path = "https://via.placeholder.com/500x750?text=No+Poster"
            
        rating = data.get('vote_average', "N/A")
        if rating != "N/A":
            rating = round(rating, 1)
            
        return full_path, rating
    except:
        return "https://via.placeholder.com/500x750?text=Error", "N/A"

def recommend(movie, movies, similarity, api_key):
    try:
        movie_index = movies[movies['title'] == movie].index[0]
        distances = similarity[movie_index]
        movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
        
        recommended_movies = []
        recommended_movies_posters = []
        recommended_movies_ratings = []
        
        for i in movies_list:
            movie_id = movies.iloc[i[0]].movie_id
            recommended_movies.append(movies.iloc[i[0]].title)
            poster, rating = fetch_poster_and_details(movie_id, api_key)
            recommended_movies_posters.append(poster)
            recommended_movies_ratings.append(rating)
            
        return recommended_movies, recommended_movies_posters, recommended_movies_ratings
    except Exception as e:
        st.error(f"Error finding recommendations: {e}")
        return [], [], []

# --- MAIN APP ---
def main():
    st.markdown('<h1 class="main-title">🎬 Movie Recommender System</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-title">Discover your next favorite movie powered by Machine Learning.</p>', unsafe_allow_html=True)
    
    movies, similarity = load_data()
    
    if movies is None:
        st.stop()
        
    # Sidebar
    with st.sidebar:
        st.image("https://cdn-icons-png.flaticon.com/512/3172/3172567.png", width=100)
        st.title("Settings & Info")
        st.markdown("### TMDB API Key")
        st.markdown("To fetch movie posters and ratings, you need a free TMDB API key.")
        
        # Try to get API key from environment first
        env_api_key = os.environ.get('TMDB_API_KEY', '')
        api_key = st.text_input("Enter TMDB API Key:", value=env_api_key, type="password")
        
        if not api_key:
            st.warning("⚠️ Enter your TMDB API key to see posters.")
            st.markdown("[Get an API key here](https://www.themoviedb.org/documentation/api)")
            
        st.markdown("---")
        st.markdown("### 🛠️ Tech Stack")
        st.markdown("- Python & Pandas")
        st.markdown("- Scikit-learn (Cosine Similarity)")
        st.markdown("- Streamlit (UI)")
        st.markdown("- TMDB API")
        
        st.markdown("---")
        st.markdown("### ℹ️ About")
        st.markdown("This system uses **Content-Based Filtering** to recommend similar movies based on genres, keywords, cast, crew, and overview.")

    # Main Selection Area
    st.markdown("### 🔍 Select a Movie")
    
    default_index = 0
    if 'Inception' in movies['title'].values:
        default_index = int(movies[movies['title'] == 'Inception'].index[0])
        
    selected_movie_name = st.selectbox(
        "Type or select a movie from the dropdown to get recommendations:",
        movies['title'].values,
        index=default_index
    )

    # Recommend Button
    if st.button('✨ Show Recommendations'):
        with st.spinner('Crunching numbers and finding the best matches...'):
            names, posters, ratings = recommend(selected_movie_name, movies, similarity, api_key)
            
            if names:
                st.markdown("### 🎯 Top 5 Recommendations for you:")
                st.markdown("<br>", unsafe_allow_html=True)
                
                # Display in grid format (columns)
                cols = st.columns(5)
                
                for i in range(5):
                    with cols[i]:
                        st.markdown(f"""
                        <div class="movie-card">
                            <img src="{posters[i]}" alt="{names[i]}">
                            <div class="movie-title">{names[i]}</div>
                            <div class="movie-rating">⭐ {ratings[i]}/10</div>
                        </div>
                        """, unsafe_allow_html=True)
                        
                # Bonus Feature: Explanation (Mocked based on content similarity)
                st.success(f"**Why these?** Because you liked *{selected_movie_name}*, we found these movies share similar genres, cast, directors, or thematic keywords!")

    # Footer
    st.markdown("""
    <div class="footer">
        Built with ❤️ using AI & Streamlit | Data from TMDB 5000 Movies Dataset
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
