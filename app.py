import streamlit as st
import pandas as pd
import joblib

from sklearn.metrics import classification_report, confusion_matrix
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="ML Assignment 2")

st.title("Machine Learning Classification App")

# Upload CSV
uploaded_file = st.file_uploader("Upload Test CSV", type="csv")

# Load results
results = pd.read_csv("model/results.csv")

st.subheader("Model Performance")
st.dataframe(results)

# Model selection
model_name = st.selectbox(
    "Select Model",
    results["Model"].unique()
)

st.write("Selected:", model_name)

# Show Metrics
row = results[results["Model"] == model_name]

st.metric("Accuracy", round(row["Accuracy"].values[0],3))
st.metric("AUC", round(row["AUC"].values[0],3))
st.metric("F1", round(row["F1"].values[0],3))

# If file uploaded
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.write("Uploaded Data", df.head())

    st.success("File uploaded successfully!")
