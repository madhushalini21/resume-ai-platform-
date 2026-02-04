import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def recommend_jobs(resume_skills):
    """
    Returns:
    category (str)
    confidence (int)
    jobs (list of dicts)
    job_required_skills (list of str)
    """

    # Load job dataset
    jobs_df = pd.read_csv("jobs.csv")

    # Convert resume skills list to text
    resume_text = " ".join(resume_skills).lower()

    # Prepare corpus for TF-IDF
    job_skill_texts = jobs_df["RequiredSkills"].astype(str).str.lower().tolist()
    corpus = [resume_text] + job_skill_texts

    # TF-IDF Vectorization
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(corpus)

    # Cosine similarity
    similarity_scores = cosine_similarity(
        vectors[0:1], vectors[1:]
    ).flatten()

    jobs_df["match_score"] = (similarity_scores * 100).astype(int)

    # Sort jobs by similarity
    ranked_jobs = jobs_df.sort_values(
        by="match_score", ascending=False
    )

    # Best matched job
    best_job = ranked_jobs.iloc[0]
    category = best_job["JobTitle"]
    confidence = best_job["match_score"]

    # ✅ Correct skill parsing (CRITICAL FIX)
    job_required_skills = [
        skill.strip().lower()
        for skill in best_job["RequiredSkills"].split(",")
    ]

    # Prepare job recommendations list
    jobs = []
    for _, row in ranked_jobs.iterrows():
        if row["match_score"] > 0:
            jobs.append({
                "job": row["JobTitle"],
                "score": row["match_score"]
            })

    return category, confidence, jobs, job_required_skills
