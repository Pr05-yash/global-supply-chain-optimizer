import streamlit as st
import pandas as pd
import plotly.express as px
from src.optimizer import run_logistics_optimization

st.set_page_config(page_title="MNC Supply Chain Suite", layout="wide")
st.title("Global Supply Chain Optimization Platform")
st.sidebar.header("Logistics Controls")

# Simulated Data for the Demo (Connect to your processor for real data)
regions = ['North America', 'Europe', 'APAC', 'LATAM']
demand = {'North America': 4500, 'Europe': 3200, 'APAC': 6100, 'LATAM': 1900}

# KPI Section
c1, c2, c3 = st.columns(3)
c1.metric("Predicted Total Demand", "15,700 Units", "+4%")
c2.metric("Supply Chain Efficiency", "92%", "In-Green")
c3.metric("Estimated Cost Savings", "$450k", "12%")
st.divider()

# Charts
fig = px.pie(names=list(demand.keys()), values=list(demand.values()), title="Demand Distribution by Region")
st.plotly_chart(fig, use_container_width=True)

# Optimization Button
if st.button("Generate Optimal Shipping Plan"):
    warehouses = ['Primary_Hub_US', 'Secondary_Hub_EU']
    results = run_logistics_optimization(warehouses, regions, demand)
    st.success("Mathematical Plan Generated!")
    st.table(pd.DataFrame(list(results.items()), columns=['Shipping Route', 'Volume (Units)']))


