import os
import streamlit as st
from dotenv import load_dotenv
import google.generativeai as genai

from backend.rag import split_into_chunks, retrieve_best_chunk

# Load .env (works locally)
load_dotenv()

# Get API Key
API_KEY = os.getenv("GEMINI_API_KEY")

# If deployed on Streamlit Cloud
if not API_KEY:
    API_KEY = st.secrets["GEMINI_API_KEY"]

# Configure Gemini
genai.configure(api_key=API_KEY)

# Load Gemini model
model = genai.GenerativeModel("gemini-2.5-flash")


def ask_gemini(document_text, question):
    """
    Uses a simple RAG approach:
    1. Split the document into chunks.
    2. Find the most relevant chunk.
    3. Send only that chunk to Gemini.
    """

    # Split document
    chunks = split_into_chunks(document_text)

    # Retrieve best chunk
    best_chunk = retrieve_best_chunk(chunks, question)

    # No matching content
    if not best_chunk.strip():
        return "I couldn't find that information in the uploaded document."

    prompt = f"""
You are FactoryMind AI.

Answer ONLY using the retrieved document section.

If the answer is not available in the retrieved section, reply exactly:

"I couldn't find that information in the uploaded document."

=========================
RETRIEVED DOCUMENT SECTION
=========================

{best_chunk}

=========================
QUESTION
=========================

{question}
"""

    response = model.generate_content(prompt)

    return response.text