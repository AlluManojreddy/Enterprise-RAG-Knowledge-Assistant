# Import Streamlit
import streamlit as st

# Import requests
import requests

# App title
st.title("Enterprise Knowledge Assistant")

# Input box
query = st.text_input(
    "Ask your question"
)

# Submit button
if st.button("Submit"):

    # Call FastAPI endpoint
    response = requests.get(
        f"http://localhost:8000/ask?query={query}"
    )

    # Show response
    st.write(
        response.json()
    )