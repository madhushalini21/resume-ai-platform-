from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

# Initialize database
db = SQLAlchemy()

# =========================
# User Model
# =========================
class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)

    # One user -> many resume analyses
    resumes = db.relationship(
        "ResumeHistory",
        backref="user",
        lazy=True
    )

# =========================
# Resume History Model
# =========================
class ResumeHistory(db.Model):
    __tablename__ = "resume_history"

    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(200))
    predicted_category = db.Column(db.String(100))
    confidence = db.Column(db.Integer)
    ats_score = db.Column(db.Integer)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Foreign key linking resume to user
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )
