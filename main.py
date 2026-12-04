# =============================================
# main.py
# Author(s): Amanuel Isaak, Rui Goncalves Pereira
# Created on Thu 26/11/2026
# =============================================

from questions import manage_flashcards
from quiz import start_quiz
from results import view_past_scores

def main():

    while True:
        choice = input("=== Flashcard Quiz ===\n1. Start Quiz\n2. View Past Scores\n3. Manage Flashcards\n4. Quit\nYour input: ").strip()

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
