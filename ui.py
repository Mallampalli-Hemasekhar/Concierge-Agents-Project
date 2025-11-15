import streamlit as st
from agent import agent_respond

st.title("Concierge AI Agent")
user_input = st.text_input("Ask your assistant:", "Schedule a meeting with John tomorrow at 2pm.")
if st.button("Send"):
    response = agent_respond(user_input)
    st.write(response)
