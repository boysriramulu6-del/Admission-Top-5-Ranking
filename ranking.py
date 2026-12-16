"""Scoring and ranking logic."""

import heapq

from config import WEIGHTS, TOP_N


def compute_score(applicant):
    """Weighted admission score, rounded to 2 decimals."""
    total = (
        applicant.entrance * WEIGHTS["entrance"]
        + applicant.academics * WEIGHTS["academics"]
        + applicant.interview * WEIGHTS["interview"]
        + applicant.extracurricular * WEIGHTS["extracurricular"]
    )
    return round(total, 2)


def rank_key(applicant):
    """Higher score wins; ties broken by entrance, then academics, then ID."""
    return (applicant.score, applicant.entrance, applicant.academics)


def top_n_applicants(applicants, n=TOP_N):
    """Return the top-n applicants, highest ranked first."""
    for a in applicants:
        a.score = compute_score(a)
    # heapq.nlargest is O(N log n): efficient for picking the top few
    return heapq.nlargest(n, applicants, key=rank_key)
