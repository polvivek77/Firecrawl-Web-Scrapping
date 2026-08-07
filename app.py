import os
import streamlit as st
import markdown
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from firecrawl import FirecrawlApp

# Load API Key
load_dotenv()
app = FirecrawlApp(api_key=os.getenv("FIRECRAWL_API_KEY"))

st.title("🔥 Firecrawl Web Scraper")

url = st.text_input(
    "Enter Website URL",
    "https://en.wikipedia.org/wiki/Infosys"
)

if st.button("Scrape"):

    result = app.scrape_url(
        url,
        formats=["markdown"]
    )

    # Get markdown
    md = result.markdown

    # Convert markdown to plain text
    html = markdown.markdown(md)
    text = BeautifulSoup(html, "html.parser").get_text()

    st.success("Scraping Completed!")

    tab1, tab2, tab3 = st.tabs(
        ["Markdown", "Rendered", "Plain Text"]
    )

    with tab1:
        st.text_area(
            "Markdown Output",
            md,
            height=400
        )

    with tab2:
        st.markdown(md)

    with tab3:
        st.text_area(
            "Plain Text",
            text,
            height=400
        )