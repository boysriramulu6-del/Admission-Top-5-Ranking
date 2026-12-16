"""Applicant model."""

from dataclasses import dataclass


@dataclass
class Applicant:
    app_id: str
    name: str
    entrance: float          # out of 100
    academics: float         # out of 100
    interview: float         # out of 100
    extracurricular: float   # out of 100
    score: float = 0.0       # filled in by the ranking module
