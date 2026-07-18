from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def rank_candidates(job_description, resumes):
    """
    Compare each resume with the job description using
    TF-IDF and Cosine Similarity.
    """

    documents = [job_description] + list(resumes.values())

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(documents)

    job_vector = tfidf_matrix[0]
    resume_vectors = tfidf_matrix[1:]

    similarity_scores = cosine_similarity(job_vector, resume_vectors)[0]

    results = []

    for filename, score in zip(resumes.keys(), similarity_scores):
        results.append({
            "Candidate": filename,
            "Score": round(score * 100, 2)
        })

    results.sort(key=lambda x: x["Score"], reverse=True)

    return results