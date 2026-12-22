"""
TXON Task 03 - Image Description & OCR Reader App
A Streamlit web app that accepts image uploads and either:
  (a) extracts visible text from the image (OCR mode), or
  (b) generates a plain-text description of the image content (Describe mode)
using Google's Gemini vision model (free tier via Google AI Studio).

Run: streamlit run app.py
API key: set GEMINI_API_KEY env var (or put it in a .env file)
"""

import os

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

# ─────────────────────────────────────────────
# CONFIGURATION
# ─────────────────────────────────────────────

# Load .env if present (so you don't have to set the env var manually)
load_dotenv()

API_KEY = os.environ.get("GEMINI_API_KEY", "YOUR_API_KEY_HERE")
MODEL_NAME = "gemini-3.8-flash"  # Supports vision + free tier

client = genai.Client(api_key=API_KEY)

OCR_PROMPT = (
    "You are an OCR (optical character recognition) assistant. "
    "Extract ALL visible text from this image exactly as written. "
    "Preserve line breaks and the original order. "
    "If there is no visible text in the image, reply with: 'No text found in this image.'"
)

DESCRIBE_PROMPT = (
    "You are an image description assistant. "
    "Describe this image in 3-4 clear plain-text sentences. "
    "Cover: what is in the image, any people or objects, the setting, and the overall mood. "
    "Do not use markdown formatting."
)

ALLOWED_TYPES = ["image/png", "image/jpeg", "image/jpg", "image/webp"]


# ─────────────────────────────────────────────
# IMAGE → RAW BYTES (for the Gemini API)
# ─────────────────────────────────────────────

def image_to_bytes(file) -> tuple[bytes, str]:
    """Read an uploaded file and return (raw_bytes, mime_type)."""
    data = file.read()
    mime = file.type or "image/png"
    return data, mime


def send_to_gemini(raw_data: bytes, mime_type: str, prompt: str) -> str:
    """Send the image + prompt to Gemini and return the text response."""
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=[
            types.Part.from_bytes(data=raw_data, mime_type=mime_type),
            types.Part.from_text(text=prompt),
        ],
    )
    return response.text


# ─────────────────────────────────────────────
# STREAMLIT UI
# ─────────────────────────────────────────────

st.set_page_config(page_title="Image OCR & Description", page_icon="🖼️")
st.title("🖼️ Image OCR & Description Reader")
st.caption(
    "Upload an image to extract its text (OCR) or get a plain-text description. "
    "Powered by Google Gemini (free tier)."
)

# ── Upload ──
uploaded = st.file_uploader(
    "Upload an image (PNG, JPG, or WebP)",
    type=["png", "jpg", "jpeg", "webp"],
)

if uploaded is not None:
    st.image(uploaded, use_container_width=False)

    tab_ocr, tab_desc = st.tabs(["📄 Extract Text (OCR)", "📝 Describe Image"])

    with tab_ocr:
        if st.button("Extract Text", type="primary"):
            with st.spinner("Reading text from image..."):
                raw, mime = image_to_bytes(uploaded)
                result = send_to_gemini(raw, mime, OCR_PROMPT)
            st.success("Text extracted!")
            st.code(result, language="text")
            # Download button so users can save the result
            st.download_button(
                "Download as .txt",
                data=result,
                file_name="extracted_text.txt",
                mime="text/plain",
            )

    with tab_desc:
        if st.button("Describe Image", type="primary"):
            with st.spinner("Generating description..."):
                raw, mime = image_to_bytes(uploaded)
                result = send_to_gemini(raw, mime, DESCRIBE_PROMPT)
            st.success("Description ready!")
            st.write(result)

st.sidebar.markdown(
    "## About\n"
    "Built for **TXON AI Engineer Internship – Task 03**\n\n"
    "Uses the Gemini vision model to extract text or describe images."
)
