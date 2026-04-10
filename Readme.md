# 🎬 Movie Recommender System Using Machine Learning

## 📌 Overview

Recommendation systems are an essential part of modern applications, helping users make quick and relevant decisions in a world full of choices. This project builds a **content-based movie recommendation system** that suggests similar movies based on user interest.

The system analyzes movie features such as **overview, genres, keywords, cast, and crew**, and recommends movies that are most similar to the selected one.

---

## 🚀 Features

- 🎯 Recommend top 5 similar movies
- 🧠 Uses cosine similarity for accurate recommendations
- 🎬 Fetches movie posters using TMDB API
- ⚡ Fast and efficient recommendation system
- 🌐 Interactive web interface using Streamlit

---
## 📸 Demo

![App Screenshot](assets/demo.png)

## 🧠 Types of Recommendation Systems

### 1️⃣ Content-Based Filtering
- Uses movie attributes (genre, cast, overview)
- Recommends similar items based on user interest
- Example: YouTube, Spotify

**Limitation:**
- Over-specialization (recommends only similar types)

---

### 2️⃣ Collaborative Filtering
- Based on user-item interactions
- Uses behavior of similar users

**Limitations:**
- Cold start problem (new users/items)
- Computationally expensive
- Popular items dominate recommendations

---

### 3️⃣ Hybrid Systems
- Combination of content-based + collaborative filtering
- Used in modern platforms like Netflix and Amazon

---

## ⚙️ How the System Works

1. Merge movies and credits datasets  
2. Extract important features:
   - Overview  
   - Genres  
   - Keywords  
   - Cast  
   - Crew (Director)  
3. Combine features into a single column (`tags`)  
4. Convert text data into vectors using **CountVectorizer**  
5. Compute similarity using **Cosine Similarity**  
6. Recommend movies with highest similarity scores  

---

## 📊 Cosine Similarity

Cosine similarity measures how similar two movies are based on their feature vectors.

- Value range: **0 to 1**

| Value | Meaning |
|------|--------|
| 0 | Completely different |
| 1 | Exactly similar |

---

## 📂 Dataset Used

- TMDB 5000 Movies Dataset  
- TMDB 5000 Credits Dataset  

---

## 🛠️ Tech Stack

- Python  
- Pandas  
- NumPy  
- Scikit-learn  
- Streamlit  
- TMDB API  

---

## 📁 Project Structure

```plaintext
movie_recommender_system/
│
├── app.py
├── model_code.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env
│
├── data_set/
│   ├── tmdb_5000_movies.csv
│   └── tmdb_5000_credits.csv
│
├── artifacts/
│   ├── movie_list.pkl
│   └── similarity.pkl
│
└── model_code.py

```
---

## ⚙️ Installation & Usage

### Step 1: Clone the repository
```bash
git clone https://github.com/rohanRaj-py/Movie-Recommender-System-Using-Machine-Learning
cd Movie-Recommender-System-Using-Machine-Learning
```
```bash
pip install -r requirements.txt
```
```bash
python model_code.py
```
```bash
streamlit run app.py
```

