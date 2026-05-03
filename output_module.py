# ============================================================
#  output_module.py
#  Responsible for displaying results to the user
# ============================================================


def display_result(name, score, grade, remarks):
    """Print a formatted grade report card to the console."""
    print("\n" + "=" * 45)
    print("           GRADE REPORT CARD")
    print("=" * 45)
    print(f"  Student Name : {name}")
    print(f"  Score        : {score:.1f} / 100")
    print(f"  Grade        : {grade}")
    print(f"  Remarks      : {remarks}")
    print("=" * 45 + "\n")


def display_welcome():
    """Print a welcome banner when the program starts."""
    print("\n========================================")
    print("   WELCOME TO THE GRADE CHECKER APP")
    print("========================================\n")


def display_goodbye():
    """Print a farewell message when the program exits."""
    print("Thank you for using the Grade Checker. Goodbye!\n")
