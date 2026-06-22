from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_resume(resume_text, job_description):

    prompt = f"""
You are a senior technical recruiter.

Analyze the resume against the job description.

Resume:
{resume_text}

Job Description:
{job_description}

Return your response in markdown.

# Match Score

Give a score from 0-100.

# Strengths

List strengths relevant to the job.

# Missing Skills

List important missing skills.

# Resume Improvements

Suggest specific improvements.

# Interview Questions

Provide 5 likely interview questions.
"""
    try:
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
    except Exception as e:
        return f"Error analyzing resume: {str(e)}"