# modules/generator.py
import os
import google.generativeai as genai
from typing import Optional

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

MODEL_NAME = "gemini-2.0-flash"  # adjust if you use another model

def build_prompt(job_text: str, tone: str, role_summary: str, price_suggestion: dict, extras: Optional[str] = None) -> str:
    """
    Construct a clear prompt for Gemini to produce a proposal.
    """
    price_line = f"Suggested bid: {price_suggestion['currency']} {price_suggestion['recommended']} (range {price_suggestion['low']}-{price_suggestion['high']})"
    prompt = f"""
You are an expert freelance proposal writer. Given a job post and some constraints, produce a concise, professional and persuasive proposal.

JOB POST:
{job_text}

ROLE SUMMARY / SKILLS (brief):
{role_summary}

TONE: {tone}

REQUIREMENTS: Prioritize relevant experience, approach, deliverables, timeline, and pricing. Keep it concise (approx. 200-350 words). Use short paragraphs and bullet points where helpful. Include:
- 1-line opening (personalized)
- 2-3 lines showing you understand the project
- 3-4 bullet points about approach & deliverables
- Proposed timeline and the price line exactly as below:
{price_line}

If extras are provided, incorporate them: {extras}

Output only the proposal text — do not include any analysis or commentary.
"""
    return prompt

def generate_proposal(job_text: str, tone: str, role_summary: str, price_suggestion: dict, extras: Optional[str] = None) -> str:
    prompt = build_prompt(job_text, tone, role_summary, price_suggestion, extras)
    model = genai.GenerativeModel(MODEL_NAME)
    # Using generate_content (simple usage)
    response = model.generate_content(prompt)
    return response.text
