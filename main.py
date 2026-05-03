# ============================================================
#  main.py
#  Entry point — imports and coordinates all other modules
# ============================================================

import input_module
import logic_module
import output_module


def main():
    """Orchestrate the grade-checking flow using all modules."""
    output_module.display_welcome()

    while True:
        # --- Input ---
        name = input_module.get_student_name()
        score = input_module.get_score()

        # --- Logic ---
        grade = logic_module.calculate_grade(score)
        remarks = logic_module.get_remarks(grade)

        # --- Output ---
        output_module.display_result(name, score, grade, remarks)

        # --- Continue? ---
        if not input_module.ask_continue():
            output_module.display_goodbye()
            break


if __name__ == "__main__":
    main()
