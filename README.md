# CORD-19 Metadata Analysis

## Overview

This project analyzes the **CORD-19 research dataset** metadata and
creates a simple Streamlit application to display findings.\
It demonstrates data loading, cleaning, analysis, visualization, and
building an interactive app.

## Learning Objectives

By completing this project, you will: - Practice loading and exploring a
real-world dataset using **Pandas** - Perform basic data cleaning and
transformations - Create visualizations using **Matplotlib** and
**Seaborn** - Build an interactive web app with **Streamlit** - Present
meaningful data insights

## Dataset

We use the `metadata.csv` file from the [CORD-19
dataset](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge).\
This file includes: - Paper titles and abstracts - Publication dates -
Authors and journals - Source information

> Note: The full dataset is very large. This project works with only the
> **metadata.csv** file.

## Tools Used

-   Python 3.7+
-   Pandas (data manipulation)
-   Matplotlib & Seaborn (visualizations)
-   Streamlit (web application)

## Features

-   Load and clean metadata
-   Count publications per year
-   Identify top journals and sources
-   Display data insights interactively in a Streamlit app

## Running the Project

### 1. Install dependencies

``` bash
pip install pandas matplotlib seaborn streamlit
```

### 2. Download dataset

Download `metadata.csv` from Kaggle and place it in the project folder.

### 3. Run the Streamlit app

``` bash
streamlit run cord19_analysis.py
```

## Project Structure

    ├── cord19_analysis.py   # Main analysis and Streamlit app
    ├── metadata.csv         # Dataset file (not included in repo)
    └── README.md            # Project documentation

## Expected Output

-   Bar chart of publications over time
-   Top journals publishing COVID-19 papers
-   Source distribution visualization
-   Interactive filtering by year range
-   Data samples displayed in the app

## Reflection

This project demonstrates the basics of: - Loading and cleaning datasets
with missing values - Summarizing data with Pandas - Using Seaborn for
enhanced visualizations - Building a simple but functional web app for
data exploration
