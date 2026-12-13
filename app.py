"""BandCoach Streamlit page: paste a Task 2 question and essay, get bands and corrections."""

import streamlit as st

from bandcoach.data import load_split
from bandcoach.llm import LLMError, model_name
from bandcoach.pipeline import grade_essay
from bandcoach.retrieval import Retriever
from bandcoach.scoring import CRITERIA, CRITERIA_LABELS, ScoringError

MIN_WORDS = 50

st.set_page_config(page_title="BandCoach", page_icon="📝", layout="centered")


@st.cache_resource(show_spinner="Loading scored essays and embeddings (first run takes a few minutes)...")
def get_retriever() -> Retriever:
    pool, _test = load_split()
    return Retriever(pool)


st.title("BandCoach")
st.caption(
    "Estimated IELTS Writing Task 2 band with corrections. A practice tool, not an official "
    "assessment, and not affiliated with IELTS."
)
st.info(
    f"Your essay is sent to the Anthropic Claude API ({model_name()}) for scoring. "
    "BandCoach does not store it, but responses are cached on this computer.",
    icon="ℹ️",
)

question = st.text_area("Task 2 question", height=100)
essay = st.text_area("Your essay", height=320)
use_examples = st.checkbox("Use similar scored essays as examples (few-shot)", value=True)

words = len(essay.split())
st.caption(f"{words} words" + (" — IELTS asks for at least 250." if 0 < words < 250 else ""))

if st.button("Score my essay", type="primary"):
    if not question.strip() or words < MIN_WORDS:
        st.error(f"Please paste the question and an essay of at least {MIN_WORDS} words.")
        st.stop()
    try:
        retriever = get_retriever() if use_examples else None
        with st.spinner("Scoring..."):
            result = grade_essay(question, essay, retriever=retriever)
    except LLMError as exc:
        st.error(str(exc))
        st.stop()
    except ScoringError as exc:
        st.error(f"The model returned an answer we could not use, even after a retry ({exc}). Try again.")
        st.stop()

    st.metric("Estimated overall band", f"{result.overall:.1f}")
    cols = st.columns(4)
    for col, name in zip(cols, CRITERIA):
        col.metric(CRITERIA_LABELS[name], f"{result.criteria[name]:.1f}")

    st.subheader("Corrections")
    if not result.corrections:
        st.write("No corrections that quote your essay were returned.")
    for c in result.corrections:
        st.markdown(f"~~{c.original}~~ → **{c.corrected}**  \n_{c.reason}_")
    if result.dropped_corrections:
        st.caption(
            f"{len(result.dropped_corrections)} suggested correction(s) were hidden because the "
            "quoted text was not found in your essay."
        )

    if result.examples_used:
        with st.expander("Scored essays used as examples"):
            for ex in result.examples_used:
                st.markdown(f"**Band {ex['band']}** (similarity {ex['similarity']:.2f}) — {ex['prompt']}")
