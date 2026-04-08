import os
from google import genai

# Attempt to load API Key from environment (now hardcoded for dev)
API_KEY = os.environ.get("GEMINI_API_KEY") or "AIzaSyCISz6OlLw-C2q1ZuHARvFZZ98l9bo1gOQ"

def generate_roadmap(target_role, current_skills):
    # Mock Response generator to smoothly handle cases without an API Key
    if not API_KEY:
        return _mock_roadmap_generator(target_role, current_skills)

    client = genai.Client(api_key=API_KEY)
    
    prompt = f"""
    You are an expert AI Career Mentor. The user wants to become a {target_role}.
    Their current skills are: {current_skills}.
    
    Provide a personalized JSON learning roadmap outlining 3-4 modules they need to cover. 
    Format identically to this JSON output constraint:
    {{
        "analysis": "Brief string analyzing their gap",
        "modules": [
            {{ 
                "title": "Module Name", 
                "description": "Short description", 
                "status": "Completed|Active|Upcoming",
                "course_name": "Name of a real-world online course or tutorial",
                "course_link": "A real, clickable URL to the recommended resource (e.g., youtube, coursera, freecodecamp)"
            }}
        ]
    }}
    """
    
    try:
        response = client.models.generate_content(
            model='gemini-2.5-pro',
            contents=prompt,
        )
        import json
        text_resp = response.text
        # Strip markdown syntax if it wrapped it in ```json
        if "```json" in text_resp:
            text_resp = text_resp.split("```json")[1].split("```")[0]
        return json.loads(text_resp.strip())
    except Exception as e:
        print(f"Error calling Gemini API: {e}")
        return _mock_roadmap_generator(target_role, current_skills)

def _mock_roadmap_generator(target, skills):
    """Fallback if no API key is provided."""
    return {
        "analysis": f"AI Mock: Based on your skills to be a {target}, we found you have decent proficiency but need an advanced curriculum.",
        "modules": [
            {"title": "Module 1: Data Foundations", "description": "Intro to datasets.", "status": "Completed", "course_name": "Kaggle Intro to Data", "course_link": "https://www.kaggle.com/learn/intro-to-programming"},
            {"title": "Module 2: Advanced SQL", "description": "Dive deep into window functions.", "status": "Active", "course_name": "Mode Analytics SQL Tutorial", "course_link": "https://mode.com/sql-tutorial"},
            {"title": "Module 3: Tableau Dashboards", "description": "Industry standardization in visualization.", "status": "Upcoming", "course_name": "Tableau for Beginners", "course_link": "https://www.youtube.com/watch?v=7Jl-RwkzqQ4"}
        ]
    }
