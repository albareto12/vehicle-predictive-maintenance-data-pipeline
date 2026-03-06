import streamlit as st
import pandas as pd
from src.predictor import load_model, predict

st.title("Vehicle Predictive Maintenance Dashboard")

uploaded = st.file_uploader("Upload dataset")

if uploaded:

    df = pd.read_csv(uploaded)

    model = load_model()

    preds, probs = predict(model, df)

    df["prediction"] = preds
    df["probability"] = probs

    st.dataframe(df.head())

    st.line_chart(df["probability"])