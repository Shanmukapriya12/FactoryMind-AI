import os

from backend.pdf_reader import read_pdf
from backend.docx_reader import read_docx
from backend.excel_reader import read_excel


UPLOAD_FOLDER = "uploads"


def search_documents(keyword):

    results = []

    if not os.path.exists(UPLOAD_FOLDER):
        return results

    keyword = keyword.lower()

    for file in os.listdir(UPLOAD_FOLDER):

        file_path = os.path.join(UPLOAD_FOLDER, file)

        text = ""

        try:

            if file.endswith(".pdf"):

                text = read_pdf(file_path)

            elif file.endswith(".docx"):

                text = read_docx(file_path)

            elif file.endswith(".xlsx"):

                text = read_excel(file_path)

            else:

                continue

            if keyword in text.lower():

                index = text.lower().find(keyword)

                start = max(0, index - 60)

                end = min(len(text), index + 120)

                snippet = text[start:end]

                results.append(
                    {
                        "file": file,
                        "snippet": snippet
                    }
                )

        except Exception:

            continue

    return results