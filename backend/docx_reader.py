from docx import Document


def read_docx(file_path):
    """
    Reads a Word document and returns all text.
    """

    document = Document(file_path)

    text = ""

    for paragraph in document.paragraphs:
        text += paragraph.text + "\n"

    return text