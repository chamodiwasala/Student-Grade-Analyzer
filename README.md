# Student Grade Analyzer

A Python website that helps a class teacher turn term marks into class results and printable report cards. Built with Streamlit. A simple console version is included.

## Features

- Enter marks in a table, or upload a CSV file from Excel or Google Sheets
- Total, average, grade, position and pass/fail result for each student
- Charts of subject averages and grades across the class
- A list of students who need support, and in which subjects
- A report card for each student with a teacher's remark, ready to print
- Download the full class results as a CSV file
- Choose your own subjects

The app opens with a made-up sample class.

## Grading

| Mark | Grade |
|------|-------|
| 75-100 | A |
| 65 to below 75 | B |
| 55 to below 65 | C |
| 40 to below 55 | D |
| Below 40 | F |

A student passes only if every subject mark is 40 or more.

## How to run

You need Python 3.

**Web app**

```
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

**Console version** (no extra packages needed)

```
python grade_analyzer.py
```

## Files

| File | Purpose |
|------|---------|
| `app.py` | Starts the website: menu, style and footer |
| `views/` | The pages: home, enter marks, class results, report cards |
| `class_data.py` | Functions and data shared by the pages |
| `grade_analyzer.py` | Calculations and the console version |
| `report_card.py` | Builds the report cards |
| `style.css`, `.streamlit/config.toml`, `logo.svg` | Colours, fonts, layout and logo |
| `sample_marks.csv` | The made-up sample class |

## Python concepts used

Variables, data types, conditionals, loops, functions, lists and dictionaries.
