# Builds the report card as HTML. The same card is shown in the app
# and saved in the file that the teacher downloads.

from html import escape

from grade_analyzer import get_grade

CARD_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Caveat:wght@600&family=Figtree:wght@400;600&family=Zilla+Slab:wght@600&display=swap');
.card {
  position: relative; box-sizing: border-box; max-width: 720px;
  background: #FFFFFF; color: #14213D; border: 1px solid #C9D5E8;
  padding: 2rem 2rem 2rem 4.5rem;
  font-family: Figtree, 'Segoe UI', sans-serif; font-size: 1rem;
}
.card::before {
  content: ''; position: absolute; top: 0; bottom: 0; left: 3rem;
  border-left: 2px solid #E58A98;
}
.card .top { display: flex; justify-content: space-between; gap: 1rem; }
.card h2 {
  font-family: 'Zilla Slab', Georgia, serif; font-size: 1.9rem;
  font-weight: 600; line-height: 1.15; margin: .3rem 0; padding: 0;
}
.card p { margin: 0; }
.card .quiet { color: #46546E; }
.card .circle {
  flex: none; width: 5.2rem; height: 4.8rem; display: grid; place-items: center;
  color: #C8102E; border: 3px solid #C8102E;
  border-radius: 52% 48% 55% 45% / 48% 55% 45% 52%; transform: rotate(-7deg);
  font-family: Caveat, 'Segoe Print', cursive; font-size: 3.4rem; line-height: 1;
}
.card table { width: 100%; border-collapse: collapse; margin: 1.3rem 0 1.1rem; }
.card th, .card td {
  border: 0; border-bottom: 1px solid #BCD0EC; padding: .55rem .4rem;
  text-align: right; font-variant-numeric: tabular-nums;
}
.card th { font-weight: 600; color: #46546E; }
.card th:first-child, .card td:first-child { text-align: left; padding-left: 0; }
.card .low { color: #C8102E; font-weight: 600; }
.card .remark {
  color: #C8102E; font-family: Caveat, 'Segoe Print', cursive;
  font-size: 1.6rem; line-height: 1.25; margin-top: 1rem; overflow-wrap: anywhere;
}
@media (max-width: 520px) {
  .card { padding: 1.3rem 1rem 1.3rem 2rem; }
  .card::before { left: 1.1rem; }
  .card h2 { font-size: 1.5rem; }
}
@media print { .card { border: 0; } * { print-color-adjust: exact; } }
"""


def suggest_remark(student):
    """Write a first remark that the teacher can change."""
    marks = student["marks"]
    best = max(marks, key=marks.get)
    weakest = min(marks, key=marks.get)
    if student["failed_subjects"]:
        return f"Good effort in {best}. Needs extra help with {', '.join(student['failed_subjects'])}."
    if student["average"] >= 75:
        return f"Excellent work, especially in {best}. Keep it up!"
    if best == weakest:
        return f"Steady work in {best}. Keep practising."
    return f"Strong in {best}. More practice in {weakest} will lift the average."


def build_card(student, class_averages, position, class_size, school, class_name, remark):
    """Return the report card for one student as HTML."""
    # escape() makes sure typed text is shown as text, never run as code
    rows = ""
    for subject, mark in student["marks"].items():
        low = ' class="low"' if subject in student["failed_subjects"] else ""
        rows += (
            f"<tr><td>{escape(subject)}</td><td{low}>{mark:g}</td>"
            f"<td{low}>{get_grade(mark)}</td><td>{class_averages[subject]:.1f}</td></tr>"
        )

    full_marks = len(student["marks"]) * 100
    return f"""<div class="card">
<div class="top"><div>
<p class="quiet">{escape(school)}</p>
<h2>{escape(student['name'])}</h2>
<p class="quiet">{escape(class_name)}</p>
</div><div class="circle" role="img" aria-label="Overall grade {student['grade']}">{student['grade']}</div></div>
<table><thead><tr><th>Subject</th><th>Mark</th><th>Grade</th><th>Class average</th></tr></thead>
<tbody>{rows}</tbody></table>
<p><b>{student['status'].capitalize()}</b> with an average of <b>{student['average']:.1f}</b></p>
<p class="quiet">Total {student['total']:g} out of {full_marks}. Position {position} of {class_size}.</p>
<p class="remark">{escape(remark)}</p>
</div>"""


def build_download(card, name):
    """Wrap the card in a full web page so it can be opened and printed."""
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Report card - {escape(name)}</title>
<style>body {{ margin: 1.5rem; }} {CARD_CSS}</style></head>
<body>{card}</body></html>"""
