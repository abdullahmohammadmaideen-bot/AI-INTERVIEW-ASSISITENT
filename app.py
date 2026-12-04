
import streamlit as st
from groq import Groq

# --------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="AI INTERVIEW ASSISTANT",
    page_icon="🎯",
    layout="wide"
)

# --------------------------------
# 2. SIDEBAR - PROFILE
# --------------------------------

st.sidebar.title("👨‍💻 My Profile")

with st.sidebar.expander("Tab 1 - My Profile", expanded=True):

    st.write("**Name:** Abdullah M")
    st.write("**Year:** 3rd Year")
    st.write("**Department:** AI & DS")
    st.write("**College:** Sethu Institute of Technology")

    st.subheader("Self Introduction")

    st.write("""
    Hello! I am Abdullah M, a third-year
    Artificial Intelligence and Data Science student.

    I have knowledge of Python and C programming
    and I am currently learning Java.

    I am interested in Artificial Intelligence,
    Data Science and developing real-world applications.
    """)

with st.sidebar.expander("Tab 2 - Project Description"):

    st.subheader("AI Interview Assistant")

    st.write("""
    AI Interview Assistant is an AI-powered
    web application designed to help students
    prepare for technical interviews.

    Users can select their job role and difficulty
    level to generate customized interview questions.

    The application uses Groq API and different
    language models to generate interview questions.
    """)

# --------------------------------
# 3. MAIN PAGE
# --------------------------------

st.title("🎯 AI INTERVIEW ASSISTANT")

st.caption("Created by Abdullah.M")

st.write(
    "Prepare for your technical interviews "
    "with AI-generated questions."
)

# --------------------------------
# 4. SELECT JOB ROLE
# --------------------------------

role = st.selectbox(
    "Select Job Role",
    [
        "Python Developer",
        "Java Developer",
        "Data Analyst",
        "Full Stack Developer"
    ]
)

# --------------------------------
# 5. SELECT DIFFICULTY
# --------------------------------

difficulty = st.selectbox(
    "Select Difficulty",
    [
        "Beginner",
        "Intermediate",
        "Advanced"
    ]
)

# --------------------------------
# 6. SELECT AI MODEL
# --------------------------------

model_option = st.radio(
    "Select AI Model",
    [
        "OpenAI GPT-OSS 20B",
        "OpenAI GPT-OSS 120B",
        "Qwen 3.8 27B"
    ]
)

# Map the selected option to its Groq model ID
model_names = {
    "OpenAI GPT-OSS 20B": "openai/gpt-oss-20b",
    "OpenAI GPT-OSS 120B": "openai/gpt-oss-120b",
    "Qwen 3.8 27B": "qwen/qwen3.8-27b"
}

selected_model = model_names[model_option]

# --------------------------------
# 7. GROQ API CONNECTION
# --------------------------------

try:
    key = st.secrets["groq_api"]
    client = Groq(api_key=key)

except Exception as e:
    st.error(f"API configuration error: {e}")
    st.stop()

# --------------------------------
# 8. GENERATE INTERVIEW QUESTIONS
# --------------------------------

if st.button("Generate Questions", type="primary"):

    prompt = f"""
    Generate 5 technical interview questions
    for the following details:

    Job Role: {role}
    Difficulty Level: {difficulty}

    Instructions:

    1. Generate exactly 5 questions.
    2. Questions must match the selected difficulty.
    3. Include practical and technical questions.
    4. Give a clear answer for each question.
    5. Use simple and understandable English.
    6. Number all questions properly.
    """

    try:

        # Show loading spinner
        with st.spinner("Generating interview questions..."):

            response = client.chat.completions.create(
                model=selected_model,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are an experienced technical interviewer "
                            "with 10 years of experience."
                        )
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7,
                max_tokens=2000
            )

        # Display result
        st.success("Interview questions generated successfully!")

        st.subheader("Generated Interview Questions")

        st.write(response.choices[0].message.content)

        st.caption(f"Selected Model: {model_option}")

    except Exception as e:

        st.error(f"Error generating questions: {e}")
