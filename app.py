import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from modules.preprocessing import load_and_clean
from modules.analysis import analyze_fitness
from modules.insights import generate_insights

st.set_page_config(page_title="Smart Fitness Analytics", layout="wide")

st.title("🏋️ Smart Fitness Analytics System")

FILE = "data/fitness.csv"

df = load_and_clean(FILE)

st.subheader("📊 Fitness Data Preview")
st.dataframe(df)

stats = analyze_fitness(df)

st.subheader("📈 Analysis Summary")
for k, v in stats.items():
    st.write(f"**{k.replace('_',' ').title()}** : {v}")

st.subheader("🧠 Insights")
for i in generate_insights(stats):
    st.success(i)

st.subheader("📉 Visualizations")
fig, ax = plt.subplots()
ax.plot(df["date"], df["weight"], marker='o')
ax.set_title("Weight Trend")
ax.set_xlabel("Date")
ax.set_ylabel("Weight (kg)")
st.pyplot(fig)
