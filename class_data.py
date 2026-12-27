# Functions and saved data shared by all the pages

from html import escape
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

from grade_analyzer import PASS_MARK, analyze_student

FOLDER = Path(__file__).parent
BLUE = "#2F5DA8"
RED = "#C8102E"
INK = "#14213D"


def load_sample():
    """Read the made-up sample class."""
    return pd.read_csv(FOLDER / "sample_marks.csv").astype({"Student": str})


def start_session():
    """Set the starting data the first time someone opens the website."""
    if "marks" not in st.session_state:
        st.session_state.marks = load_sample()    # the newest marks
        st.session_state.table = load_sample()    # what the editor started from
        st.session_state.version = 0
        st.session_state.is_sample = True
        st.session_state.school = "Lakeside College"
        st.session_state.class_name = "Grade 10 B, Term 1"
        st.session_state.remarks = {}


def clean_table(table):
    """Check a marks table from a CSV file. Returns (table, error message)."""
    table = table.dropna(how="all")
    table.columns = [str(column).strip() for column in table.columns]
    if "Student" not in table.columns or len(table.columns) < 2:
        return None, "The file needs a column named Student and at least one subject column."
    if table.empty:
        return None, "The file has no students. Add one row for each student."

    table["Student"] = table["Student"].fillna("").astype(str).str.strip()
    for subject in table.columns.drop("Student"):
        numbers = pd.to_numeric(table[subject], errors="coerce")
        not_a_number = numbers.isna() & table[subject].notna()
        out_of_range = (numbers < 0) | (numbers > 100)
        if not_a_number.any() or out_of_range.any():
            return None, f"Check the {subject} column. Every mark must be a number from 0 to 100."
        table[subject] = numbers.astype(float)
    return table[["Student"] + [c for c in table.columns if c != "Student"]], None


def show_table(table):
    """Put a new table in the marks editor."""
    st.session_state.table = table.reset_index(drop=True)
    st.session_state.marks = st.session_state.table
    st.session_state.version += 1  # a new key makes the editor start fresh


def analyze_class(table):
    """Analyze every complete row. Returns (students, names with missing marks)."""
    students = []
    incomplete = []
    for row in table.to_dict("records"):
        name = row.pop("Student")
        name = "" if pd.isna(name) else str(name).strip()
        has_marks = [not pd.isna(mark) for mark in row.values()]
        if name and all(has_marks):
            students.append(analyze_student(name, row))
        elif name or any(has_marks):
            incomplete.append(name or "a row with no name")
    return students, incomplete


def get_position(student, students):
    """1 is the highest average. Students with equal averages share a position."""
    return 1 + sum(other["average"] > student["average"] for other in students)


def subject_chart(class_averages):
    """Bar chart of the class average in each subject."""
    data = pd.DataFrame(class_averages.items(), columns=["Subject", "Average"])
    base = alt.Chart(data).encode(
        y=alt.Y("Subject:N", sort="-x", title=None, axis=alt.Axis(ticks=False, domain=False, labelLimit=140)),
        x=alt.X("Average:Q", title=None, scale=alt.Scale(domain=[0, 100]), axis=alt.Axis(values=[0, 25, 50, 75, 100], gridColor="#DCE4F0", domain=False, ticks=False)),
        tooltip=["Subject", alt.Tooltip("Average:Q", format=".1f")],
    )
    bars = base.mark_bar(color=BLUE, size=20, cornerRadiusEnd=4)
    labels = base.mark_text(align="left", dx=6, color=INK, fontSize=13).encode(text=alt.Text("Average:Q", format=".1f"))
    pass_line = alt.Chart(pd.DataFrame({"x": [PASS_MARK]})).mark_rule(color=RED, strokeWidth=2, strokeDash=[5, 4]).encode(x="x:Q", tooltip=alt.value(f"Pass mark: {PASS_MARK}"))
    chart = bars + labels + pass_line
    return chart.properties(height=44 * len(data) + 30).configure_view(strokeWidth=0).configure_axis(labelColor=INK, labelFontSize=13)


def grade_chart(students):
    """Column chart of how many students got each grade."""
    counts = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}
    for student in students:
        counts[student["grade"]] += 1
    data = pd.DataFrame(counts.items(), columns=["Grade", "Students"])
    base = alt.Chart(data).encode(
        x=alt.X("Grade:N", sort=None, title=None, axis=alt.Axis(labelAngle=0, ticks=False, domainColor="#9FB0CB")),
        y=alt.Y("Students:Q", title=None, axis=None),
        tooltip=["Grade", "Students"],
    )
    bars = base.mark_bar(color=BLUE, size=34, cornerRadiusEnd=4)
    labels = base.mark_text(dy=-10, color=INK, fontSize=13).encode(text="Students:Q")
    return (bars + labels).properties(height=250).configure_view(strokeWidth=0).configure_axis(labelColor=INK, labelFontSize=14)


def get_class_averages(students):
    """Return {subject: class average}."""
    averages = {}
    for subject in students[0]["marks"]:
        averages[subject] = sum(s["marks"][subject] for s in students) / len(students)
    return averages


def page_heading(title, text):
    """Show the dark band at the top of a page."""
    class_line = escape(f"{st.session_state.school}, {st.session_state.class_name}")
    st.html(f'<div class="band"><p>{class_line}</p><h1>{escape(title)}</h1><p class="detail">{escape(text)}</p></div>')
    if st.session_state.is_sample:
        st.caption("You are looking at a made-up sample class.")


def get_students_or_stop(title):
    """Return the analyzed students, or ask for marks if there are none."""
    students, incomplete = analyze_class(st.session_state.marks)
    if not students:
        page_heading(title, "There are no complete marks yet.")
        st.page_link("views/marks.py", label="Enter marks")
        st.stop()
    return students
