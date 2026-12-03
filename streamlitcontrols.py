import streamlit as st
import pandas as pd

st.title("hello, Streamlit !")
st.write(":rocket: This is your first streamlit app")
st.text("lets get started")

#conditional logic with widgets

name = st.text_input("Enter your name:")
if st.button("Greet"):
    st.write(f"Hello, {name}!")

#file uploading and caching topic

upload_file = st.file_uploader("upload a csv",type='csv')

if upload_file is not None:
    df = pd.read_csv(upload_file)
    st.write(df)

