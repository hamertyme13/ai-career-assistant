from ai_analyzer import client

def generate_cover_letter(
    resume_text,
    job_description
):

    prompt = f"""
Write a professional cover letter.

Resume:
{resume_text}

Job Description:
{job_description}
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content
    


