SKILLS = [
    "python",
    "java",
    "sql",
    "selenium",
    "docker",
    "kubernetes",
    "aws",
    "machine learning",
    "pytorch",
    "tensorflow",
    "git",
    "rest api"
]

def extract_skills(text):
    """
    Extracts skills from the given text based on the predefined SKILLS list.

    Args:
        text (str): The input text from which to extract skills.

    Returns:
        list: A list of skills found in the input text.
    """

    text = text.lower()  # Convert the input text to lowercase for case-insensitive matching
    found_skills = []
    for skill in SKILLS:
        if skill.lower() in text:
            found_skills.append(skill)
    return found_skills

def compare_skills(resume_skills, job_skills):

    matched = []
    missing = []

    for skill in job_skills:
        if skill in resume_skills:
            matched.append(skill)
        else:
            missing.append(skill)

    score = (len(matched) / len(job_skills)) * 100 if job_skills else 0

    return matched, missing, score
    