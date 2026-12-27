# Report cards page

import streamlit as st

from class_data import get_class_averages, get_position, get_students_or_stop, page_heading
from report_card import build_card, build_download, suggest_remark

students = get_students_or_stop("Report cards")
page_heading("Report cards", "Choose a student, write a remark, then download the card to print.")

left, right = st.columns([2, 5], gap="large")
with left:
    number = st.selectbox("Student", range(len(students)), format_func=lambda i: students[i]["name"])
    student = students[number]

    # Remarks are saved, so they are still here after visiting another page
    key = f"remark_{number}_{student['name']}_{student['total']}"
    saved = st.session_state.remarks.get(key, suggest_remark(student))
    if key not in st.session_state:
        st.session_state[key] = saved
    remark = st.text_area("Teacher's remark", key=key, max_chars=200, height=140)
    st.session_state.remarks[key] = remark

card = build_card(
    student, get_class_averages(students), get_position(student, students), len(students),
    st.session_state.school, st.session_state.class_name, remark,
)
right.html(card)
with left:
    st.download_button(
        "Download report card", build_download(card, student["name"]),
        f"report_card_{number + 1}.html", "text/html", type="primary",
    )
    st.caption("Open the downloaded file and press Ctrl + P to print it or save it as a PDF.")
