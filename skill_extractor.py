import re

# List of common technical skills
SKILLS = [
    "python",
    "java",
    "c++",
    "sql",
    "mysql",
    "postgresql",
    "mongodb",
    "excel",
    "power bi",
    "tableau",
    "pandas",
    "numpy",
    "matplotlib",
    "seaborn",
    "scikit-learn",
    "tensorflow",
    "keras",
    "machine learning",
    "deep learning",
    "data analysis",
    "data visualization",
    "statistics",
    "aws",
    "azure",
    "git",
    "github",
    "html",
    "css",
    "javascript"
]


def extract_skills(text):
    """
    Extract skills found in a given text.
    """

    text = text.lower()

    found_skills = []

    for skill in SKILLS:
        pattern = r"\b" + re.escape(skill) + r"\b"

        if re.search(pattern, text):
            found_skills.append(skill.title())

    return sorted(list(set(found_skills)))