# cord19_analysis.py

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

# ============== Part 1: Data Loading and Basic Exploration ==============
DATA_FILE = "metadata.csv"

# Check if file exists
if not os.path.exists(DATA_FILE):
    raise FileNotFoundError(f"{DATA_FILE} not found. Please download it from Kaggle.")

# Load dataset
df = pd.read_csv(DATA_FILE, low_memory=False)

# Display basic info
print("Shape of dataset:", df.shape)
print(df.info())
print("Missing values per column:\n", df.isnull().sum())

# ============== Part 2: Data Cleaning and Preparation ==============
# Handle missing values: keep only useful columns
df = df[['title', 'abstract', 'publish_time', 'journal', 'source_x']].copy()

# Drop rows without title or publish_time
df = df.dropna(subset=['title', 'publish_time'])

# Convert publish_time to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df = df.dropna(subset=['publish_time'])

# Extract year
df['year'] = df['publish_time'].dt.year

# Abstract word count
df['abstract_word_count'] = df['abstract'].fillna("").apply(lambda x: len(x.split()))

# ============== Part 3: Data Analysis and Visualization ==============
# 1. Papers per year
year_counts = df['year'].value_counts().sort_index()

# 2. Top journals
top_journals = df['journal'].value_counts().head(10)

# 3. Distribution of sources
source_counts = df['source_x'].value_counts().head(10)

# Visualization functions
def plot_publications_over_time():
    plt.figure(figsize=(8, 5))
    sns.barplot(x=year_counts.index, y=year_counts.values, color="skyblue")
    plt.title("Publications by Year")
    plt.xlabel("Year")
    plt.ylabel("Number of Publications")
    st.pyplot(plt)

def plot_top_journals():
    plt.figure(figsize=(8, 5))
    sns.barplot(y=top_journals.index, x=top_journals.values, palette="viridis")
    plt.title("Top Journals by Number of Publications")
    plt.xlabel("Number of Publications")
    plt.ylabel("Journal")
    st.pyplot(plt)

def plot_sources():
    plt.figure(figsize=(8, 5))
    sns.barplot(y=source_counts.index, x=source_counts.values, palette="magma")
    plt.title("Top Sources of Publications")
    plt.xlabel("Number of Publications")
    plt.ylabel("Source")
    st.pyplot(plt)

# ============== Part 4: Streamlit Application ==============
def run_app():
    st.title("CORD-19 Data Explorer")
    st.write("Exploring COVID-19 research papers metadata using Pandas, Matplotlib, and Seaborn.")

    # Dataset preview
    st.subheader("Sample of Data")
    st.write(df.head())

    # Filter by year
    year_range = st.slider("Select year range", int(df['year'].min()), int(df['year'].max()), (2020, 2021))
    filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

    st.subheader("Number of Publications Over Time")
    plot_publications_over_time()

    st.subheader("Top Journals")
    plot_top_journals()

    st.subheader("Top Sources")
    plot_sources()

    st.subheader("Filtered Data Sample")
    st.write(filtered_df.head())

# Run app if executed directly
if __name__ == "__main__":
    run_app()