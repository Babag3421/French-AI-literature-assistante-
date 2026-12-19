
import os
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

# Page configuration
st.set_page_config(
    page_title="French Literature AI",
    layout="wide"
)
st.markdown("""
<h1 style="
    color: #D4A373;
    font-size: 45px;
    text-align: center;
">
French Literature AI
</h1>
""", unsafe_allow_html=True)

# OpenAI connection
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    st.error("API key not found. Check your .env file.")
    st.stop()

client = OpenAI(api_key=api_key)

# Main page
st.title("French Literature AI")
st.write(
    "Your personal assistant for French literature, "
    "dissertations and commentaires composés."
)
st.divider()

# Choose the task
analysis_type = st.selectbox(
    "What would you like to do?",
    [
        "Analyse a literary text",
        "Correct a commentaire composé",
        "Correct a dissertation"
    ]
)

# Different inputs depending on the selected task
if analysis_type == "Analyse a literary text":

    st.subheader("Literary text")

    original_text = st.text_area(
        "Paste the literary text here:",
        height=400,
        key="literary_text"
    )

    student_text = ""
    methodology = ""

else:

    st.subheader("Your work")

    original_text = st.text_area(
        "Paste the original literary extract here:",
        height=250,
        key="original_extract"
    )

    student_text = st.text_area(
        "Paste your work here:",
        height=400,
        key="student_work"
    )

    methodology = st.text_area(
        "Teacher's methodology (optional):",
        placeholder="Paste your teacher's instructions here...",
        height=150,
        key="methodology"
    )

# Instructions for the AI
instructions = """
You are an expert French literature teacher.

You specialise in French literary analysis,
commentaires composés and dissertations.

Always answer in clear, precise French.

For literary analysis:

1. Identify literary devices and procédés littéraires.
2. Identify metaphors, comparisons, personification,
   hyperbole, anaphora, oxymoron, antithesis,
   chiasmus, zeugma, alliteration, assonance,
   gradation, euphemism, litotes, metonymy,
   accumulation and enumeration.
3. Identify lexical fields.
4. Analyse verb tenses and their literary effects.
5. Analyse sentence structures and punctuation.
6. Identify narrative techniques and points of view.
7. Identify literary registers:
   lyrical, tragic, pathetic, comic, satirical,
   epic, fantastic and polemical.
8. Explain the effect of every identified device.
9. Always quote exact words from the text.
10. Never invent quotations or literary devices.
11. Distinguish certain identifications from possible
    interpretations.

For corrections:

- Check the introduction.
- Check the problématique.
- Evaluate the plan.
- Evaluate arguments and examples.
- Check the analysis of quotations.
- Evaluate transitions.
- Check the conclusion.
- Identify grammar and spelling mistakes.

Follow the teacher's methodology whenever provided.

Be precise, demanding and constructive.
"""

# Button
if analysis_type == "Analyse a literary text":
    button_label = "Analyse text"
else:
    button_label = "Correct my work"

if st.button(button_label):

    # Check that the required text has been entered
    if not original_text.strip():
        st.warning("Please paste the original literary text first.")

    elif analysis_type != "Analyse a literary text" and not student_text.strip():
        st.warning("Please paste your work first.")

    else:

        # Build the prompt for the selected task
        if analysis_type == "Analyse a literary text":

            prompt = f"""
Analyse this literary text independently.

Do not ask for a student's essay.
Do not use commentaire composé methodology.
Do not create a dissertation plan or problématique.

Structure your analysis into these sections:

1. General meaning
2. Main themes
3. Literary devices and their effects
4. Writing style, vocabulary and tone
5. Deeper interpretations and symbolism
6. Overall interpretation

Be precise and quote exact passages from the text.

ORIGINAL TEXT:
{original_text}
"""

        else:

            prompt = f"""
TASK:
{analysis_type}

ORIGINAL LITERARY EXTRACT:
{original_text}

STUDENT'S WORK:
{student_text}

TEACHER'S METHODOLOGY:
{methodology if methodology.strip() else "No specific methodology provided."}

Analyse and correct the student's work.

Check:
1. Introduction and context.
2. Problématique.
3. Structure and organisation of the plan.
4. Arguments and examples.
5. Analysis of quotations and literary devices.
6. Literary interpretation.
7. Transitions.
8. Conclusion.
9. Grammar, spelling and sentence structure.

For every important correction:
- Quote the relevant passage from the student's work.
- Explain what is wrong or could be improved.
- Suggest a better version when appropriate.

Give a final assessment with strengths and weaknesses.
Be constructive, precise and demanding.
"""

        # Send request to OpenAI
        with st.spinner("Working on your text..."):

            try:
                response = client.responses.create(
                    model="gpt-6-luna",
                    instructions=instructions,
                    input=prompt
                )

                st.subheader("Your results")
                st.markdown(response.output_text)

            except Exception as error:
                st.error(f"An error occurred: {error}")
