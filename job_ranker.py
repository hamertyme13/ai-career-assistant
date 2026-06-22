from semantic_match import (calculate_similarity)

def rank_jobs(ersume_text,job_description):
    rankings = []

    for title, description in job_descriptions:

        score = calculate_similarity(resume_text, description)
        rankings.append((title, score, description))

    rankings.sort(key=lambda x: x[1], reverse=True)
    return rankings