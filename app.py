import streamlit as st
from groq import Groq
st.set_page_config(page_title ="AI-INTERVIEW-ASSISITENT")
st.title("AI INTERVIEW ASSISTANT")
st.caption("created by Abdullah.M")
role = st.selectbox("job role", ["python developer", "java developer", "Data Analyst", "Full Stack Developer"])
key = st.secerts("grok_api")
client = Groq(api_key = key)
prompt ="Generate 5 interview question for the role of " +role
if st.bottom("Generate response"):
  Response = Client.chat.completions.create(
     model = "openai/gpt-oss-safeguard-20b",
    messages=[ 
        { "role": "system",
         "content": "You are a 10 year exprienced Technical interviewer."
          },
         { "role": "user", 
          "content": prompt
           } 
    ],
     temperature =0.7 ,
     max_tokens = 1000
  )
