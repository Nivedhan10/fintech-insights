import streamlit as st
import pandas as pd
from sqlalchemy import text
from db import engine

st.title("📊 Fintech Insights Dashboard")

# Market Data
with engine.begin() as conn:
    df = pd.read_sql(text("SELECT * FROM market_data ORDER BY date DESC LIMIT 30"), conn)

st.subheader("Market Data (Last 30 records)")
st.dataframe(df)

st.subheader("Trends")
for coin in df["coin"].unique():
    coin_df = df[df["coin"] == coin].sort_values("date")
    st.line_chart(coin_df.set_index("date")["price_usd"], height=200)

# Recommendations
with engine.begin() as conn:
    recs = pd.read_sql(text("SELECT * FROM daily_recommendations ORDER BY date DESC LIMIT 1"), conn)

if not recs.empty:
    st.subheader("Latest LLM Recommendations")
    st.write(recs["summary"].iloc[0])
