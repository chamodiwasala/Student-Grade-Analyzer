# Home page

import streamlit as st

from class_data import PASS_MARK, analyze_class, get_class_averages, get_position, load_sample
from report_card import build_card, suggest_remark

# ---------- Top of the page ----------
sample, _ = analyze_class(load_sample())
student = sample[0]
card = build_card(
    student, get_class_averages(sample), get_position(student, sample), len(sample),
    "Lakeside College", "Grade 10 B, Term 1", suggest_remark(student),
)

with st.container(key="hero"):
    left, right = st.columns([6, 5], gap="large", vertical_alignment="center")
    with left:
        st.html(
            "<h1>Turn term marks into finished report cards</h1>"
            "<p>Enter your class marks once. Get every total, grade and position, "
            "see who needs support, and print a report card for each student.</p>"
        )
        with st.container(key="hero_links", horizontal=True):
            st.page_link("views/marks.py", label="Enter marks")
            st.page_link("views/results.py", label="See the sample class")
    right.html(f'<div class="hero-card">{card}</div>')

# ---------- How it works ----------
st.header("How it works")
steps = [
    ("1. Enter the marks", "Type them into a table with your own subjects, or upload a CSV file from Excel or Google Sheets."),
    ("2. Check the class", "Compare subjects, see how grades are spread, and find the students who fell below the pass mark."),
    ("3. Print the cards", "Add your remark to each report card, then download it to print or save as a PDF."),
]
for column, (title, text) in zip(st.columns(3, gap="large"), steps):
    column.html(f'<div class="step"><h3>{title}</h3><p>{text}</p></div>')

# ---------- Grading ----------
left, right = st.columns([2, 3], gap="large")
with left:
    st.header("How grades are given")
    st.write(
        f"The overall grade comes from the student's average mark. "
        f"To pass, a student needs at least {PASS_MARK} in every subject."
    )
grades = [("A", "75 to 100"), ("B", "65 to below 75"), ("C", "55 to below 65"), ("D", "40 to below 55"), ("F", "Below 40")]
rows = "".join(f"<li><b>{grade}</b><span>{marks}</span></li>" for grade, marks in grades)
right.html(f'<ul class="grades">{rows}</ul>')
