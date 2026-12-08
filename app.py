
import streamlit as st
import pandas as pd
import html

from utils.predictor import (
    get_recognized_symptoms,
    predict
)

from utils.question_engine import (
    get_question_flow,
    get_safety_alerts
)

from utils.ai_summary import generate_health_summary


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="HealthTrack AI",
    page_icon="✚",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --navy: #102A43;
    --teal: #087E8B;
    --mint: #DDF5EF;
    --text: #243B53;
    --muted: #627D98;
    --border: #E1EAF0;
}

.stApp {
    background:
        radial-gradient(circle at 5% 0%, #E0F5F2 0%, transparent 30%),
        radial-gradient(circle at 95% 5%, #E4EDFF 0%, transparent 25%),
        #F5F8FC;
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1120px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    font-family: 'Manrope', sans-serif !important;
    color: #102A43;
    font-weight: 800 !important;
}

p, label {
    font-family: 'DM Sans', sans-serif;
}

/* Hero */

.hero-card {
    background: linear-gradient(
        120deg,
        #102A43,
        #075B69,
        #087E8B
    );
    padding: 42px;
    border-radius: 25px;
    color: white;
    margin-bottom: 28px;
    box-shadow: 0 15px 35px rgba(16,42,67,0.16);
}

.hero-card h1 {
    color: white !important;
    font-size: 42px !important;
    margin: 14px 0 10px 0;
}

.hero-card p {
    color: #D9F0F0 !important;
    font-size: 16px;
    max-width: 650px;
    line-height: 1.7;
}

.hero-tag {
    display: inline-block;
    background: rgba(255,255,255,0.14);
    border: 1px solid rgba(255,255,255,0.25);
    border-radius: 30px;
    padding: 7px 14px;
    color: #DDF5EF;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.3px;
}

/* Sections */

.section-heading {
    font-family: 'Manrope', sans-serif;
    font-size: 23px;
    font-weight: 800;
    color: #102A43;
    margin-top: 28px;
    margin-bottom: 6px;
}

.section-subtitle {
    color: #627D98;
    font-size: 14px;
    margin-bottom: 18px;
}

/* Cards */

.info-card {
    background: white;
    border: 1px solid #E1EAF0;
    border-radius: 18px;
    padding: 22px;
    box-shadow: 0 5px 18px rgba(16,42,67,0.045);
    margin-bottom: 16px;
}

.prediction-card {
    background: white;
    border: 1px solid #E1EAF0;
    border-radius: 17px;
    padding: 20px;
    margin-bottom: 12px;
    box-shadow: 0 5px 18px rgba(16,42,67,0.045);
}

.prediction-name {
    color: #102A43;
    font-size: 17px;
    font-weight: 800;
}

.prediction-score {
    color: #087E8B;
    font-size: 22px;
    font-weight: 800;
}

/* Forms */

[data-testid="stForm"] {
    background: rgba(255,255,255,0.92);
    border: 1px solid #E1EAF0;
    border-radius: 20px;
    padding: 25px;
    box-shadow: 0 6px 22px rgba(16,42,67,0.05);
}

.stTextArea textarea {
    background: #F8FBFD !important;
    border: 1px solid #D7E4EC !important;
    border-radius: 13px !important;
    color: #243B53 !important;
    font-size: 15px !important;
}

.stTextArea textarea:focus {
    border: 1px solid #087E8B !important;
    box-shadow: 0 0 0 2px rgba(8,126,139,0.12) !important;
}

/* Select boxes */

.stSelectbox div[data-baseweb="select"] > div {
    background: #F8FBFD;
    border-radius: 11px;
    border-color: #D7E4EC;
}

/* Buttons */

.stButton button,
.stFormSubmitButton button,
.stDownloadButton button {
    background: linear-gradient(110deg, #087E8B, #0A9D9A);
    color: white !important;
    border: none;
    border-radius: 12px;
    padding: 10px 22px;
    font-weight: 700;
    min-height: 44px;
    transition: 0.2s ease;
}

.stButton button:hover,
.stFormSubmitButton button:hover,
.stDownloadButton button:hover {
    background: linear-gradient(110deg, #075B69, #087E8B);
    box-shadow: 0 6px 15px rgba(8,126,139,0.2);
    transform: translateY(-1px);
}

/* Progress */

.stProgress > div > div > div > div {
    background: linear-gradient(90deg, #087E8B, #39B9A5);
    border-radius: 20px;
}

.stProgress > div > div {
    background: #DCE9EF;
    border-radius: 20px;
}

/* AI report */

.ai-summary-header {
    background: linear-gradient(120deg, #102A43, #087E8B);
    color: white;
    padding: 24px;
    border-radius: 18px 18px 0 0;
}

.ai-summary-header h3 {
    color: white !important;
    margin: 0;
}

.ai-summary-body {
    background: white;
    border: 1px solid #E1EAF0;
    border-radius: 0 0 18px 18px;
    padding: 25px;
    line-height: 1.8;
}

/* Alerts */

div[data-testid="stAlert"] {
    border-radius: 13px;
}

/* Tables */

div[data-testid="stDataFrame"] {
    border: 1px solid #E1EAF0;
    border-radius: 13px;
    overflow: hidden;
}

/* Footer */

.footer {
    text-align: center;
    color: #829AB1;
    font-size: 12px;
    padding-top: 35px;
    padding-bottom: 10px;
    line-height: 1.8;
}

/* Mobile */

@media(max-width: 700px) {

    .hero-card {
        padding: 27px 22px;
    }

    .hero-card h1 {
        font-size: 30px !important;
    }

    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# SESSION STATE
# =========================================================

DEFAULT_STATE = {
    "symptom_text": "",
    "recognized_symptoms": [],
    "answers": {},
    "question_labels": {},
    "question_history": [],
    "results": [],
    "summary": "",
    "summary_error": "",
    "show_results": False
}

for key, value in DEFAULT_STATE.items():
    if key not in st.session_state:
        st.session_state[key] = value.copy() if isinstance(value, (dict, list)) else value


# =========================================================
# HELPER FUNCTIONS
# =========================================================

def reset_assessment():

    for key, value in DEFAULT_STATE.items():

        st.session_state[key] = (
            value.copy()
            if isinstance(value, (dict, list))
            else value
        )

    keys_to_remove = [
        key for key in list(st.session_state.keys())
        if key.startswith("question_widget_")
    ]

    for key in keys_to_remove:
        del st.session_state[key]


def get_current_questions():

    return get_question_flow(
        st.session_state.symptom_text,
        st.session_state.recognized_symptoms,
        st.session_state.answers
    )


def get_readable_answers():

    readable = {}

    for question_id, answer in st.session_state.answers.items():

        question_text = st.session_state.question_labels.get(
            question_id,
            question_id.replace("_", " ").title()
        )

        readable[question_text] = answer

    return readable


def build_fallback_summary():

    symptoms = st.session_state.symptom_text

    return f"""
### Assessment overview

You reported the following symptoms: **{symptoms}**.

The machine learning model generated experimental matches
from its training dataset.

### Important information

- These results are not a medical diagnosis.
- Model scores are not medically validated probabilities.
- Please consult a qualified healthcare professional.
- Seek urgent medical care for severe or rapidly worsening symptoms.
"""


def run_prediction_and_summary():

    try:

        with st.spinner("Analyzing your symptoms..."):

            results = predict(
                st.session_state.symptom_text
            )

        if not results:
            st.error("Unable to predict conditions at this time")
            return

        st.session_state.results = results
        st.session_state.show_results = True

        readable_answers = get_readable_answers()

        try:

            with st.spinner("Generating your AI health report..."):

                summary = generate_health_summary(
                    st.session_state.symptom_text,
                    readable_answers,
                    results
                )

            st.session_state.summary = summary
            st.session_state.summary_error = ""

        except Exception as error:

            st.session_state.summary = build_fallback_summary()
            st.session_state.summary_error = str(error)

    except Exception as error:

        st.error("Unable to predict conditions at this time")
        st.exception(error)


def render_section(title, subtitle=None):

    subtitle_html = ""

    if subtitle:
        subtitle_html = f"""
        <div class="section-subtitle">
            {html.escape(subtitle)}
        </div>
        """

    st.html(f"""
    <div class="section-heading">
        {html.escape(title)}
    </div>
    {subtitle_html}
    """)


# =========================================================
# HERO SECTION
# =========================================================

st.html("""
<div class="hero-card">

    <div class="hero-tag">
        ✦ AI-POWERED HEALTH PLATFORM
    </div>

    <h1>HealthTrack AI</h1>

    <p>
        Understand your symptoms through intelligent follow-up
        questions and AI-generated health information.
        A smarter way to organize your health observations.
    </p>

</div>
""")


# =========================================================
# INTRODUCTION
# =========================================================

render_section(
    "Welcome to your health assessment",
    "Enter your symptoms below. We will ask relevant follow-up questions before presenting experimental ML suggestions."
)


# =========================================================
# STEP 1: SYMPTOM INPUT
# =========================================================

render_section(
    "01. Describe your symptoms",
    "Include all the symptoms you are currently experiencing."
)


with st.form("symptom_form"):

    symptom_input = st.text_area(
        "What symptoms are you experiencing?",
        value=st.session_state.symptom_text,
        placeholder=(
            "For example: fever, headache, vomiting, "
            "stomach pain, cough..."
        ),
        height=120
    )

    submitted = st.form_submit_button(
        "Continue to health assessment",
        use_container_width=True
    )

    if submitted:

        if not symptom_input.strip():

            st.error("Please enter at least one symptom")

        else:

            try:

                recognized = get_recognized_symptoms(
                    symptom_input
                )

                if not recognized:

                    st.warning(
                        "We could not recognize the symptoms entered. "
                        "Please try using common symptom names."
                    )

                else:

                    reset_assessment()

                    st.session_state.symptom_text = symptom_input
                    st.session_state.recognized_symptoms = recognized

                    st.success(
                        "Your symptoms have been recorded successfully!"
                    )

                    st.rerun()

            except Exception as error:

                st.error("We could not process your symptoms.")
                st.exception(error)


# =========================================================
# RECOGNIZED SYMPTOMS
# =========================================================

if st.session_state.recognized_symptoms:

    render_section("Your recognized symptoms")

    symptom_html = ""

    for symptom in st.session_state.recognized_symptoms:

        safe_symptom = html.escape(str(symptom))

        symptom_html += f"""
        <span style="
            display:inline-block;
            background:#DDF5EF;
            color:#075B69;
            border:1px solid #B8E8DD;
            border-radius:30px;
            padding:8px 15px;
            margin:5px;
            font-size:13px;
            font-weight:700;
        ">
            ✓ {safe_symptom.replace("_", " ")}
        </span>
        """

    st.html(f"""
    <div class="info-card">
        {symptom_html}
    </div>
    """)


# =========================================================
# STEP 2: ADAPTIVE FOLLOW-UP QUESTIONS
# =========================================================

if st.session_state.recognized_symptoms:

    render_section(
        "02. Personalized follow-up assessment",
        "Answer the questions to provide more context about your symptoms. Questions may change depending on your previous answers."
    )

    questions = get_current_questions()

    total_questions_answered = len(st.session_state.answers)

    # The question engine returns only unanswered questions.
    # Therefore, completed questions are counted separately.
    remaining_questions = len(questions)

    st.progress(
        1.0 if remaining_questions == 0 else
        total_questions_answered / (
            total_questions_answered + remaining_questions
        )
    )

    st.caption(
        f"{total_questions_answered} follow-up question(s) answered"
    )

    if questions:

        current_question = questions[0]

        question_id = current_question["id"]
        question_text = current_question["question"]
        options = current_question["options"]

        # Preserve the readable question label for the AI summary.
        st.session_state.question_labels[question_id] = question_text

        st.html(f"""
        <div class="info-card">

            <div style="
                color:#087E8B;
                font-size:12px;
                font-weight:800;
                letter-spacing:1px;
                margin-bottom:10px;
            ">
                PERSONALIZED QUESTION
            </div>

            <div style="
                font-size:21px;
                font-weight:800;
                color:#102A43;
            ">
                {html.escape(question_text)}
            </div>

            <div style="
                color:#627D98;
                font-size:13px;
                margin-top:8px;
            ">
                Select the answer that best describes your experience.
            </div>

        </div>
        """)

        widget_key = f"question_widget_{question_id}"

        selected_answer = st.selectbox(
            "Choose your answer",
            options=["Select an answer"] + options,
            key=widget_key
        )

        col1, col2 = st.columns(2)

        with col1:

            if st.button(
                "← Back",
                use_container_width=True,
                disabled=not st.session_state.question_history
            ):

                if st.session_state.question_history:

                    previous_question_id = (
                        st.session_state.question_history.pop()
                    )

                    st.session_state.answers.pop(
                        previous_question_id,
                        None
                    )

                    previous_widget = (
                        f"question_widget_{previous_question_id}"
                    )

                    if previous_widget in st.session_state:
                        del st.session_state[previous_widget]

                    st.rerun()

        with col2:

            if st.button(
                "Next question →",
                use_container_width=True
            ):

                if selected_answer == "Select an answer":

                    st.warning(
                        "Please select an answer to continue."
                    )

                else:

                    st.session_state.answers[question_id] = selected_answer

                    if question_id not in st.session_state.question_history:

                        st.session_state.question_history.append(
                            question_id
                        )

                    st.rerun()

    else:

        st.success(
            "Your follow-up assessment is complete!"
        )

        st.html("""
        <div class="info-card">

            <h3>✓ Assessment completed</h3>

            <p style="color:#627D98;">
                Thank you for answering the follow-up questions.
                Your responses will be included in your AI-generated
                health report.
            </p>

        </div>
        """)

        if st.button(
            "Analyze my symptoms",
            use_container_width=True
        ):

            run_prediction_and_summary()
            st.rerun()


# =========================================================
# STEP 3: SAFETY ALERTS
# =========================================================

if st.session_state.answers:

    alerts = get_safety_alerts(
        st.session_state.answers
    )

    if alerts:

        render_section("Important health observations")

        for alert in alerts:
            st.warning(alert)

        st.caption(
            "These alerts are based on selected responses. "
            "They are not a substitute for professional medical assessment."
        )


# =========================================================
# STEP 4: MACHINE LEARNING RESULTS
# =========================================================

if (
    st.session_state.show_results
    and st.session_state.results
):

    st.divider()

    render_section(
        "03. Machine learning suggestions",
        "The following conditions are experimental matches generated by the trained machine learning model."
    )

    st.info(
        "These are not diagnoses. Model scores are not medically validated probabilities."
    )

    result_rows = []

    for condition, score in st.session_state.results:

        result_rows.append({
            "Potential condition": str(condition),
            "Model score": f"{float(score) * 100:.2f}%"
        })

    results_df = pd.DataFrame(result_rows)

    for index, (condition, score) in enumerate(
        st.session_state.results[:5],
        start=1
    ):

        condition_safe = html.escape(str(condition))

        score_value = max(
            0,
            min(float(score) * 100, 100)
        )

        st.html(f"""
        <div class="prediction-card">

            <div style="
                display:flex;
                justify-content:space-between;
                align-items:center;
                gap:12px;
            ">

                <div>

                    <div style="
                        color:#829AB1;
                        font-size:11px;
                        font-weight:800;
                        letter-spacing:1px;
                    ">
                        SUGGESTION {index}
                    </div>

                    <div class="prediction-name">
                        {condition_safe}
                    </div>

                </div>

                <div class="prediction-score">
                    {score_value:.2f}%
                </div>

            </div>

            <div style="
                height:7px;
                background:#E8F0F4;
                border-radius:20px;
                margin-top:15px;
                overflow:hidden;
            ">

                <div style="
                    width:{score_value}%;
                    height:7px;
                    background:linear-gradient(
                        90deg,
                        #087E8B,
                        #39B9A5
                    );
                    border-radius:20px;
                "></div>

            </div>

        </div>
        """)

    st.markdown("#### Prediction details")

    st.dataframe(
        results_df,
        use_container_width=True,
        hide_index=True
    )

    csv_data = results_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="Download assessment results",
        data=csv_data,
        file_name="healthtrack_assessment.csv",
        mime="text/csv",
        use_container_width=True
    )


# =========================================================
# STEP 5: LOCAL LLAMA AI HEALTH REPORT
# =========================================================

if (
    st.session_state.show_results
    and st.session_state.summary
):

    st.divider()

    st.html("""
    <div class="ai-summary-header">

        <div style="
            font-size:11px;
            letter-spacing:1.2px;
            font-weight:800;
            color:#B8E8DD;
            margin-bottom:8px;
        ">
            ✦ POWERED BY LOCAL LLAMA 3.2
        </div>

        <h3>Personalized AI Health Report</h3>

        <p style="
            color:#D9F0F0;
            margin-bottom:0;
            font-size:13px;
        ">
            An AI-generated summary based on your symptoms,
            follow-up answers, and experimental ML suggestions.
        </p>

    </div>
    """)

    with st.container(border=True):

        if st.session_state.summary_error:

            st.info(
                "The local AI summary could not be generated. "
                "A basic assessment summary is displayed instead."
            )

        st.markdown(st.session_state.summary)

        st.caption(
            "AI-generated information only. This report does not "
            "provide a diagnosis or replace professional medical advice."
        )


# =========================================================
# RESTART ASSESSMENT
# =========================================================

if st.session_state.show_results:

    st.divider()

    if st.button(
        "Start a new assessment",
        use_container_width=True
    ):

        reset_assessment()
        st.rerun()


# =========================================================
# FOOTER
# =========================================================

st.html("""
<div class="footer">

    <strong>HealthTrack AI</strong><br>

    Experimental AI-powered symptom assessment platform.<br>

    Built using Python · Streamlit · Scikit-learn · Ollama

    <br><br>

    This application is for educational and informational
    purposes only. It is not a medical diagnostic tool.

</div>
""")
