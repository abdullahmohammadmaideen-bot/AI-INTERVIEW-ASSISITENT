import streamlit as st
from groq import Groq
st.set_page_config(page_title ="AI-INTERVIEW-ASSISITENT")
st.title("AI INTERVIEW ASSISTANT")
st.caption("created by Abdullah.M")
role = st.selectbox("job role", ["python developer", "java developer", "Data Analyst", "Full Stack Developer"])
