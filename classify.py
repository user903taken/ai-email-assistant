from openai import OpenAI
import os


# Cheapest model
def classify_email(full_text):
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    prompt = f"""
Classify this email into one of these categories:
- Work
- Personal
- Bills
- School
- Spam
- Important
- Other


Also give a short explanation.


EMAIL CONTENT:
{full_text}
"""

    response = client.responses.create(
        model="gpt-5-nano",
        input=prompt
    )

    return response.output_text