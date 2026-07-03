import streamlit as st

from backend.database import (
    save_chat,
    get_chat_history
)

from backend.gemini_ai import ask_gemini


def show_chat():

    st.title("🤖 FactoryMind AI Chat")

    st.markdown("---")

    # Store conversation
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Show old conversation
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

    # User input
    prompt = st.chat_input("Ask about your uploaded document...")

    if prompt:

        # Show user message
        st.session_state.messages.append(
            {
                "role": "user",
                "content": prompt
            }
        )

        with st.chat_message("user"):

            st.markdown(prompt)

        # AI response
        with st.chat_message("assistant"):

            with st.spinner("FactoryMind AI is thinking..."):

                if "document_text" in st.session_state and st.session_state.document_text.strip():

                    answer = ask_gemini(
                        st.session_state.document_text,
                        prompt
                    )
                    save_chat(
                        prompt,
                        answer
                    )

                else:

                    answer = "⚠ Please upload a document first."

                st.markdown(answer)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

    st.markdown("---")
    st.subheader("🕒 Previous Chats")

    history = get_chat_history()

    if history:

        for question, answer, chat_time in history:

            with st.expander(chat_time):

                st.write("👤", question)

                st.write("🤖", answer)

    else:

        st.info("No previous chats.")

    # Clear chat button
    if st.button("🗑 Clear Chat"):

        st.session_state.messages = []

        st.rerun()