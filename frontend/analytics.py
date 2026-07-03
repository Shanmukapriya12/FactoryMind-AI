import streamlit as st
import os
import matplotlib.pyplot as plt


def show_analytics():

    st.title("📊 FactoryMind Analytics")

    st.markdown("---")

    upload_folder = "uploads"

    if not os.path.exists(upload_folder):

        st.warning("Uploads folder not found.")

        return

    files = os.listdir(upload_folder)

    total = len(files)

    pdf = 0
    docx = 0
    excel = 0

    total_size = 0

    latest_file = "None"

    latest_time = 0

    for file in files:

        path = os.path.join(upload_folder, file)

        total_size += os.path.getsize(path)

        if os.path.getmtime(path) > latest_time:

            latest_time = os.path.getmtime(path)

            latest_file = file

        if file.endswith(".pdf"):

            pdf += 1

        elif file.endswith(".docx"):

            docx += 1

        elif file.endswith(".xlsx"):

            excel += 1

    storage = total_size / (1024 * 1024)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("📄 Total", total)

    col2.metric("📕 PDFs", pdf)

    col3.metric("📘 Word", docx)

    col4.metric("📗 Excel", excel)

    st.markdown("---")

    st.subheader("📦 Storage Used")

    st.info(f"{storage:.2f} MB")

    st.subheader("📄 Latest Upload")

    st.success(latest_file)

    st.subheader("⚡ AI Status")

    st.success("🟢 Online")

    st.markdown("---")

    st.subheader("📈 File Distribution")

    labels = ["PDF", "Word", "Excel"]

    values = [pdf, docx, excel]

    fig, ax = plt.subplots()

    ax.pie(
        values,
        labels=labels,
        autopct="%1.1f%%",
        startangle=90
    )

    ax.axis("equal")

    st.pyplot(fig)