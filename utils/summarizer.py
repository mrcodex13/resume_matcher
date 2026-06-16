from utils.preprocessor import clean_text


def generate_summary(resume_text: str, job_text: str, score: float) -> str:
    """
    Generate a short human-readable summary for each resume result.
    """
    resume_words = set(resume_text.lower().split())
    job_words    = set(clean_text(job_text).split())

    matched   = resume_words & job_words
    total_kw  = len(job_words)
    match_pct = int((len(matched) / total_kw) * 100) if total_kw else 0

    if score >= 75:
        quality = "Strong match"
    elif score >= 50:
        quality = "Moderate match"
    else:
        quality = "Weak match"

    return f"{quality} — {match_pct}% keyword overlap with job description"