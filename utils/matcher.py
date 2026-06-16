import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load model once when this module is imported
print("[matcher] Loading sentence-transformer model...")
MODEL = SentenceTransformer('all-MiniLM-L6-v2')
print("[matcher] Model ready!")


def get_similarity_score(resume_text: str, job_text: str) -> float:
    """
    Encode both texts and return cosine similarity as a percentage (0–100).
    """
    embeddings = MODEL.encode([resume_text, job_text])
    score = cosine_similarity([embeddings[0]], [embeddings[1]])[0][0]
    return round(float(score) * 100, 2)