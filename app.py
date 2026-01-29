import streamlit as st
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# --------------------
# Page Config
# --------------------
st.set_page_config(
    page_title="Movie Rating Analysis",
    layout="wide"
)

# --------------------
# Custom CSS (Dark Theme)
# --------------------
st.markdown("""
<style>
body {
    background-color: #0e1117;
    color: white;
}
.movie-card {
    background-color: #1c1e26;
    padding: 16px;
    border-radius: 12px;
    margin-bottom: 12px;
}
</style>
""", unsafe_allow_html=True)

# --------------------
# Database Connection
# --------------------
@st.cache_data
def load_data():
    conn = sqlite3.connect("movies.db")
    df = pd.read_sql("SELECT * FROM movies", conn)
    conn.close()
    return df

df = load_data()

# --------------------
# Sidebar Filters
# --------------------
st.sidebar.header("🎛️ Filters")

all_genres = sorted(df["genre"].unique())
selected_genres = st.sidebar.multiselect(
    "Select Genre(s)",
    all_genres,
    default=all_genres
)

year_min, year_max = int(df["year"].min()), int(df["year"].max())
selected_years = st.sidebar.slider(
    "Year Range",
    year_min,
    year_max,
    (year_min, year_max)
)

search_query = st.sidebar.text_input("Search Title")

# --------------------
# Apply Filters
# --------------------
filtered_df = df[
    (df["genre"].isin(selected_genres)) &
    (df["year"].between(selected_years[0], selected_years[1]))
]

if search_query:
    filtered_df = filtered_df[
        filtered_df["title"].str.contains(search_query, case=False)
    ]

# --------------------
# Main Dashboard
# --------------------
st.title("🎬 Movie Rating Analysis Dashboard")

# --- Top Movies Section ---
st.subheader("🔥 Top Movies")

top_movies = filtered_df.sort_values(
    by="year",
    ascending=False
).head(5)

for _, row in top_movies.iterrows():
    st.markdown(f"""
    <div class="movie-card">
        <h4>{row['title']} ({row['year']})</h4>
        <p><strong>Genre:</strong> {row['genre']}</p>
        <p><strong>Director:</strong> {row['director']}</p>
        <p>{row['description']}</p>
    </div>
    """, unsafe_allow_html=True)

# --------------------
# Movie Table
# --------------------
st.subheader("📋 Movie Database")
st.dataframe(
    filtered_df[["title", "genre", "director", "actor", "year", "runtime"]],
    use_container_width=True
)

# -----------
# Genre Distribution Chart
# --------------------
st.subheader("📊 Movies per Genre")

genre_counts = filtered_df["genre"].value_counts()

fig, ax = plt.subplots()
genre_counts.plot(kind="bar", ax=ax)
ax.set_ylabel("Number of Movies")
ax.set_xlabel("Genre")

st.pyplot(fig)