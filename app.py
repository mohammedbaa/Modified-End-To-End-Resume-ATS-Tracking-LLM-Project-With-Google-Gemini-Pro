import streamlit as st
import google.generativeai as genai
import os 
import PyPDF2 as pdf 
from dotenv import load_dotenv
load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def get_gemini_response(input):
    model=genai.GenerativeModel("gemini-2.5-flash")
    response=model.generate_content(input)
    return response.text


def input_pdf_text(uploded_file):
    reader = pdf.PdfReader(uploded_file)
    text = ""
    for i in range(len(reader.pages)):
        page = reader.pages[i]
        text += str(page.extract_text())
    return text


#prompt_templete
input_prompt="""
Hey Act like a skilled or very experience ATS(Application Tracking System)
with a deep understanding of tech field , software engineering ,data science , data analyst
and big data engineer  . your task is to evaluate the resume based on the given job description 
you must consider the job market is very competitive and you should provide 
best assistance for improving the resumes . Assign the percentage Matching based on Jd and 
the missing keywords with high accuracy 

resume:{text}
description:{jd}

I want the response in one single string having the structure 
{{"JD Match":"%","MissingKeywords:[]","Profile Summary":""}}
"""

## Streamlit app 
st.title("Smart Ats")
st.text("Improve your Resume ATS")
jd=st.text_area("Past the Job Description")

uploded_file=st.file_uploader("Uplode your Rusume",type="pdf",help="please Uploded The PDF")

submit=st.button("Submit")


if submit:
    if uploded_file is not None:
        text=input_pdf_text(uploded_file)
        response=get_gemini_response(input_prompt)
        st.subheader(response)
