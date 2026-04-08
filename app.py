from flask import Flask, send_from_directory, jsonify, request
import os
import database
import ai_agent

app = Flask(__name__, static_folder='frontend', static_url_path='/')

@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/<path:path>')
def serve_file(path):
    return send_from_directory(app.static_folder, path)

# --- API Endpoints ---

@app.route('/api/profile', methods=['POST'])
def save_profile():
    data = request.json
    # In a real app we'd map to a user_id via auth
    user_id = 1 
    database.save_user_target(user_id, data.get('targetRole', ''))
    database.save_self_skills(user_id, data.get('currentSkills', []))
    return jsonify({"status": "success", "message": "Profile updated."})

@app.route('/api/assessment', methods=['POST'])
def submit_assessment():
    data = request.json
    # MOCK Scoring logic
    score = 80 if data.get('answer') == 'B' else 30
    level = 'Intermediate' if score >= 70 else 'Beginner'
    
    database.save_assessment_score(1, "Python", score, level)
    return jsonify({"status": "success", "score": score, "level": level})

@app.route('/api/learning-path', methods=['GET'])
def get_learning_path():
    user_id = 1
    # Get current user gaps
    skills = database.get_user_skills(user_id)
    target = database.get_user_target(user_id)
    
    # Generate roadmap dynamically via Gemini
    roadmap = ai_agent.generate_roadmap(target, skills)
    return jsonify(roadmap)

@app.route('/api/learning-path/regenerate', methods=['POST'])
def regenerate_path():
    # Same logic but forcefully bypass cache or re-ping AI
    return get_learning_path()

if __name__ == '__main__':
    database.init_db()
    print("Starting AI Mentor backend on http://localhost:5000")
    app.run(host='0.0.0.0', port=5000, debug=True)
