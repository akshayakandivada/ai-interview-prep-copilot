import streamlit as st
from prep_engine import generate_prep_plan, evaluate_candidate_answer

st.set_page_config(page_title="AI Interview Prep Copilot", page_icon="🎯", layout="wide")
st.title("🎯 AI Job Description & Interview Prep Copilot")
st.caption("Paste any job description to extract core skills, generate tailored mock questions, and get instant AI answer grading.")

api_key = st.sidebar.text_input("Enter Gemini API Key", type="password")

if "prep_data" not in st.session_state:
    st.session_state.prep_data = None

sample_jd = """
Role: Junior AI / Data Analyst
Requirements: Strong proficiency in Python, SQL, and data manipulation (Pandas, NumPy).
Experience with NLP, text classification, and LLM prompt engineering. Familiarity with Git,
REST APIs, and evaluating machine learning model performance.
"""

jd_input = st.text_area("Paste Target Job Description:", value=sample_jd.strip(), height=160)

if st.button("Generate Custom Interview Prep Plan"):
    if not api_key:
        st.error("Please enter your Gemini API key in the sidebar.")
    elif not jd_input.strip():
        st.warning("Please paste a job description first.")
    else:
        with st.spinner("Analyzing job requirements and crafting technical questions..."):
            st.session_state.prep_data = generate_prep_plan(jd_input, api_key)

if st.session_state.prep_data:
    data = st.session_state.prep_data
    st.divider()
    st.subheader(f"Target Role: {data['role_title']}")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Extracted Technical Skills**")
        st.write(", ".join(f"`{skill}`" for skill in data["core_technical_skills"]))
    with col2:
        st.markdown("**Top Revision Priorities**")
        for idx, topic in enumerate(data["priority_study_topics"], 1):
            st.write(f"{idx}. {topic}")

    st.divider()
    st.subheader("Interactive Mock Interview & Answer Evaluator")

    for i, q in enumerate(data["mock_questions"]):
        with st.expander(f"Q{i+1} [{q['topic']} • {q['difficulty']}]: {q['question']}", expanded=(i == 0)):
            user_reply = st.text_area("Type your practice answer:", key=f"ans_{i}", height=100)
            if st.button("Grade My Answer", key=f"btn_{i}"):
                if not api_key:
                    st.error("Please enter your Gemini API key in the sidebar.")
                elif not user_reply.strip():
                    st.warning("Write an answer before submitting for grading.")
                else:
                    with st.spinner("Evaluating your response..."):
                        feedback = evaluate_candidate_answer(
                            q["question"], q["ideal_key_points"], user_reply, api_key
                        )
                    st.metric("Score", f"{feedback['score_out_of_10']} / 10")
                    st.success(f"**What Went Well:** {feedback['what_went_well']}")
                    st.warning(f"**Missing Concepts:** {feedback['missing_concepts']}")
                    st.info(f"**Model Answer:** {feedback['sample_strong_answer']}")
