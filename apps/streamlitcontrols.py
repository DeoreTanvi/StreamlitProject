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

# st.header("Using progress bar and spinner")
# st.subheader("Progress Bar")
# st.text("Progress updates as you upload the file")
# st.markdown("**Bold** , *Italic*")

option = st.radio("Choose view", ["Show Chart", "Show Table"])
if option == "Show Chart":
    st.write("Here is the chart!")
else:
    st.write("Here is the table!")

with st.form("user_form"):
    username = st.text_input("Username")
    submitted = st.form_submit_button("Submit")

if submitted:
    st.success(f"Welcome, {username}!")