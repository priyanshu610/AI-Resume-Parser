import os
import json
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

# Model setup
llm = ChatMistralAI(
    model="mistral-medium-latest",
    temperature=0.2,
    max_retries=2,
)

# Prompt
analysis_prompt = ChatPromptTemplate.from_messages([
    ("system", """You are an expert ATS (Applicant Tracking System) and career coach AI.
Your job is to analyze resumes against job descriptions and return a structured JSON response.
Always respond with ONLY valid JSON — no markdown, no extra text, no backticks."""),
    ("human", """Analyze this resume against the job description and return a JSON object.

RESUME:
{resume}

JOB DESCRIPTION:
{jd}

Return ONLY this JSON structure (no extra text):
{{
  "ats_score": <integer 0-100 based on keyword match, skills match, experience relevance>,
  "summary": "<2-3 sentence overall summary of how well the resume matches the JD>",
  "pros": [
    "<strength 1 - specific and detailed>",
    "<strength 2>",
    "<strength 3>",
    "<strength 4>",
    "<strength 5>"
  ],
  "cons": [
    "<weakness 1 - specific and detailed>",
    "<weakness 2>",
    "<weakness 3>",
    "<weakness 4>"
  ],
  "relevant": [
    "<what from resume directly matches JD requirement 1>",
    "<match 2>",
    "<match 3>",
    "<match 4>"
  ],
  "focus_areas": [
    "<what the candidate needs to learn/improve for this role 1>",
    "<focus area 2>",
    "<focus area 3>",
    "<focus area 4>"
  ],
  "missing_keywords": [
    "<keyword from JD missing in resume 1>",
    "<keyword 2>",
    "<keyword 3>",
    "<keyword 4>",
    "<keyword 5>",
    "<keyword 6>"
  ]
}}""")
])

chain = analysis_prompt | llm | StrOutputParser()


def analyze_resume(resume_text: str, jd_text: str) -> dict:
    try:
        raw = chain.invoke({
            "resume": resume_text[:4000],  # limit tokens
            "jd": jd_text[:2000]
        })

        # Clean up response just in case
        raw = raw.strip()
        if raw.startswith("```"):
            raw = raw.split("```")[1]
            if raw.startswith("json"):
                raw = raw[4:]
        raw = raw.strip().rstrip("```").strip()

        result = json.loads(raw)
        return result

    except json.JSONDecodeError as e:
        return {"error": f"Failed to parse AI response as JSON: {str(e)}"}
    except Exception as e:
        return {"error": str(e)}
