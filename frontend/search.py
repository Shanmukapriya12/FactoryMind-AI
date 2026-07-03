import streamlit as st

from backend.search_engine import search_documents


def show_search():

    st.title("🔍 Smart Document Search")

    st.markdown("---")

    keyword = st.text_input(
        "Search inside all uploaded documents"
    )

    if st.button("Search"):

        if keyword.strip() == "":

            st.warning("Please enter a keyword.")

        else:

            results = search_documents(keyword)

            if results:

                st.success(
                    f"Found {len(results)} matching document(s)"
                )

                for item in results:

                    with st.expander(item["file"]):

                        st.write(item["snippet"])

            else:

                st.error("No results found.")