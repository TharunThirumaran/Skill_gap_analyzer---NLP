import streamlit as st
import os
from dotenv import load_dotenv
from parser import extract_text_from_pdf
from analyzer import extract_skills_with_llm, find_skill_gaps
from path_generator import generate_learning_path

load_dotenv()

st.set_page_config(page_title="Skill Gap Analyzer & Learning Path Generator", layout="wide")

st.title("🎯 NLP-Based Skill Gap Analyzer & Learning Path Generator")
st.markdown("Upload your resume, paste a target Job Description, and get an automated semantic skill breakdown with a custom roadmap.")

col1, col2 = st.columns(2)

with col1:
    st.subheader("1. Candidate Details")
    uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
    target_role = st.text_input("Target Job Role (e.g., AI/ML Engineer, Full Stack Developer)")

with col2:
    st.subheader("2. Target Job Description")
    jd_text = st.text_area("Paste Job Description Here", height=150)

if st.button("Analyze Skill Gaps & Generate Roadmap", type="primary"):
    if not uploaded_file or not jd_text or not target_role:
        st.warning("Please upload a resume, enter a target role, and provide a job description.")
    else:
        with st.spinner("Extracting skills and performing semantic analysis..."):
            # Extract text from resume
            resume_text = extract_text_from_pdf(uploaded_file)
            
            # Extract skills using LLM
            resume_skills = extract_skills_with_llm(resume_text, context_type="resume")
            jd_skills = extract_skills_with_llm(jd_text, context_type="job description")
            
            # Find gaps
            matched, missing = find_skill_gaps(resume_skills, jd_skills)
            
        st.divider()
        
        # Display extracted metrics
        m1, m2 = st.columns(2)
        with m1:
            st.markdown("### 🟢 Matched Skills")
            st.write(matched if matched else "None found")
        with m2:
            st.markdown("### 🔴 Skill Gaps Identified")
            st.write(missing if missing else "None! Perfect fit.")
            
        st.divider()
        
        # Generate and display learning path
        if missing:
            with st.spinner("Synthesizing personalized learning path..."):
                roadmap = generate_learning_path(missing, target_role)
            st.markdown("### 📚 Your Personalized Learning Roadmap")
            st.markdown(roadmap)