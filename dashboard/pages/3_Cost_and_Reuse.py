import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Cost & Reuse", page_icon="💰", layout="wide")

HIGHLIGHT = "#E07B39"
GREY      = "#B0B0B0"
DARK      = "#1A1A2E"

DATA_URL = "https://raw.githubusercontent.com/Jhanavi-v/space-missions-dataviz/main/data/master_merged.csv"

@st.cache_data
def load_data():
    return pd.read_csv(DATA_URL)

df = load_data()

st.title("💰 Cost & Reusability")
st.markdown("How booster reuse changed the economics of reaching orbit.")
st.divider()

with st.sidebar:
    st.header("Filters")
    year_range = st.slider("Year range", int(df["year"].min()), int(df["year"].max()),
                            (1990, int(df["year"].max())))

df_cost = df.dropna(subset=["cost_per_kg_usd"]).copy()
df_cost = df_cost[(df_cost["year"] >= year_range[0]) & (df_cost["year"] <= year_range[1])]

# --- Chart 1: Reused vs new booster cost ---
df_cost["reuse_label"] = df_cost["booster_reused"].map({1: "Reused Booster", 0: "New Booster"})

fig1 = px.box(df_cost, x="reuse_label", y="cost_per_kg_usd",
              color="reuse_label",
              color_discrete_map={"Reused Booster": HIGHLIGHT, "New Booster": GREY},
              labels={"cost_per_kg_usd": "Cost per kg (USD)", "reuse_label": ""})
fig1.update_layout(
    title="Reused Boosters Cut Launch Cost per kg Substantially", title_x=0.0,
    paper_bgcolor="white", plot_bgcolor="white",
    xaxis=dict(showgrid=False), yaxis=dict(gridcolor="#EFEFEF"),
    font=dict(family="Arial, sans-serif", color=DARK),
    showlegend=False
)
st.plotly_chart(fig1, use_container_width=True)

st.info(
    "📌 **Key insight:** Missions flying on reused boosters show meaningfully lower "
    "cost per kg to orbit than those on new hardware, reflecting the economics "
    "behind the rise of reusable launch systems."
)

# --- Chart 2: Payload mass by rocket era ---
st.subheader("Payload Capacity by Rocket Era")
q9 = (df.dropna(subset=["rocket_era"])
      .groupby(["year", "rocket_era"])["payload_mass_kg"].mean()
      .reset_index())
q9 = q9[(q9["year"] >= year_range[0]) & (q9["year"] <= year_range[1])]

fig2 = px.line(q9, x="year", y="payload_mass_kg", color="rocket_era",
               color_discrete_sequence=[GREY, "#2166AC", HIGHLIGHT],
               labels={"payload_mass_kg": "Avg Payload Mass (kg)", "year": ""})
fig2.update_traces(line_width=2.5)
fig2.update_layout(
    title="Modern Rockets Carry Far Heavier Average Payloads", title_x=0.0,
    paper_bgcolor="white", plot_bgcolor="white",
    xaxis=dict(showgrid=False), yaxis=dict(gridcolor="#EFEFEF"),
    font=dict(family="Arial, sans-serif", color=DARK)
)
st.plotly_chart(fig2, use_container_width=True)