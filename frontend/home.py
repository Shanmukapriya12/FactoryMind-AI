import streamlit as st

from backend.file_handler import save_uploaded_file
from backend.pdf_reader import read_pdf
from backend.docx_reader import read_docx
from backend.excel_reader import read_excel
from backend.gemini_ai import ask_gemini
from backend.analytics import get_total_documents
from backend.database import save_document



def show_home():

    st.title("🏭 FactoryMind AI")
    st.caption("One AI Brain for Every Industrial Document")

    st.markdown("---")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("📄 Documents", get_total_documents())

    with col2:
        st.metric(
            "🤖 AI Queries",
            st.session_state.get("query_count", 0)
        )

    with col3:
        st.metric(
            "📚 Characters",
            len(st.session_state.get("document_text", ""))
        )

    with col4:
        st.metric("⚙ Status", "Ready")

    st.markdown("---")

    st.subheader("📂 Upload Industrial Documents")

    uploaded_file = st.file_uploader(
        "Choose a file",
        type=["pdf", "docx", "xlsx"]
    )

    extracted_text = ""

    if uploaded_file:

        file_path = save_uploaded_file(uploaded_file)
        save_document(
            uploaded_file.name,
            uploaded_file.name.split(".")[-1].upper()
        )

        st.success("✅ File uploaded successfully!")

        st.write("Saved Location:")
        st.code(file_path)

        # Read file
        if uploaded_file.name.endswith(".pdf"):
            extracted_text = read_pdf(file_path)

        elif uploaded_file.name.endswith(".docx"):
            extracted_text = read_docx(file_path)

        elif uploaded_file.name.endswith(".xlsx"):
            extracted_text = read_excel(file_path)

        # Store document in session
        st.session_state.document_text = extracted_text

        st.write("Characters extracted:", len(extracted_text))

        if extracted_text.strip():

            with st.expander("📄 View Extracted Text"):
                st.text_area(
                    "Document Content",
                    extracted_text,
                    height=350
                )

        else:
            st.warning("⚠ No text could be extracted.")

    st.markdown("---")

    st.subheader("🤖 AI Assistant")

    question = st.text_input(
        "Ask a question about the uploaded document"
    )

    if st.button("Ask AI"):

        if "document_text" not in st.session_state:
            st.warning("Please upload a document first.")

        elif question.strip() == "":
            st.warning("Please enter a question.")

        else:

            with st.spinner("Gemini is thinking..."):

                try:

                    answer = ask_gemini(
                        st.session_state.document_text,
                        question
                    )

                    # Increase AI Query Count
                    if "query_count" not in st.session_state:
                        st.session_state.query_count = 0

                    st.session_state.query_count += 1

                    st.success("🤖 AI Answer")

                    st.write(answer)

                except Exception as e:

                    st.error("Gemini Error")

                    st.code(str(e))

    st.markdown("---")

    st.success("🚀 FactoryMind AI - Version 7")