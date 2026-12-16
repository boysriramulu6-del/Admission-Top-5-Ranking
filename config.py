"""Project configuration and student details."""

STUDENT_DETAILS = {
    "Roll Number": "26TEU08R152",
    "Name": "TALARI SUHAS",
    "Project ID": "S06-D05",
    "Project Title": "Admission Top 5: Highest-Ranked Applicants",
    "Difficulty": "Medium",
    "Module": "S06 Ranking",
    "Domain": "Admissions",
}

TOP_N = 5

# Weights used to compute the final admission score (must add up to 1.0)
WEIGHTS = {
    "entrance": 0.50,
    "academics": 0.30,
    "interview": 0.10,
    "extracurricular": 0.10,
}
