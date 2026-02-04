from flask import Flask, render_template, request, redirect, url_for
from flask_login import LoginManager, login_required, current_user
import PyPDF2

from models import db, User, ResumeHistory
from auth import auth

from preprocess import extract_skills
from job_matcher import recommend_jobs
from resume_score import calculate_resume_score
from rag_explainer import generate_explanation

# -------------------------
# Flask App Configuration
# -------------------------
app = Flask(__name__)
app.config["SECRET_KEY"] = "supersecretkey"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# -------------------------
# Extensions
# -------------------------
db.init_app(app)

login_manager = LoginManager()
login_manager.login_view = "auth.login"
login_manager.init_app(app)

app.register_blueprint(auth)

# -------------------------
# Login Loader
# -------------------------
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# -------------------------
# Create DB Tables
# -------------------------
with app.app_context():
    db.create_all()

# -------------------------
# Utility: Read PDF
# -------------------------
def read_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text()
    return text

# -------------------------
# Dashboard (Main Page)
# -------------------------
@app.route("/", methods=["GET", "POST"])
@login_required
def index():
    if request.method == "POST":
        resume = request.files.get("resume")

        if not resume:
            return render_template("index.html", error="Please upload a resume")

        text = read_pdf(resume)
        skills = extract_skills(text)

        category, confidence, jobs, job_required_skills = recommend_jobs(skills)

        score, tips = calculate_resume_score(skills, job_required_skills)

        explanation = generate_explanation(
            skills,
            category,
            job_required_skills
        )

        # -------------------------
        # Save to Resume History
        # -------------------------
        history = ResumeHistory(
            filename=resume.filename,
            predicted_category=category,
            confidence=confidence,
            ats_score=score,
            user_id=current_user.id
        )
        db.session.add(history)
        db.session.commit()

        return render_template(
            "result.html",
            skills=skills,
            category=category,
            confidence=confidence,
            jobs=jobs,
            score=score,
            tips=tips,
            explanation=explanation
        )

    return render_template("index.html")

# -------------------------
# Resume History Page
# -------------------------
@app.route("/history")
@login_required
def history():
    histories = ResumeHistory.query.filter_by(
        user_id=current_user.id
    ).order_by(ResumeHistory.created_at.desc()).all()

    return render_template("history.html", histories=histories)

# -------------------------
# Run App
# -------------------------
if __name__ == "__main__":
    app.run(debug=True)
