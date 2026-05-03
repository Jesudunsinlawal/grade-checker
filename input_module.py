# ============================================================
#  input_module.py
#  Responsible for all user input and input validation
# ============================================================


def get_student_name():
    """Prompt the user to enter the student's name."""
    name = input("Enter student name: ").strip()
    return name


def get_score():
    """Prompt the user to enter a valid score between 0 and 100."""
    while True:
        try:
            score = float(input("Enter score (0 – 100): "))
            if 0 <= score <= 100:
                return score
            else:
                print("  ⚠  Score must be between 0 and 100. Try again.")
        except ValueError:
            print("  ⚠  Invalid input. Please enter a numeric value.")


def ask_continue():
    """Ask the user whether to check another student's grade."""
    answer = input("Check another student? (yes/no): ").strip().lower()
    return answer in ("yes", "y")
