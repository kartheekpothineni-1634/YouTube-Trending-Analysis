# YouTube Trending Videos Analysis

## Project Information

| Detail | Description |
|---|---|
| Project Title | YouTube Trending Videos Analysis |
| University | Sai University |
| Department | SCDS |
| Academic Year | Second Year |
| Project Domain | Data Analytics |
| Project Type | Team Project |

---

## 1. Introduction

YouTube is one of the largest video-sharing platforms, generating enormous amounts of data every day. Understanding this data helps identify popular video categories, trending content, audience engagement, and successful YouTube channels.

The **YouTube Trending Videos Analysis** project focuses on analyzing YouTube trending video data from India using Python, data visualization techniques, SQL, and an interactive Streamlit dashboard.

The project transforms raw data into meaningful insights through data cleaning, preprocessing, exploratory data analysis, database management, and visualization.

## 2. Objectives

The main objectives of this project are:

- To analyze YouTube trending video data.
- To clean and preprocess the raw dataset.
- To identify popular video categories.
- To analyze views, likes, and comments.
- To identify top-performing YouTube channels.
- To visualize trends using charts and graphs.
- To perform data analysis using SQL queries.
- To develop an interactive dashboard using Streamlit.

## 3. Technologies Used

| Technology | Application |
|---|---|
| Python | Data analysis and programming |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical computations |
| Matplotlib | Static data visualization |
| Seaborn | Statistical visualization |
| Plotly | Interactive visualizations |
| SQLite | Database management |
| SQL | Querying and analyzing data |
| Streamlit | Interactive web dashboard |

## 4. Dataset Description

**Dataset Source:** Kaggle – YouTube Trending Video Dataset

**Country:** India

The project uses the following dataset files:

- `INvideos.csv` – Contains YouTube trending video information.
- `IN_category_id.json` – Contains video category details.

The original dataset contains:

- 37,352 records
- 16 columns

After data preprocessing, the final dataset contains:

- 33,089 records
- 21 columns

Important attributes include video title, channel title, category, publish time, views, likes, dislikes, and comment count.

## 5. Data Preprocessing

Data preprocessing is performed to improve the quality and reliability of the dataset.

The following operations are performed:

1. Loading the raw dataset using Pandas.
2. Identifying and removing duplicate records.
3. Handling missing descriptions.
4. Converting date columns into proper date formats.
5. Converting numerical columns into appropriate data types.
6. Removing invalid records.
7. Combining video category information with the dataset.
8. Encoding category information.
9. Identifying outliers using the Interquartile Range (IQR) method.

### Preprocessing Results

| Description | Count |
|---|---:|
| Original Records | 37,352 |
| Duplicate Records Removed | 4,263 |
| Final Cleaned Records | 33,089 |

## 6. Data Visualization

Six visualizations are generated to understand different aspects of YouTube trending videos.

| Visualization | Purpose |
|---|---|
| Category Distribution | Displays the distribution of videos across categories |
| Category Views | Compares views across different categories |
| Top Channels | Identifies channels with high video performance |
| Trending Over Time | Shows trending video patterns over time |
| Views Distribution | Displays the distribution of video views |
| Views vs Likes | Examines the relationship between views and likes |

All generated charts are stored in:

`visualizations/charts/`

## 7. SQL Database Analysis

SQLite is used to store and manage the cleaned YouTube dataset.

**Database Name:** `youtube.db`

**Table Name:** `youtube_videos`

The project includes five SQL queries:

1. Finding top categories based on average views.
2. Finding the most-viewed videos.
3. Identifying top channels based on total views.
4. Calculating average likes and comments by category.
5. Analyzing trending video records by date.

SQL queries are available in:

`database/queries.sql`

## 8. Interactive Streamlit Dashboard

An interactive dashboard is developed using Streamlit to make data exploration easier.

The application contains four main sections:

### Dashboard
Provides an overview of the YouTube dataset and important statistics.

### Category Insights
Displays category-wise video analysis and engagement patterns.

### Video Explorer
Allows users to explore individual videos using filters.

### Channel Analytics
Provides information about YouTube channel performance.

The dashboard also supports interactive charts, filtering options, and CSV downloads.

## 9. Project Folder Structure

```text
YouTube-Trending-Analysis/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── raw/
│   └── processed/
│       └── cleaned_data.csv
│
├── preprocessing/
│   └── cleaning.py
│
├── visualizations/
│   ├── charts.py
│   └── charts/
│
└── database/
    ├── youtube.db
    └── queries.sql
```

## 10. Installation and Execution

Follow these steps to run the project on your computer.

### Step 1: Clone the GitHub Repository

```bash
git clone https://github.com/kartheekpothineni-1634/YouTube-Trending-Analysis.git
```

### Step 2: Navigate to the Project Folder

```bash
cd YouTube-Trending-Analysis
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
streamlit run app.py --server.port 8505
```

The application will open in your browser at:

`http://localhost:8505`

**Note:** The application requires the processed dataset and database files. Ensure the required data files are available before running it.

## 11. Project Links

**GitHub Repository:**

https://github.com/kartheekpothineni-1634/YouTube-Trending-Analysis

**Live Streamlit Application:**

https://youtube-trending-analysis-gys6ye6sydu4bmka9zkhpu.streamlit.app/

## 12. Future Enhancements

The project can be improved in the future by:

- Integrating the YouTube Data API for real-time data.
- Adding sentiment analysis of YouTube comments.
- Implementing machine learning models to predict video popularity.
- Adding more interactive visualizations.
- Expanding the analysis to multiple countries.
- Improving dashboard functionality.

## 13. Conclusion

The YouTube Trending Videos Analysis project demonstrates the practical application of data analytics using Python, SQL, and Streamlit.

Through data preprocessing, visualization, and database analysis, the project helps understand YouTube trending patterns, category performance, video popularity, and audience engagement.

The interactive dashboard provides an easy way to explore the dataset and understand the results.

---

**Sai University | School of Computational and Data Sciences (SCDS) | Second Year**