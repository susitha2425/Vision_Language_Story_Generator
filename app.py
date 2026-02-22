import streamlit as st
from PIL import Image
import os

from models.caption_model import load_caption_model
from models.vqa_model import load_vqa_model

from engines.caption_engine import generate_caption
from engines.vqa_engine import answer_question
from engines.story_engine import generate_story
from engines.wiki_engine import fetch_wikipedia_info
from engines.translation_engine import translate_text
from engines.voice_engine import generate_audio


st.set_page_config(page_title="Vision Language System")

st.title("Vision Language Story & Knowledge System")


@st.cache_resource
def load_models():
    cap_processor, cap_model = load_caption_model()
    vqa_processor, vqa_model = load_vqa_model()
    return cap_processor, cap_model, vqa_processor, vqa_model


with st.spinner("Loading AI Models..."):
    cap_processor, cap_model, vqa_processor, vqa_model = load_models()


# Session state for audio
if "audio_path" not in st.session_state:
    st.session_state.audio_path = None


uploaded_file = st.file_uploader("Upload Image", type=["jpg", "jpeg", "png"])

if uploaded_file:

    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image")

    # Caption
    caption = generate_caption(image, cap_processor, cap_model)
    st.subheader("Image Caption")
    st.write(caption)

    # Story
    story = generate_story(caption)
    st.subheader("AI Story")
    st.write(story)

    # Wikipedia
    wiki_info = fetch_wikipedia_info(caption)
    st.subheader("Wikipedia Info")
    st.write(wiki_info)

    # Question
    question = st.text_input("Ask question about image")

    if question:
        answer = answer_question(image, question, vqa_processor, vqa_model)
        st.subheader("Answer")
        st.success(answer)

    # Translation
    language = st.selectbox(
        "Translate Story",
        ["None", "Tamil", "Hindi", "French"]
    )

    if language != "None":

        lang_codes = {
            "Tamil": "ta",
            "Hindi": "hi",
            "French": "fr"
        }

        translated_story = translate_text(
            story,
            lang_codes[language]
        )

        st.subheader("Translated Story")
        st.write(translated_story)

    # ----------------------
    # AUDIO SECTION
    # ----------------------

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Generate Audio"):
            audio_path = generate_audio(story)
            st.session_state.audio_path = audio_path

    with col2:
        if st.button("Stop / Clear Audio"):
            st.session_state.audio_path = None

    if st.session_state.audio_path:
        st.subheader("Story Audio Player")
        audio_file = open(st.session_state.audio_path, "rb")
        st.audio(audio_file, format="audio/mp3")