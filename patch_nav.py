import os
import re

html_dir = 'frontend'
html_files = [f for f in os.listdir(html_dir) if f.endswith('.html')]

for f in html_files:
    if f in ['login.html', 'onboarding.html']:
        continue
    filepath = os.path.join(html_dir, f)
    with open(filepath, 'r', encoding='utf-8') as file:
        content = file.read()
        
    if '<div class="nav-links">' in content and 'courses.html' not in content:
        # We will dynamically replace right before the assessment tag 
        new_content = re.sub(
            r'(<a href="assessment\.html"[^>]*>Assessments</a>)', 
            r'<a href="courses.html">Courses</a>\n      \1', 
            content
        )
        with open(filepath, 'w', encoding='utf-8') as file:
            file.write(new_content)
            
print("Successfully patched navigation bars.")
