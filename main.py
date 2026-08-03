import streamlit as st
import pandas as pd

st.title("Student Marks Dashboard")

df = pd.read_csv("data.csv")


st.subheader("Student Marks")
st.dataframe(df)

#Display a bar chart
st.subheader("Marks Comparison")
st.bar_chart(df.set_index("Students"))
