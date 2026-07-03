import streamlit as st
from streamlit_option_menu import option_menu

from frontend.home import show_home
from frontend.documents import show_documents
from frontend.chat import show_chat
from frontend.analytics import show_analytics
from frontend.settings import show_settings
from backend.database import create_database
from frontend.search import show_search

create_database()

st.set_page_config(
    page_title="FactoryMind AI",
    page_icon="🏭",
    layout="wide"
)


with st.sidebar:

    selected = option_menu(
        "🏭 FactoryMind AI",
        [
            "Home",
            "Documents",
            "AI Chat",
            "Analytics",
            "Search",
            "Settings"
        ],
        icons=[
            "house",
            "folder",
            "robot",
            "bar-chart",
            "search",
            "gear"
        ],
        default_index=0
    )


if selected == "Home":

    show_home()

elif selected == "Documents":

    show_documents()

elif selected == "AI Chat":

    show_chat()

elif selected == "Analytics":

    show_analytics()

elif selected == "Settings":

    show_settings()
elif selected == "Search":

    show_search()