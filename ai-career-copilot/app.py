import streamlit as st

from rag_pipeline import generate_answer, search_jobs, setup_db


def init_db() -> None:
    """Initialize the FAISS database and store state."""
    if "db_ready" not in st.session_state or not st.session_state.db_ready:
        setup_db()
        st.session_state.db_ready = True


def main() -> None:
    st.set_page_config(page_title="AI Career Copilot", page_icon="🤖")
    st.title("AI Career Copilot")

    st.markdown(
        "Use this tool to explore job descriptions and get tailored responses based on your skills or questions."
    )

    init_col, _ = st.columns([1, 3])
    with init_col:
        if st.button("Initialize database"):
            with st.spinner("Building embeddings and FAISS index..."):
                try:
                    init_db()
                    st.success("Database initialized successfully!")
                except Exception as e:
                    st.error(f"Initialization failed: {e}")

    query = st.text_input("Enter your skill set or question", key="query")

    if st.button("Search"):
        if not query.strip():
            st.warning("Please provide a query to search.")
        else:
            if not st.session_state.get("db_ready"):
                st.error("Database is not initialized. Click 'Initialize database' first.")
            else:
                matches = search_jobs(query, top_k=3)

                st.subheader("Top Matching Jobs")
                if matches:
                    for match in matches:
                        st.markdown(f"**{match['title']}**")
                        st.write(match.get("skills", ""))
                        st.markdown(f"*Similarity score:* {match['score']:.3f}")
                        st.write("---")
                else:
                    st.write("No matching jobs found.")

                analysis = generate_answer(query, matches)
                st.subheader("AI Analysis")
                st.write(analysis)


if __name__ == "__main__":
    main()
