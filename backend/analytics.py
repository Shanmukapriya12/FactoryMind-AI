import os


UPLOAD_FOLDER = "uploads"


def get_total_documents():
    """
    Returns total uploaded documents.
    """

    if not os.path.exists(UPLOAD_FOLDER):
        return 0

    files = [
        f for f in os.listdir(UPLOAD_FOLDER)
        if os.path.isfile(os.path.join(UPLOAD_FOLDER, f))
    ]

    return len(files)


def get_document_types():
    """
    Returns number of PDF, DOCX and XLSX files.
    """

    pdf = 0
    docx = 0
    excel = 0

    if not os.path.exists(UPLOAD_FOLDER):
        return pdf, docx, excel

    for file in os.listdir(UPLOAD_FOLDER):

        if file.lower().endswith(".pdf"):
            pdf += 1

        elif file.lower().endswith(".docx"):
            docx += 1

        elif file.lower().endswith(".xlsx"):
            excel += 1

    return pdf, docx, excel


def get_upload_history():
    """
    Returns uploaded file names.
    """

    if not os.path.exists(UPLOAD_FOLDER):
        return []

    files = [
        f for f in os.listdir(UPLOAD_FOLDER)
        if os.path.isfile(os.path.join(UPLOAD_FOLDER, f))
    ]

    return sorted(files, reverse=True)