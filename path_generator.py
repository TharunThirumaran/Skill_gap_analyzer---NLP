import os
import google.generativeai as genai

llm_model = genai.GenerativeModel('gemini-2.5-flash')

def generate_learning_path(missing_skills, target_role):
    if not missing_skills:
        return "No major skill gaps identified! You're fully aligned with this role."
        
    prompt = f"""
    You are an expert technical career coach and curriculum designer.
    A candidate wants to become a {target_role}, but they have the following skill gaps: {", ".join(missing_skills)}.
    
    Create a structured, personalized, week-by-week learning path to bridge these gaps. 
    Include:
    1. Recommended focus topics per week.
    2. Suggested free learning resources or documentation types.
    3. A hands-on project idea that integrates these missing skills.
    
    Format the output cleanly using Markdown.
    """
    response = llm_model.generate_content(prompt)
    return response.text