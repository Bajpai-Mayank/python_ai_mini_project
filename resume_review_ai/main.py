import streamlit as st
import pypdf
import io
import os
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAI

load_dotenv()

st.set_page_config(page_title="AI Resume Critiquer",page_icon="📃",layout="centered")

st.title("AI Resume Critiquer")
st.markdown("Upload your resume and get AI-powered feedbacke tailored to your needs!")

Google_API_KEY = os.getenv("GOOGLE_API_KEY") or os.getenv("OPEN_GOOGLE_KEY")

uploaded_file = st.file_uploader("upload the resume (PDF of TXT)",type=["pdf","txt"])
job_role = st.text_input("Enter the job role you're targetting (optinal)")

analyze = st.button("Analyze Resume")

def extract_text_from_pdf(pdf_file):
    pdf_reader = pypdf.PdfReader(pdf_file)
    text = ""
    for page in pdf_reader.pages:
        text+= page.extract_text()+"\n"
        return text

def extract_text_from_file(uploaded_file):
    if uploaded_file is None:
        return ""
    if uploaded_file.type == "application/pdf":
        return extract_text_from_pdf(io.BytesIO(uploaded_file.read()))
    return uploaded_file.read().decode("utf-8")

if analyze and uploaded_file:
    try:
        file_content = extract_text_from_pdf(uploaded_file)
        
        if not file_content or not file_content.strip():
            st.error("File does not any content ")
            st.stop()
            
        prompt = f"""Please analyze this resume and provide constructive feedback. 
        Focus on the following aspects:
        1. Content clarity and impact
        2. Skills presentation
        3. Experience descriptions
        4. Specific improvements for {job_role if job_role else 'general job applications'}
        
        Resume content:
        {file_content}
        
        Please provide your analysis in a clear, structured format with specific recommendations."""
        
        if not Google_API_KEY:
            st.error("Missing API key. Set GOOGLE_API_KEY in your environment or .env file.")
            st.stop()

        client = GoogleGenerativeAI(
            model="gemini-3.5-flash-lite",
            google_api_key=Google_API_KEY,
            max_output_tokens=1000,
        )
        response = client.invoke(
            "You are an expert resume reviewer with years of experience in HR and recruitment.\n\n"
            + prompt
        )
        st.markdown("### Analysis Results")
        st.markdown(response)
    except Exception as e:
        st.error(f"An error occured : {str(e)}")