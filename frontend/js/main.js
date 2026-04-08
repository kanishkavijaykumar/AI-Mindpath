// AI Mentor Platform - Integrated Frontend Logic

document.addEventListener("DOMContentLoaded", () => {
    console.log("AI Mentor Frontend Initialized and ready to connect to Python Backend");
    
    // Animate cards
    const cards = document.querySelectorAll('.card');
    cards.forEach((card, index) => {
        card.style.opacity = '0';
        card.style.animation = `fadeIn 0.5s ease-out ${index * 0.1}s forwards`;
    });

    handleRegenerateClick();
    handleAssessmentSubmit();
    handleProfileSave();
});

// Profile page save handler
function handleProfileSave() {
    const saveBtn = document.querySelector('button.btn-primary:contains("Save & Update")');
    if (!saveBtn) return;

    saveBtn.addEventListener('click', async (e) => {
        e.preventDefault();
        saveBtn.innerText = "Saving...";
        
        try {
            const inputs = document.querySelectorAll('.form-input');
            const targetRole = inputs[0] ? inputs[0].value : ""; // Assuming first input is select
            const skillsStr = inputs[1] ? inputs[1].value : "";

            await fetch('/api/profile', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ 
                    targetRole: targetRole,
                    currentSkills: skillsStr.split(',').map(s => s.trim())
                })
            });
            alert("Profile metadata updated successfully!");
        } catch (error) {
            console.error(error);
            alert("Error saving profile");
        } finally {
            saveBtn.innerText = "Save & Update Learning Path";
        }
    });
}

// Assessment handler
function handleAssessmentSubmit() {
    const submitBtn = document.querySelector('button.btn-primary:contains("Submit & Next")');
    if (!submitBtn) return;
    
    submitBtn.addEventListener('click', async (e) => {
        e.preventDefault();
        submitBtn.innerText = "Grading...";
        
        // Find selected radio
        const selected = document.querySelector('input[type="radio"]:checked');
        const answer = selected ? selected.value : "";

        try {
            const res = await fetch('/api/assessment', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ answer })
            });
            const data = await res.json();
            alert(`Stored Assessment Score: ${data.score}% \nLevel: ${data.level}`);
            window.location.href = 'learning-path.html';
        } catch(err) {
            console.error(err);
            alert("Error submitting assessment");
        }
    });
}

// Path re-generator handler
function handleRegenerateClick() {
    const buttons = document.querySelectorAll('button');
    buttons.forEach(btn => {
        if(btn.innerText.includes("Regenerate")) {
            btn.addEventListener('click', async (e) => {
                e.preventDefault();
                const originalText = btn.innerText;
                btn.innerText = "Fetching LLM Analysis...";
                btn.disabled = true;
                
                try {
                    const res = await fetch('/api/learning-path/regenerate', { method: 'POST' });
                    const roadmap = await res.json();
                    
                    // Update the UI with AI text
                    renderRoadmap(roadmap);

                } catch(err) {
                    console.error("AI Fetch Error", err);
                    alert("Failed to analyze roadmap. Check network logs.");
                } finally {
                    btn.innerText = originalText;
                    btn.disabled = false;
                }
            });
        }
    })
}

