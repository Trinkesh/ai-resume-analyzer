import os 

from click import prompt
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key = os.getenv("GROK_API_KEY"),
    base_url  = "https://api.x.ai/v1"
)

def analyze_resume(resume_text):
    prompt  = f"""
    you are expert resume reviewer.
    Analyze the resume. 

    return:

    1. professional summary 
    2. skills found 
    3. strenghts 
    4. weaknesses 
    5. ATS score out of 100 
    6. missing skills 
    7. Improvment suggestions
    8. 5 interview questions

    Resume:

    {resume_text}
    """

    response = client.chat.completions.create(
        model = "gpt-4o",
        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ]
    )
    return response.choices[0].message.content

