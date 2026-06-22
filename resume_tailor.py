from ai_analyzer import client

def tailor_resume(resume_text, job_description):

    prompt = f"""
Rewrite this resume so it aligns more closely with this job.

Resume: {resume_text}

Job: {job_description}
"""
    
    response = (client.chat.completions.create(
        model="gpt-4.1-mini", messages=[
            {"role": "user",
             "content": prompt}

        ]
    ))
    return (
        response.choices[0].message.content
    )