function renderRoadmap(data) {
    const textEl = document.getElementById('ai-analysis-text');
    if (textEl) textEl.textContent = data.analysis;

    const roadmapContainer = document.getElementById('dynamic-roadmap');
    if (!roadmapContainer) return;

    // Clear old hardcoded HTML
    roadmapContainer.innerHTML = '';

    data.modules.forEach((mod, index) => {
        let dotClass = '';
        let badgeClass = '';
        let cardStyle = 'opacity: 0.8;';
        
        if (mod.status === 'Completed') {
            dotClass = 'completed';
            badgeClass = 'badge-advanced';
        } else if (mod.status === 'Active') {
            dotClass = 'active';
            badgeClass = 'badge-intermediate style="background: var(--accent-primary); color: white;"';
            cardStyle = 'border-color: var(--accent-primary); background: linear-gradient(145deg, rgba(255,255,255,0.03) 0%, rgba(179,136,255,0.05) 100%); transform: scale(1.02);';
        } else {
            badgeClass = 'badge-beginner';
            cardStyle = 'opacity: 0.5;';
        }

        // Conditionally render course link button if provided by AI
        let courseHtml = '';
        if (mod.course_link) {
            let actionBtn = '';
            if (mod.status === 'Active' || mod.status === 'Upcoming') {
                actionBtn = `<button class="btn btn-primary" style="padding: 0.4rem 1rem; font-size: 0.8rem;" onclick="markCourseComplete(this, '${mod.title}')">Mark Complete ✔️</button>`;
            }

            courseHtml = `
            <div style="background: var(--bg-primary); padding: 1rem; border-radius: var(--radius-sm); border: 1px solid var(--border-color); margin-top: 1rem;">
              <h4 style="margin-bottom: 1rem; color: var(--text-secondary);">Recommended Resource:</h4>
              <ul style="list-style-type: none; display: flex; flex-direction: column; gap: 0.8rem;">
                <li style="display: flex; justify-content: space-between; align-items: center; gap: 1rem;">
                  <span style="flex: 1;">🔗 ${mod.course_name || 'View Course'}</span>
                  <a href="${mod.course_link}" target="_blank" class="btn btn-secondary" style="padding: 0.4rem 1rem; font-size: 0.8rem; text-decoration: none;">Open</a>
                  ${actionBtn}
                </li>
              </ul>
            </div>`;
        }

        const stepHtml = `
        <div class="roadmap-step" style="animation: fadeIn 0.5s ease-out ${index * 0.2}s forwards; opacity: 0;">
            <div class="roadmap-dot ${dotClass}"></div>
            <div class="card" style="${cardStyle}">
              <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                <h3>${mod.title}</h3>
                <span class="badge ${badgeClass}">${mod.status}</span>
              </div>
              <p class="subtitle" style="font-size: 0.9rem;">${mod.description}</p>
              ${courseHtml}
            </div>
        </div>
        `;
        roadmapContainer.insertAdjacentHTML('beforeend', stepHtml);
    });
}

// Polyfill for query selector contains
Storage.prototype.contains = function() {}; 
const originalQuerySelectorAll = document.querySelectorAll;
document.querySelectorAll = function(selector) {
    if (selector.includes(':contains')) {
        const parts = selector.split(':contains("');
        const realSelector = parts[0];
        const textToFind = parts[1].slice(0, -2);
        const elements = originalQuerySelectorAll.call(document, realSelector);
        return Array.from(elements).filter(el => el.textContent.includes(textToFind));
    }
    return originalQuerySelectorAll.call(document, selector);
};
document.querySelector = function(selector) {
    const all = document.querySelectorAll(selector);
    return all.length ? all[0] : null;
};

// UI Course Completion Logic
window.markCourseComplete = function(btnElement, courseTitle) {
    // Visually transform the UI element to appear completed
    const stepContainer = btnElement.closest('.roadmap-step');
    const badge = stepContainer.querySelector('.badge');
    const dot = stepContainer.querySelector('.roadmap-dot');
    
    // Animate and mark green
    btnElement.style.display = 'none'; // hide the complete button
    
    badge.className = 'badge badge-advanced';
    badge.innerText = 'Completed';
    badge.style = ''; // remove inline styles if any
    
    dot.className = 'roadmap-dot completed';
    
    const card = stepContainer.querySelector('.card');
    card.style.borderColor = 'rgba(0, 230, 118, 0.4)';
    card.style.background = 'var(--glass-bg)';
    card.style.transform = 'scale(1)';
    card.style.opacity = '0.7';

    // Store in localStorage so progress.html instantly knows!
    let completed = JSON.parse(localStorage.getItem("completedCourses") || "[]");
    if(!completed.includes(courseTitle)) {
        completed.push(courseTitle);
        localStorage.setItem("completedCourses", JSON.stringify(completed));
    }

    alert(`🎉 Congratulations! You have successfully completed: ${courseTitle}\n\nCheck your 'Progress' tab to see this globally updated!`);
};
