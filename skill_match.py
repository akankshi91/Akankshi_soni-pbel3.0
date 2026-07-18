def extract_skills(text, skill_list):
    """
    Extract skills found in the given text.
    """
    found_skills = []

    text = text.lower()

    for skill in skill_list:
        if skill.lower() in text:
            found_skills.append(skill)

    return found_skills


def compare_skills(resume_skills, job_skills):
    """
    Compare resume skills with required job skills.
    """

    matched = []
    missing = []

    for skill in job_skills:
        if skill in resume_skills:
            matched.append(skill)
        else:
            missing.append(skill)

    return matched, missing