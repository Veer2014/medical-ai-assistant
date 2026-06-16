import streamlit as st
import tempfile
import os

from streamlit_mic_recorder import mic_recorder

from services.whisper_service import transcribe_audio
from services.ai_processor import generate_clinical_summary
import streamlit as st

st.set_page_config(
    page_title="Medical AI Assistant",
    layout="wide"
)
if "transcript" not in st.session_state:
    st.session_state.transcript = ""

if "summary" not in st.session_state:
    st.session_state.summary = {}

left, right = st.columns([1, 1])

with left:

    st.title("🎙 Live Medical Transcription")

    audio = mic_recorder(
        start_prompt="🎤 Start Recording",
        stop_prompt="⏹ Stop Recording",
        key="mic"
    )

    if audio:

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".wav"
        ) as temp_audio:

            temp_audio.write(audio["bytes"])

            temp_path = temp_audio.name

        with st.spinner("Transcribing..."):

            transcript = transcribe_audio(
                temp_path
            )

            st.session_state.transcript = transcript

    st.text_area(
        "Transcript",
        value=st.session_state.transcript,
        height=250
    )

    if st.button(
        "⚡ Process Transcript with AI",
        use_container_width=True
    ):

        result = generate_clinical_summary(
            st.session_state.transcript
        )

        st.session_state.summary = result

with right:

    st.title("🩺 AI Medical Summary")

    data = st.session_state.summary
    

    st.write(
        f"Patient Name: {data.get('patient_name','')}"
    )

    st.write(
        f"Age: {data.get('age','')}"
    )

    st.write(
        f"Gender: {data.get('gender','')}"
    )

    st.subheader("Clinical Summary")

    st.text_area(
        "Clinical Summary",
        value=str(
            data.get(
                "clinical_summary",
                ""
            )
        ),
        height=120,
        disabled=True
    )
    st.subheader("Chief Complaints")

    st.text_area(
        "Chief Complaints",
        value=data.get(
            "chief_complaints",
            ""
        ),
        height=80,
        disabled=True
    )

    st.subheader("Symptoms")

    st.text_area(
        "Symptoms",
        value=data.get(
            "symptoms",
            ""
        ),
        height=80,
        disabled=True
    )

    st.subheader("Clinical Impression")

    st.text_area(
        "Clinical Impression",
        value=str(
            data.get(
                "clinical_impression",
                ""
            )
        ),
        height=80,
        disabled=True
    )