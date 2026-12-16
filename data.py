"""Sample applicant data."""

from applicant import Applicant


def load_applicants():
    rows = [
        ("A001", "Ananya Reddy",    92, 88, 80, 75),
        ("A002", "Rahul Sharma",    85, 91, 78, 60),
        ("A003", "Priya Nair",      95, 90, 85, 82),
        ("A004", "Karthik Rao",     78, 82, 70, 90),
        ("A005", "Sneha Patel",     88, 86, 92, 70),
        ("A006", "Vikram Singh",    91, 79, 75, 68),
        ("A007", "Meera Iyer",      84, 93, 88, 85),
        ("A008", "Arjun Das",       72, 75, 65, 55),
        ("A009", "Divya Menon",     89, 87, 81, 77),
        ("A010", "Rohit Verma",     93, 84, 79, 72),
        ("A011", "Lakshmi Prasad",  80, 89, 86, 91),
        ("A012", "Siddharth Jain",  86, 80, 72, 66),
    ]
    return [Applicant(*row) for row in rows]
