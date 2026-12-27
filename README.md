# AI Job Description & Interview Prep Copilot

A Generative AI interview preparation assistant built with **Python**, **Google Gemini API (`gemini-2.5-flash`)**, **Pydantic**, and **Streamlit**. It converts unstructured job descriptions into structured skill roadmaps, generates role-specific technical questions, and grades candidate answers with actionable feedback.
## Application Preview
![AI Interview Prep Copilot UI Preview](app_preview.png)

## System Architecture

```mermaid
flowchart LR
    A[Target Job Description] --> B[Gemini 2.5 Flash<br/>JD Skill Extractor]
    B --> C[Pydantic Structured Schema<br/>Skills + 5 Mock Questions]
    C --> D[Candidate Practice Answer]
    D --> E[LLM Answer Evaluator<br/>Score + Gap Feedback + Model Answer]
```

## Tech Stack
- **Language:** Python
- **Generative AI & Schema Validation:** Google GenAI SDK (`gemini-2.5-flash`), Pydantic
- **Frontend UI:** Streamlit

## Key Features
- **Automated Skill & Priority Extraction:** Identifies core tools and ranks top revision topics directly from any job posting.
- **Structured Question Generation:** Uses Pydantic schemas to generate 5 role-specific technical questions tagged by topic and difficulty.
- **Interactive Answer Grading:** Evaluates typed responses out of 10, highlighting strengths, missing technical points, and a concise model answer.

## How to Run Locally
1. Clone the repository:
   ```bash
   git clone https://github.com
   cd ai-interview-prep-copilot
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Launch the Streamlit app:
   ```bash
   streamlit run app.py
   ```

