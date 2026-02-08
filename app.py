import streamlit as st
from summarizer import get_website_text, summarize_text

st.set_page_config(page_title="Website Summarizer", page_icon="")

st.title("AI Website Summarizer")
st.write("Paste a website URL and get an summary .")

url = st.text_input("Enter Website URL")

if st.button("Summarize"):
    if url:
        with st.spinner("Analyzing website..."):
            try:
                text = get_website_text(url)
                summary = summarize_text(text)
                st.success("Summary Ready!")
                st.subheader("Summary")
                st.write(summary)
            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.warning("Please enter a URL")
