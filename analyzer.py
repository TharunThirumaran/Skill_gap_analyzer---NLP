import os
from dotenv import load_dotenv
import google.generativeai as genai
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import json

# Load environment variables from .env file
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
llm_model = genai.GenerativeModel('gemini-2.5-flash')
# Load lightweight sentence transformer model for semantic matching
embed_model = SentenceTransformer('all-MiniLM-L6-v2')

def extract_skills_with_llm(text_content, context_type="resume"):
    prompt = f"""
    Analyze the following {context_type} text and extract a clean, distinct list of technical skills, tools, programming languages, and frameworks.
    Return ONLY a valid JSON object with a single key "skills" containing a list of strings. No markdown formatting, just raw JSON.
    
    Text:
    {text_content}
    """
    response = llm_model.generate_content(prompt)
    clean_text = response.text.replace("```json", "").replace("```", "").strip()
    try:
        return json.loads(clean_text).get("skills", [])
    except:
        return []

def find_skill_gaps(resume_skills, jd_skills, threshold=0.75):
    if not resume_skills or not jd_skills:
        return jd_skills, []
        
    resume_embeddings = embed_model.encode(resume_skills)
    jd_embeddings = embed_model.encode(jd_skills)
    
    matched_skills = set()
    missing_skills = set()
    
    # Compute similarity matrix
    similarity_matrix = cosine_similarity(jd_embeddings, resume_embeddings)
    
    for i, jd_skill in enumerate(jd_skills):
        max_sim = max(similarity_matrix[i]) if len(similarity_matrix[i]) > 0 else 0
        if max_sim >= threshold:
            matched_skills.add(jd_skill)
        else:
            missing_skills.add(jd_skill)
            
    return list(matched_skills), list(missing_skills)