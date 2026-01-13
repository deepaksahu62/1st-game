import streamlit as st
import random

# Init session
if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 100)
    st.session_state.tries = 0
    st.session_state.feedback = ""
    st.session_state.won = False

st.title("Number Guessing Game")

guess = st.number_input(
    "Enter your guess",
    min_value=1,
    max_value=100
)

# Submit
if st.button("Submit"):
    if not st.session_state.won:
        st.session_state.tries += 1

        if guess == st.session_state.number:
            st.session_state.feedback = "🎉 You won!"
            st.session_state.won = True

        elif guess > st.session_state.number:
            st.session_state.feedback = "⬇️ Too High!"
        else:
            st.session_state.feedback = "⬆️ Too Low!"

        st.rerun()

# Feedback
if st.session_state.feedback:
    if st.session_state.won:
        st.success(st.session_state.feedback)
    else:
        st.warning(st.session_state.feedback)

st.info(f"Tries: {st.session_state.tries}")

# 🔽 Page ke bilkul end me placeholder
balloon_slot = st.empty()

# 🎈 Balloons bottom se
if st.session_state.won:
    with balloon_slot:
        st.balloons()
