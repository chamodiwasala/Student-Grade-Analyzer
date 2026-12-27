# Class results page

from html import escape

import pandas as pd
import streamlit as st

from class_data import (
    PASS_MARK, get_class_averages, get_position, get_students_or_stop,
    grade_chart, page_heading, subject_chart,
)

students = get_students_or_stop("Class results")
class_averages = get_class_averages(students)
class_average = sum(s["average"] for s in students) / len(students)
passed = sum(s["status"] == "PASS" for s in students)
ranked = sorted(students, key=lambda s: s["average"], reverse=True)
weakest_subject = min(class_averages, key=class_averages.get)

page_heading(
    f"{passed} of {len(students)} students passed every subject",
    f"The class average is {class_average:.1f}. {ranked[0]['name']} has the highest average, "
    f"{ranked[0]['average']:.1f}. {weakest_subject} has the lowest class average, "
    f"{class_averages[weakest_subject]:.1f}.",
)

left, right = st.columns([3, 2], gap="large")
with left:
    st.subheader("Average mark by subject")
    st.altair_chart(subject_chart(class_averages))
    st.caption(f"The dashed red line is the pass mark, {PASS_MARK}.")
with right:
    st.subheader("Students at each grade")
    st.altair_chart(grade_chart(students))
    st.caption("Based on each student's average mark.")

st.subheader("Who needs support")
support = ""
for student in reversed(ranked):
    if student["failed_subjects"]:
        failed = ", ".join(f"{s} ({student['marks'][s]:g})" for s in student["failed_subjects"])
        support += f'<div class="support"><b>{escape(student["name"])}</b><span>Below {PASS_MARK} in {escape(failed)}</span></div>'
if support:
    st.html(support)
else:
    st.success("Every student passed every subject.")

st.subheader("Full results")
rows = []
for student in ranked:
    rows.append({
        "Position": get_position(student, students),
        "Student": student["name"],
        **student["marks"],
        "Total": student["total"],
        "Average": round(student["average"], 1),
        "Grade": student["grade"],
        "Result": student["status"].capitalize(),
    })
results = pd.DataFrame(rows)
st.dataframe(results, hide_index=True, width="stretch")
st.download_button("Download results", results.to_csv(index=False).encode("utf-8-sig"), "class_results.csv", "text/csv")
