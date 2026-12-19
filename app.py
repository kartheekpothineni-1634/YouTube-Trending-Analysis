
import os
import sqlite3
import math

import pandas as pd
import streamlit as st
import plotly.express as px

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="YouTube | Analytics Studio",
    page_icon="▶",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database", "youtube.db")

CORAL = "#ff5c5c"

# =====================================================
# 2. CUSTOM CSS
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

.stApp {
    background: #0b0d10;
    color: #f5f5f5;
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1500px;
    padding: 2rem 3rem 3rem;
}

[data-testid="stSidebar"] {
    background: #111419;
    border-right: 1px solid #292e36;
}

h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: white !important;
}

p, label {
    color: #aeb4bd;
}

.hero {
    background: linear-gradient(115deg, #1b2028, #2b191d);
    border: 1px solid #393039;
    border-radius: 22px;
    padding: 38px;
    margin-bottom: 30px;
}

.hero-label {
    color: #ff8585;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 3px;
}

.hero-title {
    color: white;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 44px;
    font-weight: 700;
    margin-top: 12px;
}

.hero-subtitle {
    color: #b6bbc4;
    font-size: 15px;
    margin-top: 8px;
}

.section-title {
    color: white;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 21px;
    font-weight: 700;
    margin: 22px 0 8px;
}

.kpi-card {
    background: linear-gradient(145deg, #1a1f26, #13171d);
    border: 1px solid #303640;
    border-radius: 17px;
    padding: 22px;
    min-height: 132px;
}

.kpi-card:hover {
    border-color: #ff5c5c;
}

.kpi-label {
    color: #9da5b1;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1px;
}

.kpi-value {
    color: white;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 29px;
    font-weight: 700;
    margin-top: 13px;
}

.kpi-icon {
    color: #ff7777;
    font-size: 20px;
    float: right;
}

.stButton > button {
    background: linear-gradient(110deg, #ff5c5c, #ff874d);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 700;
}

.stButton > button:hover {
    color: white;
    border: 1px solid #ff8585;
}

.stTextInput input,
.stSelectbox div[data-baseweb="select"] {
    background: #191e25 !important;
    color: white !important;
    border: 1px solid #343b45 !important;
    border-radius: 10px !important;
}

[data-testid="stDataFrame"] {
    border: 1px solid #303640;
    border-radius: 12px;
    overflow: hidden;
}

hr {
    border-color: #292e36;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# =====================================================
# 3. LOAD DATABASE
# =====================================================

@st.cache_data
def load_data():
    if not os.path.exists(DB_PATH):
        raise FileNotFoundError(
            "Database not found. Run database/database.py first."
        )

    connection = sqlite3.connect(DB_PATH)

    data = pd.read_sql_query(
        "SELECT * FROM youtube_videos",
        connection
    )

    connection.close()

    data["trending_date"] = pd.to_datetime(
        data["trending_date"],
        errors="coerce"
    )

    for column in ["views", "likes", "dislikes", "comment_count"]:
        data[column] = pd.to_numeric(
            data[column], errors="coerce"
        ).fillna(0)

    return data


try:
    df = load_data()
except Exception as error:
    st.error(f"Database loading failed: {error}")
    st.stop()

# =====================================================
# 4. HELPER FUNCTIONS
# =====================================================

def format_number(number):
    number = float(number)

    if number >= 1_000_000_000:
        return f"{number / 1_000_000_000:.2f}B"
    elif number >= 1_000_000:
        return f"{number / 1_000_000:.2f}M"
    elif number >= 1_000:
        return f"{number / 1_000:.1f}K"

    return f"{number:,.0f}"


def kpi_card(label, value, icon):
    # HTML is deliberately kept unindented to avoid Markdown code blocks.
    html = f"""<div class="kpi-card"><span class="kpi-icon">{icon}</span><div class="kpi-label">{label}</div><div class="kpi-value">{value}</div></div>"""
    st.markdown(html, unsafe_allow_html=True)


def style_chart(fig, height=360):
    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#b8bec8", family="DM Sans"),
        margin=dict(l=15, r=15, t=35, b=15),
        xaxis=dict(
            gridcolor="#292e36",
            zerolinecolor="#292e36"
        ),
        yaxis=dict(
            gridcolor="#292e36",
            zerolinecolor="#292e36"
        )
    )
    return fig


def unique_video_data(data):
    return (
        data.sort_values("views", ascending=False)
        .drop_duplicates(subset=["video_id"])
    )


# =====================================================
# 5. SIDEBAR
# =====================================================

st.sidebar.markdown(
    """<div style="padding:15px 0 20px;"><div style="font-size:27px;font-weight:800;color:white;"><span style="color:#ff5c5c;">▶</span> YOUTUBE</div><div style="font-size:10px;letter-spacing:3px;color:#ff8585;">ANALYTICS STUDIO</div></div>""",
    unsafe_allow_html=True
)

st.sidebar.divider()

page = st.sidebar.radio(
    "WORKSPACE",
    [
        "Dashboard",
        "Category Insights",
        "Video Explorer",
        "Channel Analytics"
    ]
)

st.sidebar.divider()
st.sidebar.markdown("### FILTERS")

categories = ["All Categories"] + sorted(
    df["category_name"].dropna().unique().tolist()
)

selected_category = st.sidebar.selectbox(
    "Select Category",
    categories,
    index=0
)

filtered = df.copy()

if selected_category != "All Categories":
    filtered = filtered[
        filtered["category_name"] == selected_category
    ].copy()

st.sidebar.caption(
    f"{len(filtered):,} trending records available"
)

st.sidebar.divider()

st.sidebar.markdown(
    """<div style="color:#858d99;font-size:11px;line-height:2;"><b style="color:#eeeeee;">PROJECT INFORMATION</b><br>YouTube Trending Analysis<br>Python • SQLite • Plotly • Streamlit<br>Data Analytics Project</div>""",
    unsafe_allow_html=True
)

# =====================================================
# 6. MAIN HERO - FIXED HTML RENDERING
# =====================================================

hero_html = """
<div class="hero">
<div class="hero-label">YOUTUBE DATA INTELLIGENCE / 2026</div>
<div class="hero-title">Analytics <span style="color:#ff6868;">Studio.</span></div>
<div class="hero-subtitle">Explore trending videos, discover audience behaviour and uncover the patterns behind video popularity.</div>
</div>
"""

st.markdown(hero_html, unsafe_allow_html=True)

# =====================================================
# 7. DASHBOARD
# =====================================================

if page == "Dashboard":

    st.markdown(
        '<div class="section-title">01 / Performance Overview</div>',
        unsafe_allow_html=True
    )

    unique_data = unique_video_data(filtered)

    unique_videos = unique_data["video_id"].nunique()
    total_views = unique_data["views"].sum()
    total_likes = unique_data["likes"].sum()
    total_channels = unique_data["channel_title"].nunique()

    a, b, c, d = st.columns(4)

    with a:
        kpi_card("UNIQUE VIDEOS", format_number(unique_videos), "▶")

    with b:
        kpi_card("TOTAL VIEWS", format_number(total_views), "◉")

    with c:
        kpi_card("TOTAL LIKES", format_number(total_likes), "♥")

    with d:
        kpi_card("CHANNELS", format_number(total_channels), "▣")

    st.markdown("---")

    left, right = st.columns(2)

    # CATEGORY PERFORMANCE

    with left:
        st.markdown(
            '<div class="section-title">02 / Category Performance</div>',
            unsafe_allow_html=True
        )

        category_data = (
            unique_data.groupby("category_name")["views"]
            .mean()
            .sort_values(ascending=False)
            .head(10)
            .reset_index()
        )

        fig = px.bar(
            category_data,
            x="views",
            y="category_name",
            orientation="h",
            color="views",
            color_continuous_scale=[
                "#4a2429", "#ff5c5c", "#ffae70"
            ],
            labels={
                "views": "Average Views",
                "category_name": "Category"
            }
        )

        fig.update_layout(
            yaxis={"categoryorder": "total ascending"},
            coloraxis_showscale=False
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    # VIEWS DISTRIBUTION

    with right:
        st.markdown(
            '<div class="section-title">03 / Views Distribution</div>',
            unsafe_allow_html=True
        )

        positive_views = unique_data[
            unique_data["views"] > 0
        ].copy()

        positive_views["log_views"] = positive_views[
            "views"
        ].apply(math.log10)

        fig = px.histogram(
            positive_views,
            x="log_views",
            nbins=30,
            color_discrete_sequence=[CORAL],
            labels={
                "log_views": "Log10 of Views",
                "count": "Number of Videos"
            }
        )

        fig.update_layout(bargap=0.08)

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    st.markdown("---")

    left, right = st.columns(2)

    # AUDIENCE ENGAGEMENT

    with left:
        st.markdown(
            '<div class="section-title">04 / Audience Engagement</div>',
            unsafe_allow_html=True
        )

        if len(unique_data) > 0:
            sample = unique_data.sample(
                min(1500, len(unique_data)),
                random_state=42
            )

            fig = px.scatter(
                sample,
                x="views",
                y="likes",
                color="category_name",
                opacity=0.65,
                labels={
                    "views": "Video Views",
                    "likes": "Video Likes",
                    "category_name": "Category"
                }
            )

            fig.update_traces(marker=dict(size=6))

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )
        else:
            st.info("No video records available.")

    # TRENDING ACTIVITY

    with right:
        st.markdown(
            '<div class="section-title">05 / Trending Activity</div>',
            unsafe_allow_html=True
        )

        trend = (
            filtered.groupby("trending_date")
            .size()
            .reset_index(name="records")
            .dropna()
        )

        fig = px.area(
            trend,
            x="trending_date",
            y="records",
            color_discrete_sequence=[CORAL]
        )

        fig.update_traces(
            fill="tozeroy",
            fillcolor="rgba(255,92,92,0.15)",
            line=dict(width=3)
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    st.markdown("---")

    # TOP 10 VIDEOS

    st.markdown(
        '<div class="section-title">06 / Top 10 Trending Videos</div>',
        unsafe_allow_html=True
    )

    top_videos = (
        unique_data.sort_values("views", ascending=False)
        [[
            "title",
            "channel_title",
            "category_name",
            "views",
            "likes"
        ]]
        .head(10)
        .reset_index(drop=True)
    )

    top_videos.insert(
        0,
        "Rank",
        [f"#{i}" for i in range(1, len(top_videos) + 1)]
    )

    st.dataframe(
        top_videos,
        use_container_width=True,
        hide_index=True
    )

# =====================================================
# 8. CATEGORY INSIGHTS
# =====================================================

elif page == "Category Insights":

    st.markdown(
        '<div class="section-title">01 / Category Intelligence</div>',
        unsafe_allow_html=True
    )

    unique_data = unique_video_data(filtered)

    category_data = (
        unique_data.groupby("category_name")
        .agg(
            Videos=("video_id", "nunique"),
            Average_Views=("views", "mean"),
            Average_Likes=("likes", "mean"),
            Average_Comments=("comment_count", "mean")
        )
        .reset_index()
    )

    left, right = st.columns(2)

    with left:
        fig = px.pie(
            category_data,
            names="category_name",
            values="Videos",
            hole=0.62,
            color_discrete_sequence=[
                "#ff5c5c", "#ff9b54", "#e9c46a",
                "#7a9e9f", "#8c7aa9", "#e07a5f"
            ]
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    with right:
        fig = px.bar(
            category_data.sort_values(
                "Average_Likes",
                ascending=True
            ),
            x="Average_Likes",
            y="category_name",
            orientation="h",
            color="Average_Likes",
            color_continuous_scale=[
                "#4a2429", "#ff5c5c", "#ffae70"
            ]
        )

        fig.update_layout(coloraxis_showscale=False)

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    st.markdown("### Category Performance Table")

    st.dataframe(
        category_data,
        use_container_width=True,
        hide_index=True
    )

# =====================================================
# 9. VIDEO EXPLORER
# =====================================================

elif page == "Video Explorer":

    st.markdown(
        '<div class="section-title">01 / Discover Trending Videos</div>',
        unsafe_allow_html=True
    )

    search = st.text_input(
        "Search video or channel",
        placeholder="Enter video title or channel name..."
    )

    videos = filtered.copy()

    if search:
        videos = videos[
            videos["title"].str.contains(
                search, case=False, na=False
            )
            |
            videos["channel_title"].str.contains(
                search, case=False, na=False
            )
        ]

    sort_option = st.selectbox(
        "Sort videos by",
        ["Most Views", "Most Likes", "Most Comments"]
    )

    sort_column = {
        "Most Views": "views",
        "Most Likes": "likes",
        "Most Comments": "comment_count"
    }[sort_option]

    videos = (
        videos.sort_values(sort_column, ascending=False)
        .drop_duplicates(subset=["video_id"])
    )

    st.markdown(f"### {len(videos):,} unique videos found")

    display_columns = [
        "title",
        "channel_title",
        "category_name",
        "views",
        "likes",
        "comment_count"
    ]

    st.dataframe(
        videos[display_columns].head(200),
        use_container_width=True,
        hide_index=True
    )

    csv = videos.to_csv(index=False).encode("utf-8")

    st.download_button(
        "↓ Download CSV Report",
        data=csv,
        file_name="youtube_trending_report.csv",
        mime="text/csv"
    )

# =====================================================
# 10. CHANNEL ANALYTICS
# =====================================================

elif page == "Channel Analytics":

    st.markdown(
        '<div class="section-title">01 / Channel Intelligence</div>',
        unsafe_allow_html=True
    )

    unique_data = unique_video_data(filtered)

    channel_data = (
        unique_data.groupby("channel_title")
        .agg(
            Total_Views=("views", "sum"),
            Total_Likes=("likes", "sum"),
            Videos=("video_id", "nunique")
        )
        .sort_values("Total_Views", ascending=False)
        .head(15)
        .reset_index()
    )

    fig = px.bar(
        channel_data.sort_values(
            "Total_Views",
            ascending=True
        ),
        x="Total_Views",
        y="channel_title",
        orientation="h",
        color="Total_Views",
        color_continuous_scale=[
            "#4a2429", "#ff5c5c", "#ffae70"
        ],
        labels={
            "Total_Views": "Total Views",
            "channel_title": "Channel"
        }
    )

    fig.update_layout(coloraxis_showscale=False)

    st.plotly_chart(
        style_chart(fig, 500),
        use_container_width=True
    )

    st.markdown("### Top Performing Channels")

    st.dataframe(
        channel_data,
        use_container_width=True,
        hide_index=True
    )

# =====================================================
# 11. FOOTER
# =====================================================

st.markdown("---")

st.markdown(
    """<div style="text-align:center;padding:25px;color:#858d99;font-size:12px;"><span style="color:#ff7777;font-weight:800;letter-spacing:2px;">YOUTUBE ANALYTICS STUDIO</span><br><br>Built with Python • SQLite • Streamlit • Plotly<br>YouTube Trending Videos Analysis</div>""",
    unsafe_allow_html=True
)
