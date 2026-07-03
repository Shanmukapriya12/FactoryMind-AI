import streamlit as st
import os

from backend.database import (
    get_all_documents,
    delete_document
)


def get_icon(filename):

    ext = filename.split(".")[-1].lower()

    if ext == "pdf":
        return "📕"

    elif ext == "docx":
        return "📘"

    elif ext == "xlsx":
        return "📗"

    elif ext in ["jpg", "jpeg", "png"]:
        return "🖼️"

    return "📄"


def show_documents():

    st.title("📂 Document Library")

    st.markdown("---")

    upload_folder = "uploads"

    documents = get_all_documents()

    if len(documents) == 0:

        st.info("No uploaded documents.")

        return

    # ---------------- Statistics ----------------

    pdf_count = 0
    docx_count = 0
    excel_count = 0

    for doc in documents:

        file = doc[1]

        if file.endswith(".pdf"):
            pdf_count += 1

        elif file.endswith(".docx"):
            docx_count += 1

        elif file.endswith(".xlsx"):
            excel_count += 1

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("📄 Total", len(documents))
    col2.metric("📕 PDFs", pdf_count)
    col3.metric("📘 Word", docx_count)
    col4.metric("📗 Excel", excel_count)

    st.markdown("---")

    # ---------------- Search ----------------

    search = st.text_input("🔍 Search Document")

    # ---------------- Filter ----------------

    option = st.selectbox(

        "Filter",

        [

            "All",

            "PDF",

            "Word",

            "Excel"

        ]

    )

    st.markdown("---")

    # ---------------- Document Cards ----------------

    for doc in documents:

        doc_id = doc[0]
        file = doc[1]
        filetype = doc[2]
        upload_time = doc[3]

        if search.lower() not in file.lower():
            continue

        if option == "PDF" and filetype != "PDF":
            continue

        if option == "Word" and filetype != "DOCX":
            continue

        if option == "Excel" and filetype != "XLSX":
            continue

        file_path = os.path.join(upload_folder, file)

        if os.path.exists(file_path):
            file_size = os.path.getsize(file_path) / 1024
        else:
            file_size = 0

        icon = get_icon(file)

        with st.container():

            col1, col2, col3 = st.columns([6, 1, 1])

            with col1:

                st.markdown(f"## {icon} {file}")

                st.write(f"📦 Size : {file_size:.2f} KB")

                st.write(f"📅 Uploaded : {upload_time}")

            with col2:

                if os.path.exists(file_path):

                    with open(file_path, "rb") as f:

                        st.download_button(

                            "📥",

                            f,

                            file_name=file,

                            key="download_" + str(doc_id)

                        )

            with col3:

                if st.button(

                    "🗑",

                    key="delete_" + str(doc_id)

                ):

                    if os.path.exists(file_path):
                        os.remove(file_path)

                    delete_document(doc_id)

                    st.success(file + " deleted!")

                    st.rerun()

            st.markdown("---")