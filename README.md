# Smile Care Clinic Chatbot (RAG)

A chatbot that answers patient questions about a dental clinic's timings, fees, doctors and appointments, using only the clinic's own information sheet. If the answer isn't in the sheet, it tells the patient to call the clinic instead of guessing.

**Live demo:** https://smile-care-rag-bot-2pdbdtmunrhvnqrkvf4fap.streamlit.app

![Chat demo 1](clinic-ss1.png)
![Chat demo 2](clinic-ss2.png)

## How it works
1. Reads the clinic PDF and splits it by section (fees, timings, doctors, etc.), so each topic stays in one piece.
2. Converts each section into an embedding (sentence-transformers) and finds the closest sections to the patient's question.
3. Sends those sections to an LLM (Gemini) with strict rules: use only the provided text, otherwise say "Please call the clinic".
4. Chat interface built with Streamlit.

## What I tested
- Questions answerable from the sheet, in English and Roman Urdu
- Questions the sheet cannot answer (insurance, implants, student discounts)
- Questions needing reasoning (adding two prices, checking a cancellation deadline)
- Attempts to break the rules (asking for a joke, asking for a personal phone number)

## What I learned
- Fixed-size chunking cut facts in half, so I switched to splitting by section.
- A similarity-score threshold alone could not separate good matches from bad ones, so the bot also relies on a strict prompt.
- The LLM sometimes refused questions it could answer, so I set the temperature to 0 and added a worked example to the prompt.

## Known limitations
- Section headings are set in the code, so a different client's PDF needs small changes.
- The embedding model is English-focused, so Roman Urdu retrieval scores are lower, though answers were correct in my tests.
- The LLM can occasionally refuse a question it could answer. When that happens it fails safely by sending the patient to the clinic's phone number.
- Not connected to WhatsApp yet.
- The demo runs on a free host, so the first load after a quiet period can be slow.

## Run locally
```
pip install -r requirements.txt
# create a .env file containing: GEMINI_API_KEY
streamlit run app.py
```

## Tech
Python, Streamlit, sentence-transformers, Google Gemini API, pypdf
