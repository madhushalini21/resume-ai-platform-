def calculate_resume_score(skills, job_required_skills):
    if not skills or not job_required_skills:
        return 0, ["Add more relevant skills to your resume"]

    skills = set([s.lower() for s in skills])
    job_required_skills = set(job_required_skills)

    matched = skills & job_required_skills
    missing = job_required_skills - skills

    # ATS-style score
    score = int((len(matched) / len(job_required_skills)) * 100)

    tips = []

    if score < 50:
        tips.append("Add more job-specific technical skills.")
    if missing:
        tips.append("Consider learning: " + ", ".join(list(missing)[:3]))

    return score, tips
