
import streamlit as st
from groq import Groq

# Page configuration
st.set_page_config(page_title="AI INTERVIEW ASSISTANT")

# Application title
st.title("AI INTERVIEW ASSISTANT")
st.caption("Created by Abdullah.M")

# Select job role
role = st.selectbox(
    "Select Job Role",
    [
        "Python Developer",
        "Java Developer",
        "Data Analyst",
        "Full Stack Developer"
    ]
)

# Connect Groq API
try:
    key = st.secrets["groq_api"]
    client = Groq(api_key=key)

except Exception as e:
    st.error(f"API configuration error: {e}")
    st.stop()

# Generate interview questions
if st.button("Generate Response"):

    prompt = f"""
    Generate 5 important technical interview questions
    for the job role: {role}.

    Include:
    1. Basic questions
    2. Intermediate questions
    3. Advanced questions

    Give a short and clear explanation for each question.
    """

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": "You are a technical interviewer with 10 years of experience."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7,
            max_tokens=1500
        )

        # Display generated response
        st.subheader("Generated Interview Questions")

        st.write(response.choices[0].message.content)

    except Exception as e:
        st.error(f"Error generating questions: {e}")
