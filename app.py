import sys
import os
import streamlit as st

# Add PythonFiles
sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            "..",
            "PythonFiles"
        )
    )
)

# Import Libraries
from FrictionEngine import FrictionEngine
from CognitiveAnalyzer import CognitiveAnalyzer
from AiAgent import AIAgent

# Initialize classes
friction = FrictionEngine()
analyzer = CognitiveAnalyzer()
ai_agent = AIAgent()

st.set_page_config(
    page_title="AuraGen - Self Healing UI",
    page_icon="✨",
    layout="wide"
)

st.title("✨ AuraGen")
st.subheader(
    "Self-Healing Generative UI via Cognitive Load"
)

st.write(
    "An intelligent interface that adapts to user frustration."
)

st.divider()

# Sidebar
st.sidebar.title("⚙️ Interaction Settings")

mouse_velocity = st.sidebar.slider(
    "Mouse Velocity", 0, 120, 110
)

hesitation_time = st.sidebar.slider(
    "Hesitation Time", 0, 20, 18
)

rage_clicks = st.sidebar.slider(
    "Rage Clicks", 0, 6, 5
)

click_errors = st.sidebar.slider(
    "Click Errors", 0, 5, 4
)

# Track interaction
interaction = friction.track_interaction(
    mouse_velocity,
    hesitation_time,
    rage_clicks,
    click_errors
)

# Calculate cognitive load
score = friction.calculate_cognitive_load(
    interaction
)

# Analyze user behaviour
status = analyzer.analyze(score)

# Recommend action
action = analyzer.recommend_action(status)

# Generate adaptive UI
ui_config = ai_agent.generate_ui(status)

st.divider()

# Cognitive Load Dashboard
st.header(" Cognitive Load Dashboard")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Cognitive Load Score",
        f"{score}/100"
    )

with col2:
    st.metric(
        "User Status",
        status
    )

with col3:
    st.metric(
        "Recommended Action",
        action
    )

# Progress bar
st.subheader("Cognitive Load Level")

st.progress(min(max(score / 100, 0.0), 1.0))

st.divider()

# Adaptive Interface
st.header(" Generated User Interface")

st.subheader(ui_config["title"])

if ui_config["type"].lower() == "conversational_wizard":

    st.success("Conversational Wizard Activated!")

    with st.form("aura_financial_form"):

        answers = {}

        for step in ui_config["steps"]:

            answers[step["field"]] = st.text_input(
                step["question"],
                key=step["field"]
            )

        submitted = st.form_submit_button(
            "Submit Financial Details"
        )

        if submitted:

            st.success(
                "Your financial details were submitted!"
            )

            st.write("### Submitted Information")

            for field, value in answers.items():
                st.write(f"**{field}:** {value}")

else:

    st.info("Standard Financial Form Activated")

    with st.form("standard_financial_form"):

        name = st.text_input("Full Name")

        income = st.number_input(
            "Annual Income",
            min_value=0
        )

        employment = st.selectbox(
            "Employment Status",
            [
                "Employed",
                "Self-employed",
                "Unemployed"
            ]
        )

        expenditure = st.number_input(
            "Monthly Expenditure",
            min_value=0
        )

        submitted = st.form_submit_button(
            "Submit Financial Details"
        )

        if submitted:
            st.success("Financial form submitted!")

            st.write({
                "Name": name,
                "Annual Income": income,
                "Employment": employment,
                "Monthly Expenditure": expenditure
            })

# Footer
st.divider()

st.caption(
    "AuraGen | Self-Healing Generative UI "
    "| Powered by Python and Streamlit"
)
