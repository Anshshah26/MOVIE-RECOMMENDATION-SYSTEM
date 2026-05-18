# 🎬 Movie Recommender System

A complete Movie Recommendation System built with Python, Streamlit, and Machine Learning. This project uses Content-Based Filtering and Cosine Similarity to recommend similar movies based on user selection.

## ✨ Features
- Modern, clean, dark-themed UI.
- Fast recommendation using Cosine Similarity precomputed matrix.
- High-quality movie posters retrieved dynamically from the TMDB API.
- Grid-based card layout with smooth hover effects.

## 🛠️ Tech Stack
- **Python** for core logic
- **Pandas & Numpy** for data manipulation
- **Scikit-Learn** for generating word vectors and cosine similarity
- **NLTK** for natural language stemming
- **Streamlit** for the frontend
- **Requests** for querying the TMDB API

## 🚀 How to Run Locally

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Download dataset:**
   Run the download script to fetch the TMDB 5000 Movies dataset.
   ```bash
   python download_data.py
   ```

3. **Preprocess the data:**
   This will clean the dataset and generate the necessary `.pkl` files (`movies_dict.pkl` and `similarity.pkl`).
   ```bash
   python preprocess.py
   ```

4. **Run the Streamlit app:**
   ```bash
   streamlit run app.py
   ```

5. **Set TMDB API Key:**
   To view movie posters, you will need a free TMDB API key. You can input this directly in the app's sidebar or set the `TMDB_API_KEY` environment variable.
