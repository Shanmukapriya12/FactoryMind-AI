import re


def split_into_chunks(text, chunk_size=800):
    """
    Split the document into small chunks.
    """

    text = re.sub(r"\s+", " ", text)

    chunks = []

    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i + chunk_size])

    return chunks


def retrieve_best_chunk(chunks, question):
    """
    Retrieve the chunk that best matches the user's question.
    """

    question_words = question.lower().split()

    best_chunk = ""
    best_score = 0

    for chunk in chunks:

        score = 0
        lower_chunk = chunk.lower()

        for word in question_words:

            if word in lower_chunk:
                score += 1

        if score > best_score:
            best_score = score
            best_chunk = chunk

    return best_chunk