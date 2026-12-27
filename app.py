# Student Grade Analyzer - a website for class teachers
# Start it with: python -m streamlit run app.py
# This file sets up the menu, the style and the footer. Each page is in the views folder.

import streamlit as st

from class_data import FOLDER, start_session
from report_card import CARD_CSS

GITHUB_LINK = "https://github.com/chamodiwasala/student-grade-analyzer"

st.set_page_config(page_title="Student Grade Analyzer", page_icon="📘", layout="wide")
css = (FOLDER / "style.css").read_text(encoding="utf-8")
st.html(f"<style>{CARD_CSS}{css}</style>")
st.logo(str(FOLDER / "logo.svg"), size="large")
start_session()

page = st.navigation(
    [
        st.Page("views/home.py", title="Home", default=True),
        st.Page("views/marks.py", title="Enter marks"),
        st.Page("views/results.py", title="Class results"),
        st.Page("views/cards.py", title="Report cards"),
    ],
    position="top",
)

# Remember which page was open, so a page can tell when it has just been opened
st.session_state.page_changed = st.session_state.get("last_page") != page.title
st.session_state.last_page = page.title

page.run()

st.html(
    '<footer class="footer"><div><b>Student Grade Analyzer</b>'
    "<p>Built with Python and Streamlit. Marks are not saved after you close or refresh the page.</p></div>"
    f'<a href="{GITHUB_LINK}" target="_blank" rel="noopener">View the code on GitHub</a></footer>'
)
