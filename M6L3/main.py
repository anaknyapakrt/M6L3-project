import streamlit as st
from logic import generate_flashcards

st.title("Study Flashcards")

notes = st.text_area("Paste your notes", height=200)
count = st.slider("Number of cards", 1, 10, 5)

if st.button("Generate"):
    if notes.strip():
        with st.spinner("Generating..."):
            deck = generate_flashcards(notes, count)
            st.session_state.cards = deck.cards

if "cards" in st.session_state:
    for i, card in enumerate(st.session_state.cards, start=1):
        with st.expander(f"{i}. {card.question}"):
            st.write(card.answer)