import streamlit as st
import joblib

model = joblib.load("fake_news_model.pkl")

st.title("Fake News Detector")

news = st.text_area("Enter the news:")

if st.button("Check"):
    if news.strip():
        pred = model.predict([news])[0]
        st.write("Fake ❌" if pred == 1 else "True ✅")
