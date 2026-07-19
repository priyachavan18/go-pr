import streamlit as st

from components.theme import apply_theme
from components.hero import show_hero
from utils.loader import load_data
from components.kpi_cards import show_kpis


st.set_page_config(
    page_title="Ford GoBike Analytics",
    page_icon="🚴",
    layout="wide",
)

apply_theme()

df = load_data()

show_hero()

st.markdown(
    '<div class="section-title">Executive Overview</div>',
    unsafe_allow_html=True,
)

show_kpis(df)

st.markdown("<br>", unsafe_allow_html=True)

st.markdown(
    '<div class="section-title">Project Overview</div>',
    unsafe_allow_html=True,
)

st.write(
    """
This dashboard provides interactive analytics for the
Ford GoBike Bike Sharing Dataset.

Features include:

- Executive KPIs
- Rider Behaviour
- Station Analytics
- Time Analysis
- Route Analysis
- Maps
- Business Insights
"""
)