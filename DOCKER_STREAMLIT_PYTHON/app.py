import streamlit as st  # Import the Streamlit library as the alias `st`

st.set_page_config(page_title="Docker Streamlit Demo", layout="centered")  # Configure the page title and layout

st.title("Docker + Streamlit Demo")  # Display the main heading on the app page
st.write("This Streamlit app is running inside a Docker container.")  # Show descriptive text on the page

name = st.text_input("Enter your name")  # Create a text input box for the user to type their name
if name:
    st.success(f"Hello, {name}! Welcome to the Docker Streamlit example.")  # Display a success message when the user submits a name

if st.button("Show instructions"):
    st.info(
        "This app runs in Docker. Use `docker-compose up --build` in the `DOCKER_STREAMLIT_PYTHON` folder."
    )  # Show additional instructions when the button is clicked
