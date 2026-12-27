# Enter marks page

import pandas as pd
import streamlit as st

from class_data import FOLDER, analyze_class, clean_table, page_heading, show_table

# When someone comes back to this page, continue from the newest marks
if st.session_state.page_changed:
    show_table(st.session_state.marks)

page_heading("Enter marks", "Type the marks for your class, or upload them from a spreadsheet.")

if "school_box" not in st.session_state:
    st.session_state.school_box = st.session_state.school
    st.session_state.class_box = st.session_state.class_name


def save_details():
    st.session_state.school = st.session_state.school_box
    st.session_state.class_name = st.session_state.class_box


left, right = st.columns(2)
left.text_input("School", key="school_box", max_chars=60, on_change=save_details)
right.text_input("Class and term", key="class_box", max_chars=60, on_change=save_details)

st.subheader("Marks")
st.write("Click a cell to change it. Click the empty last row to add another student.")
table = st.session_state.table
columns = {"Student": st.column_config.TextColumn("Student", width="medium")}
for subject in table.columns.drop("Student"):
    columns[subject] = st.column_config.NumberColumn(subject, min_value=0, max_value=100, format="%g")
edited = st.data_editor(
    table, column_config=columns, num_rows="dynamic", hide_index=True,
    width="stretch", key=f"editor_{st.session_state.version}",
)
st.session_state.marks = edited  # saved so the other pages can use it

students, incomplete = analyze_class(edited)
if incomplete:
    st.warning(f"Not included until complete: {', '.join(incomplete)}. Fill in the name and every mark.")
if students:
    st.page_link("views/results.py", label=f"See results for {len(students)} students")

if st.session_state.is_sample:
    clear = st.button("Start my own class", type="primary")
else:
    clear = st.button("Clear all marks")
if clear:
    st.session_state.is_sample = False
    blank_rows = pd.DataFrame(index=range(10), columns=table.columns, dtype=float)
    show_table(blank_rows.astype({"Student": object}))
    st.rerun()

with st.expander("Change the subjects"):
    with st.form("subjects"):
        text = st.text_input("Subjects, separated by commas", ", ".join(table.columns.drop("Student")))
        if st.form_submit_button("Update subjects"):
            subjects = []
            for part in text.split(","):
                if part.strip() and part.strip() != "Student" and part.strip() not in subjects:
                    subjects.append(part.strip())
            if subjects:
                new_table = edited.reindex(columns=["Student"] + subjects)
                show_table(new_table.astype({subject: float for subject in subjects}))
                st.rerun()
            else:
                st.error("Enter at least one subject.")

with st.expander("Upload marks from Excel or Google Sheets"):
    st.write("Save your sheet as a CSV file. The first column must be named Student, with one column for each subject.")
    st.download_button("Download an example file", (FOLDER / "sample_marks.csv").read_bytes(), "example_marks.csv", "text/csv")
    upload = st.file_uploader("CSV file", type="csv")
    if upload and st.button("Use this file"):
        try:
            new_table, error = clean_table(pd.read_csv(upload, encoding="utf-8-sig"))
        except (ValueError, pd.errors.ParserError):
            new_table, error = None, "This file could not be read. Save it again as CSV UTF-8, then upload it."
        if error:
            st.error(error)
        else:
            st.session_state.is_sample = False
            show_table(new_table)
            st.rerun()
