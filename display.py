"""Terminal output formatting."""

from config import STUDENT_DETAILS


def print_student_details():
    width = 62
    print("=" * width)
    print("STUDENT DETAILS".center(width))
    print("=" * width)
    for key, value in STUDENT_DETAILS.items():
        print(f"{key:<15}: {value}")
    print("=" * width)
    print()


def print_top_applicants(top, n):
    header = f"{'Rank':<6}{'ID':<8}{'Name':<18}{'Entr':>6}{'Acad':>6}{'Intv':>6}{'Extra':>7}{'Score':>8}"
    print(f"TOP {n} HIGHEST-RANKED APPLICANTS".center(len(header)))
    print("-" * len(header))
    print(header)
    print("-" * len(header))
    for rank, a in enumerate(top, start=1):
        print(
            f"{rank:<6}{a.app_id:<8}{a.name:<18}"
            f"{a.entrance:>6.0f}{a.academics:>6.0f}{a.interview:>6.0f}"
            f"{a.extracurricular:>7.0f}{a.score:>8.2f}"
        )
    print("-" * len(header))
