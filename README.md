# TXON Task 03 - Image Description & OCR Reader App

A Streamlit web app that accepts image uploads (PNG, JPG, WebP) and does two things with Google's Gemini vision model (free tier):

- **Extract Text (OCR)** — pulls all visible text out of the image, in original order, with a download button.
- **Describe Image** — generates a clean 3-4 sentence plain-text description of what's in the image.

## Setup

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Get a free API key from [Google AI Studio](https://aistudio.google.com/apikey)

3. Set your key — either way:
   - **Option A (easiest):** copy `.env.example` to `.env`, paste your key in:
     ```
     GEMINI_API_KEY=your_key_here
     ```
   - **Option B:** set the environment variable:
     ```
     # Windows (cmd)
     set GEMINI_API_KEY=your_key

     # PowerShell
     $env:GEMINI_API_KEY="your_key"
     ```

## Run

```
streamlit run app.py
```

Your browser opens at `http://localhost:8501`. Upload an image, then click **Extract Text** or **Describe Image**.

## Tech stack

Python, Streamlit, Google AI Studio (Gemini 3.8 Flash vision API)

## Optional: deploy free

This app can be deployed for free on Streamlit Community Cloud — upload the repo, set `GEMINI_API_KEY` as a secret, done.
