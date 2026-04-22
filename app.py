import os
from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

app = FastAPI()

class Lead(BaseModel):
    company: str
    description: str

@app.post("/score-lead")
def score_lead(lead: Lead):
    prompt = f"""
Analyze the business lead.

Company: {lead.company}
Description: {lead.description}

Return JSON:
- score (0-100)
- category (high-value, medium, low)
- reason
- outreach_message
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
    )

    return {"result": response.choices[0].message.content}
