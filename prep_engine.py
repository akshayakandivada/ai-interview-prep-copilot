import json
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

class InterviewQuestion(BaseModel):
    topic: str = Field(description="Skill or topic tested, e.g., Python, SQL, Machine Learning, Prompt Engineering")
    difficulty: str = Field(description="Easy, Medium, or Hard")
    question: str = Field(description="Clear, practical interview question tailored to the job description")
    ideal_key_points: list[str] = Field(description="3 key concepts a strong candidate answer must cover")

class JobPrepPlan(BaseModel):
    role_title: str = Field(description="Extracted job role title")
    core_technical_skills: list[str] = Field(description="Top technical skills and tools required")
    priority_study_topics: list[str] = Field(description="5 focused revision topics ranked by importance")
    mock_questions: list[InterviewQuestion] = Field(description="5 tailored technical interview questions")

class AnswerEvaluation(BaseModel):
    score_out_of_10: int = Field(description="Numeric score from 1 to 10")
    what_went_well: str = Field(description="Specific strengths in the candidate's answer")
    missing_concepts: str = Field(description="Important technical points missed or unclear")
    sample_strong_answer: str = Field(description="Concise, interview-ready model answer")

def generate_prep_plan(job_description: str, api_key: str) -> dict:
    client = genai.Client(api_key=api_key)
    prompt = f"""
    You are a senior technical interviewer hiring for entry-level AI/ML, Generative AI, and Data Analytics roles.
    Analyze the following job description and generate a structured interview preparation plan with 5 tailored
    technical questions (covering coding, SQL, ML/NLP, or LLM concepts mentioned in the JD).

    Job Description:
    {job_description}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=JobPrepPlan,
            temperature=0.3,
        ),
    )
    return json.loads(response.text)

def evaluate_candidate_answer(question: str, ideal_points: list[str], user_answer: str, api_key: str) -> dict:
    client = genai.Client(api_key=api_key)
    prompt = f"""
    Evaluate the candidate's interview answer objectively and constructively.

    Question: {question}
    Expected Key Points: {", ".join(ideal_points)}
    Candidate's Answer: {user_answer}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=AnswerEvaluation,
            temperature=0.2,
        ),
    )
     return json.loads(response.text)


