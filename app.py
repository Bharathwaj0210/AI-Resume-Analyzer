import streamlit as st
import google.generativeai as genai
import os
import pdfplumber
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

st.set_page_config(
    page_title="AI Career Assistant",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)


def input_pdf_text(uploaded_file):
    """Extracts text from the uploaded PDF file."""
    text = ""
    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            text += page.extract_text()
    return text

def get_gemini_response(prompt, model_name='gemini-flash-latest'):
    """Generic function to call Gemini API."""
    model = genai.GenerativeModel(model_name)
    response = model.generate_content(prompt)
    return response.text

with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3135/3135715.png", width=100)
    st.title("AI Career Coach")
    st.markdown("### How to use:")
    st.markdown("1. **Upload your Resume** (PDF).")
    st.markdown("2. **Paste the Job Description** (Optional).")
    st.markdown("3. **Choose a Tool** from the tabs.")
    st.info("💡 Pro Tip: The more details you provide in the JD, the better the results.")

st.title("AI-Powered Career Assistant")
st.markdown("Optimize your resume, draft cover letters, and prep for interviews in seconds.")

st.markdown("### Step 1: Upload Your Documents")
col1, col2 = st.columns(2)

with col1:
    uploaded_file = st.file_uploader("Upload Resume (PDF)", type="pdf")

with col2:
    jd = st.text_area("Paste Job Description (Optional)", height=150, placeholder="Paste the full job description here...")

if uploaded_file is not None:
    resume_text = input_pdf_text(uploaded_file)
else:
    resume_text = None

st.markdown("---")

tab1, tab2, tab3 = st.tabs([" Resume Review", "Cover Letter", "Interview Prep"])


with tab1:
    st.header("Resume Analysis & ATS Score")
    
    if st.button("Analyze Resume", type="primary"):
        if resume_text:
            with st.spinner('Analyzing your profile against industry standards...'):
                try:
                    if jd.strip() == "":
                        job_context = "General Industry Standards for a Tech/Professional role"
                    else:
                        job_context = f"the specific Job Description provided: {jd}"

                    prompt = f"""
                    You are an experienced Technical Recruiter. Review the resume below against {job_context}.
                    
                    RESUME CONTENT:
                    {resume_text}

                    TASK:
                    Provide a constructive critique. Output must be strictly valid Markdown.
                    
                    Structure:
                    1. **ATS Compatibility Score**: (0-100)
                    2. **Strengths**: List 3 key strengths.
                    3. **Areas for Improvement**: List 3 weaknesses with specific advice.
                    4. **Professional Verdict**: A 2-sentence summary.
                    5. **Missing Keywords**: Critical skills missing from the resume relative to the JD.
                    """
                    
                    response = get_gemini_response(prompt)
                    
                    st.success("Analysis Complete!")
                    st.markdown(response)
                    
                    st.download_button(
                        label="Download Analysis",
                        data=response,
                        file_name="resume_analysis.md",
                        mime="text/markdown"
                    )
                except Exception as e:
                    st.error(f"Error: {e}")
        else:
            st.warning("Please upload a resume first.")


with tab2:
    st.header("Cover Letter Generator")
    st.markdown("Generate a personalized cover letter that connects your experience to the job requirements.")
    
    if st.button("Generate Cover Letter", type="primary"):
        if resume_text and jd.strip() != "":
            with st.spinner('Drafting your cover letter...'):
                try:
                    prompt = f"""
                    You are a professional resume writer.
                    RESUME: {resume_text}
                    JOB DESCRIPTION: {jd}
                    
                    TASK: Write a professional, engaging cover letter.
                    - Address the hiring manager.
                    - Highlight 2 specific achievements from the resume that match the JD.
                    - Keep it under 300 words.
                    - Tone: Professional and confident.
                    """
                    
                    response = get_gemini_response(prompt)
                    
                    st.subheader("Your Draft")
                    st.markdown(response)
                    
                    st.download_button(
                        label="Download Cover Letter",
                        data=response,
                        file_name="cover_letter.txt",
                        mime="text/plain"
                    )
                except Exception as e:
                    st.error(f"Error: {e}")
        else:
            st.warning("To generate a cover letter, you need BOTH a Resume and a Job Description.")


with tab3:
    st.header("Interview Preparation Bot")
    st.markdown("Get custom interview questions based on your specific projects and skills.")
    
    if st.button("Generate Interview Questions", type="primary"):
        if resume_text:
            with st.spinner('Generating interview questions...'):
                try:
                    context = jd if jd.strip() != "" else "General Technical Interview"
                    
                    prompt = f"""
                    You are a Technical Interviewer. 
                    Based on the candidate's resume and the job context: {context}
                    
                    RESUME: {resume_text}
                    
                    TASK: Generate 5 relevant interview questions.
                    - 2 Technical questions based on their specific projects.
                    - 2 Behavioral questions (STAR method).
                    - 1 Situational question.
                    
                    For each question, provide a brief "Expected Answer Key" (what a good candidate should mention).
                    """
                    
                    response = get_gemini_response(prompt)
                    st.markdown(response)
                    
                    st.download_button(
                        label="Download Questions",
                        data=response,
                        file_name="interview_prep.md",
                        mime="text/markdown"
                    )
                except Exception as e:
                    st.error(f"Error: {e}")
        else:
            st.warning("Please upload a resume first.")