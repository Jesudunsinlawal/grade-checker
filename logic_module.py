# ============================================================
#  logic_module.py
#  Responsible for grade calculation and business logic
# ============================================================


def calculate_grade(score):
    """Return the letter grade corresponding to the given score."""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def get_remarks(grade):
    """Return a descriptive remark for the given letter grade."""
    remarks = {
        "A": "Excellent! Outstanding performance.",
        "B": "Good job! Above average performance.",
        "C": "Average performance. Keep pushing!",
        "D": "Below average. More effort needed.",
        "F": "Failed. Please seek additional support.",
    }
    return remarks[grade]
