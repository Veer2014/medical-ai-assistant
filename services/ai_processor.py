import os
import json

import google.generativeai as genai

from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)
PROMPT = """
You are an expert clinical AI assistant.

Analyze the transcript.

Extract:

- Patient Name
- Age
- Gender
- Chief Complaints
- Symptoms
- Clinical Impression:
Provide the most likely medical assessment based on the symptoms.
If uncertain, provide a probable diagnosis.
Never leave this field empty.
- Clinical Summary

Rules:

1. Never leave any field empty.
2. If information is missing use "Not Mentioned".
3. Clinical Summary must contain 2-4 sentences.
4. Clinical Impression must contain the most likely diagnosis.

{
    "patient_name":"",
    "age":"",
    "gender":"",
    "chief_complaints":"",
    "symptoms":"",
    "clinical_impression":"",
    "clinical_summary":""
}
"""

def generate_clinical_summary(transcript):

    response = model.generate_content(
        f"{PROMPT}\n\nTranscript:\n{transcript}"
    )

    content = response.text

    print("\n========== GEMINI RAW RESPONSE ==========")
    print(content)
    print("=========================================\n")

    if content.startswith("```json"):
        content = content.replace("```json", "")
        content = content.replace("```", "")

    parsed = json.loads(content.strip())

    print("\n========== PARSED JSON ==========")
    print(parsed)
    print("=================================\n")

    return parsed