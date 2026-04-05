"""
ShelfLife Dashboard - Demand Forecasting & Waste Prediction

TODO: Build the Streamlit dashboard below.
Streamlit docs: https://docs.streamlit.io

Key Streamlit functions you'll need:
- st.title(), st.header(), st.subheader()
- st.selectbox(), st.slider(), st.date_input()
- st.plotly_chart() for interactive charts
- st.dataframe() to show data tables
- st.metric() for KPI cards
- st.columns() for side-by-side layout
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="ShelfLife Dashboard", layout="wide")

st.title("ShelfLife - Demand Forecasting & Waste Prediction")
st.markdown("*Predict demand, reduce waste, optimize inventory*")

# --- Sidebar Filters ---
st.sidebar.header("Filters")
# TODO: Add filters for date range, product category, store location

# --- Load Data ---
# TODO: Load the sample data or generate synthetic data
# df = pd.read_csv("data/sample_data.csv")
st.info("Load your data in the section above to get started!")

# --- KPI Row ---
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Total Products", "0", help="Number of products being tracked")
with col2:
    st.metric("Waste Risk Items", "0", delta="-0", delta_color="inverse")
with col3:
    st.metric("Avg Shelf Life", "0 days")
with col4:
    st.metric("Forecast Accuracy", "0%")

st.divider()

# --- Demand Forecast Chart ---
st.header("Demand Forecast")
st.markdown("*TODO: Build a time series chart showing historical demand and future predictions*")
# Hint: Use plotly.graph_objects for a line chart with:
# - Historical data as a solid line
# - Forecast as a dashed line
# - Confidence interval as a shaded area

# --- Waste Risk Table ---
st.header("Waste Risk Alerts")
st.markdown("*TODO: Build a table showing items at risk of expiring*")
# Hint: Color-code rows by risk level (red = high, yellow = medium, green = low)

# --- Restock Recommendations ---
st.header("Restock Recommendations")
st.markdown("*TODO: Show items that need to be reordered based on forecast*")
