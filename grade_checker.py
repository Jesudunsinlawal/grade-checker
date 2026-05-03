# ============================================================
#  Grade Checker — Single File, Multiple Functions
#  Classwork Task 1
# ============================================================


def get_student_name():
    """Prompt the user to enter the student's name."""
    name = input("Enter student name: ").strip()
    return name


def get_score():
    """Prompt the user to enter a score and validate it."""
    while True:
        try:
            score = float(input("Enter score (0 – 100): "))
            if 0 <= score <= 100:
                return score
            else:
                print("  ⚠  Score must be between 0 and 100. Try again.")
        except ValueError:
            print("  ⚠  Invalid input. Please enter a numeric value.")


def calculate_grade(score):
    """Return the letter grade for a given score."""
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
    """Return a remark string based on the letter grade."""
    remarks = {
        "A": "Excellent! Outstanding performance.",
        "B": "Good job! Above average performance.",
        "C": "Average performance. Keep pushing!",
        "D": "Below average. More effort needed.",
        "F": "Failed. Please seek additional support.",
    }
    return remarks[grade]


def display_result(name, score, grade, remarks):
    """Print a formatted result card to the console."""
    print("\n" + "=" * 45)
    print("           GRADE REPORT CARD")
    print("=" * 45)
    print(f"  Student Name : {name}")
    print(f"  Score        : {score:.1f} / 100")
    print(f"  Grade        : {grade}")
    print(f"  Remarks      : {remarks}")
    print("=" * 45 + "\n")


def ask_continue():
    """Ask the user whether to check another student."""
    answer = input("Check another student? (yes/no): ").strip().lower()
    return answer in ("yes", "y")


def main():
    """Entry point — orchestrates the grade-checking flow."""
    print("\n========================================")
    print("   WELCOME TO THE GRADE CHECKER APP")
    print("========================================\n")

    while True:
        name = get_student_name()
        score = get_score()
        grade = calculate_grade(score)
        remarks = get_remarks(grade)
        display_result(name, score, grade, remarks)

        if not ask_continue():
            print("Thank you for using the Grade Checker. Goodbye!\n")
            break


if __name__ == "__main__":
    main()
