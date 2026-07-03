import streamlit as st


def show_settings():

    st.title("⚙ Settings")

    st.markdown("---")

    st.write("Theme")

    st.selectbox(
        "Choose Theme",
        [
            "Light",
            "Dark"
        ]
    )

    st.success("More settings coming soon.")