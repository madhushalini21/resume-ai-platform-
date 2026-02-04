def generate_explanation(resume_skills, job_title, job_required_skills):
    resume_skills = set([s.lower() for s in resume_skills])
    job_required_skills = set([s.lower() for s in job_required_skills])

    matched = resume_skills & job_required_skills
    missing = job_required_skills - resume_skills

    explanation = f"The job '{job_title}' is recommended because "

    if matched:
        explanation += (
            "your resume demonstrates strong skills in "
            + ", ".join(matched)
            + ", which closely match the job requirements. "
        )

    if missing:
        explanation += (
            "To further improve your chances, consider gaining experience in "
            + ", ".join(list(missing)[:3])
            + "."
        )

    return explanation
