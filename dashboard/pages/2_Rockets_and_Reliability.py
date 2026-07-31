import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Rockets & Reliability", page_icon="🛰️", layout="wide")

HIGHLIGHT = "#E07B39"
GREY      = "#B0B0B0"
DARK      = "#1A1A2E"

DATA_URL = "https://raw.githubusercontent.com/Jhanavi-v/space-missions-dataviz/main/data/master_merged.csv"

@st.cache_data
def load_data():
    return pd.read_csv(DATA_URL)

df = load_data()

st.title("🛰️ Rockets & Reliability")
st.markdown("Which rockets, agencies, and launch sites deliver the most reliable missions.")
st.divider()

with st.sidebar:
    st.header("Filters")
    min_launches = st.slider("Minimum launches to include", 5, 100, 30)

# --- Chart 1: Top rockets by success rate ---
top_rockets = df["rocket"].value_counts()
top_rockets = top_rockets[top_rockets >= min_launches].head(15).index
q3 = (df[df["rocket"].isin(top_rockets)]
      .groupby("rocket")["launch_success"].mean()
      .reset_index().sort_values("launch_success"))
q3["color"] = GREY
q3.loc[q3.index[-3:], "color"] = HIGHLIGHT

fig1 = go.Figure(go.Bar(
    x=q3["launch_success"], y=q3["rocket"], orientation="h",
    marker_color=q3["color"],
    text=q3["launch_success"].apply(lambda x: f"{x:.0%}"), textposition="outside"
))
fig1.update_layout(
    title=f"Rocket Reliability (rockets with {min_launches}+ launches)", title_x=0.0,
    xaxis=dict(tickformat=".0%", range=[0, 1.15], showgrid=False),
    yaxis=dict(showgrid=False),
    paper_bgcolor="white", plot_bgcolor="white",
    font=dict(family="Arial, sans-serif", color=DARK),
    margin=dict(t=80, l=140, r=60, b=60)
)
st.plotly_chart(fig1, use_container_width=True)

# --- Chart 2: Launch sites - volume vs reliability ---
st.subheader("Launch Site Reliability vs Volume")
q8 = (df.groupby("launch_site")
      .agg(total=("launch_success", "count"), success_rate=("launch_success", "mean"))
      .reset_index().query(f"total >= {min_launches}"))

fig2 = px.scatter(q8, x="total", y="success_rate", hover_name="launch_site",
                   color="success_rate", color_continuous_scale=[GREY, HIGHLIGHT],
                   labels={"total": "Total Launches", "success_rate": "Success Rate"})
fig2.update_layout(
    title="High-Volume Launch Sites Aren't Always the Most Reliable", title_x=0.0,
    yaxis=dict(tickformat=".0%", gridcolor="#EFEFEF"),
    xaxis=dict(showgrid=False),
    paper_bgcolor="white", plot_bgcolor="white",
    font=dict(family="Arial, sans-serif", color=DARK)
)
st.plotly_chart(fig2, use_container_width=True)

st.info(
    "📌 **Key insight:** Reliability doesn't scale automatically with launch volume — "
    "some lower-volume sites post stronger track records than the busiest ones."
)