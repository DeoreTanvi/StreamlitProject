import streamlit as st
import pandas as pd

st.title("Hello, Streamlit !")
st.write(":rocket: This is your first streamlit app")
st.text("Lets get started")

# conditional logic with widgets
name = st.text_input("Enter your name:")
if st.button("Greet"):
    st.success(f"Hello, {name}!")

# file uploading and caching topic
upload_file = st.file_uploader("Upload a CSV", type="csv")

if upload_file is not None:
    df = pd.read_csv(upload_file)
    st.write(df)

st.header("Using progress bar and spinner")
st.subheader("Progress Bar")
st.text("Progress updates as you upload the file")
st.markdown("**Bold** , *Italic*")

option = st.radio("Choose view", ["Show Chart", "Show Table"])
if option == "Show Chart":
    st.write("Here is the chart!")
else:
    st.write("Here is the table!")

with st.form("login_form"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    submitted = st.form_submit_button("Login")

    if submitted:
        st.success(f"Welcome, {username}!")
