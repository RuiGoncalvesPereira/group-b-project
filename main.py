# =============================================
# main.py
# Authors: Amanuel Isaak, Rui Gonçalves Pereira
# Created: 2026-11-11
# =============================================

from questions import manage_flashcards
from quiz import start_quiz
from results import view_past_scores


def main():
    """Run the main menu until the user quits."""
    while True:
        choice = input(
            "=== Flashcard Quiz ===\n"
            "1. Start Quiz\n"
            "2. View Past Scores\n"
            "3. Manage Flashcards\n"
            "4. Quit\n"
            "Your input: "
        ).strip()

        match choice:
            case "1":
                start_quiz()
            case "2":
                view_past_scores()
            case "3":
                manage_flashcards()
            case "4":
                print("Goodbye!")
                return
            case _:
                print("Invalid choice.")


if __name__ == "__main__":
    main()
