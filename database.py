import sqlite3
import os

DB_FILE = 'database.db'

def get_db():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cursor = conn.cursor()
    
    # Users
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            target_role TEXT
        )
    ''')
    
    # User Skills
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_skills (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            skill_name TEXT,
            level TEXT,
            score INTEGER
        )
    ''')

    # Insert mock user if none exists
    cursor.execute('SELECT COUNT(*) as count FROM users')
    if cursor.fetchone()['count'] == 0:
        cursor.execute("INSERT INTO users (name, target_role) VALUES ('Alex Johnson', 'Data Analyst')")
        cursor.execute("INSERT INTO user_skills (user_id, skill_name, level) VALUES (1, 'Python', 'Intermediate')")
        
    conn.commit()
    conn.close()

def save_user_target(user_id, target_role):
    conn = get_db()
    conn.execute("UPDATE users SET target_role = ? WHERE id = ?", (target_role, user_id))
    conn.commit()
    conn.close()

def save_self_skills(user_id, skills_list):
    conn = get_db()
    # Mock clear and add
    conn.execute("DELETE FROM user_skills WHERE user_id = ?", (user_id,))
    for skill in skills_list:
        conn.execute("INSERT INTO user_skills (user_id, skill_name, level) VALUES (?, ?, ?)", (user_id, skill.strip(), 'Self-Declared'))
    conn.commit()
    conn.close()

def save_assessment_score(user_id, skill_name, score, level):
    conn = get_db()
    conn.execute("DELETE FROM user_skills WHERE user_id = ? AND skill_name = ?", (user_id, skill_name))
    conn.execute("INSERT INTO user_skills (user_id, skill_name, level, score) VALUES (?, ?, ?, ?)", (user_id, skill_name, level, score))
    conn.commit()
    conn.close()

def get_user_skills(user_id):
    conn = get_db()
    cursor = conn.execute("SELECT skill_name, level, score FROM user_skills WHERE user_id = ?", (user_id,))
    skills = [{"skill": row['skill_name'], "level": row['level'], "score": row['score']} for row in cursor]
    conn.close()
    return skills

def get_user_target(user_id):
    conn = get_db()
    cursor = conn.execute("SELECT target_role FROM users WHERE id = ?", (user_id,))
    row = cursor.fetchone()
    conn.close()
    return row['target_role'] if row else "Software Engineer"
