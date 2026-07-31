import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Launch Trends", page_icon="📈", layout="wide")

HIGHLIGHT = "#E07B39"
GREY      = "#B0B0B0"
BLUE      = "#2166AC"
DARK      = "#1A1A2E"

DATA_URL = "https://raw.githubusercontent.com/Jhanavi-v/space-missions-dataviz/main/data/master_merged.csv"

@st.cache_data
def load_data():
    return pd.read_csv(DATA_URL)

df = load_data()

st.title("📈 Launch Trends Over Time")
st.markdown("How the pace and nature of space launches evolved across 67 years.")
st.divider()

with st.sidebar:
    st.header("Filters")
    year_range = st.slider("Year range", int(df["year"].min()), int(df["year"].max()),
                            (int(df["year"].min()), int(df["year"].max())))
    top_countries_all = df["country"].value_counts().head(8).index.tolist()
    countries = st.multiselect("Countries", options=top_countries_all,
                                default=top_countries_all[:3])

mask = (df["year"] >= year_range[0]) & (df["year"] <= year_range[1]) & (df["country"].isin(countries))
filtered = df[mask]

# --- Chart 1: Launches per year by country ---
q1 = filtered.groupby(["year", "country"]).size().reset_index(name="launches")
fig1 = px.line(q1, x="year", y="launches", color="country",
               labels={"launches": "Launches per Year", "year": ""})
fig1.update_traces(line_width=2.5)
fig1.update_layout(
    title="Launch Cadence by Country", title_x=0.0,
    paper_bgcolor="white", plot_bgcolor="white",
    font=dict(family="Arial, sans-serif", color=DARK),
    xaxis=dict(showgrid=False), yaxis=dict(gridcolor="#EFEFEF"),
    legend_title=""
)
st.plotly_chart(fig1, use_container_width=True)

st.info(
    "📌 **Key insight:** China's launch pace has climbed sharply since the 2010s, "
    "narrowing the historical gap with the US and Russia."
)

# --- Chart 2: Government vs Commercial ---
st.subheader("Government vs Commercial Mission Mix")
gov_types = ["Government Satellite", "Military", "Scientific Research", "Human Spaceflight"]
df_full = df.copy()
df_full["mission_class"] = df_full["mission_type"].apply(
    lambda x: "Government/Scientific" if x in gov_types else "Commercial"
)
q6 = (df_full[(df_full["year"] >= year_range[0]) & (df_full["year"] <= year_range[1])]
      .groupby(["year", "mission_class"]).size().reset_index(name="launches"))

fig2 = px.area(q6, x="year", y="launches", color="mission_class",
               color_discrete_map={"Government/Scientific": GREY, "Commercial": HIGHLIGHT},
               labels={"launches": "Launches", "year": ""})
fig2.update_layout(
    title="Commercial Missions Have Overtaken Government Launches Since the 2010s",
    title_x=0.0,
    paper_bgcolor="white", plot_bgcolor="white",
    xaxis=dict(showgrid=False), yaxis=dict(gridcolor="#EFEFEF"),
    font=dict(family="Arial, sans-serif", color=DARK)
)
st.plotly_chart(fig2, use_container_width=True)