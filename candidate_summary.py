def generate_summary(candidate, score, matched_skills, missing_skills):

    if score >= 70:
        recommendation = "✅ Highly Recommended for Interview"

    elif score >= 40:
        recommendation = "⭐ Moderately Suitable Candidate"

    else:
        recommendation = "❌ Low Match Candidate"


    summary = f"""
Candidate: {candidate}

Matching Score: {score}%

Matched Skills:
{matched_skills}

Missing Skills:
{missing_skills}

Recommendation:
{recommendation}
"""


    return summary