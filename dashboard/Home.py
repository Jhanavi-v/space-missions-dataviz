import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Space Missions 1957–2024",
    page_icon="🚀",
    layout="wide"
)

HIGHLIGHT = "#E07B39"
GREY = "#B0B0B0"
DARK = "#1A1A2E"

st.markdown("""
<style>
    .stMetric { background: #F8F8F8; border-radius: 8px; padding: 12px; }
</style>
""", unsafe_allow_html=True)

DATA_URL = "https://raw.githubusercontent.com/Jhanavi-v/space-missions-dataviz/main/data/master_merged.csv"

@st.cache_data
def load_data():
    return pd.read_csv(DATA_URL)

df = load_data()

st.title("🚀 Space Missions 1957–2024")
st.markdown("### One dataset. 67 years. The complete story of humanity reaching for orbit.")
st.divider()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Launches", f"{len(df):,}")
col2.metric("Countries", df["country"].nunique())
col3.metric("Rockets", df["rocket"].nunique())
col4.metric("Overall Success Rate", f"{df['launch_success'].mean():.1%}")

st.divider()

st.markdown("""
**The story this dashboard tells:**
From Sputnik to the commercial era, space launch has transformed from a Cold War
arms race into a global, increasingly reliable, commercially-dominated industry.
This dashboard traces that transformation through 7,500 launches spanning 67 years,
merged from five linked datasets covering launches, rockets, organizations, and
launch sites.

**Use the pages in the sidebar to explore:**
- 📈 **Launch Trends** — How launch volume evolved by country and mission class
- 🌍 **Rockets & Reliability** — Which rockets and agencies perform best
- 💰 **Cost & Reuse** — How booster reusability changed the economics of space
""")