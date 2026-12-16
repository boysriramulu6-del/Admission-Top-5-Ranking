"""Entry point: Admission Top 5 - Highest-Ranked Applicants."""

from config import TOP_N
from data import load_applicants
from ranking import top_n_applicants
from display import print_student_details, print_top_applicants


def main():
    print_student_details()
    applicants = load_applicants()
    top = top_n_applicants(applicants, TOP_N)
    print_top_applicants(top, TOP_N)


if __name__ == "__main__":
    main()
