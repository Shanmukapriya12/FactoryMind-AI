import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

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

    # Retrieve best matching chunk
    best_chunk = retrieve_best_chunk(chunks, question)

    # If nothing relevant is found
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