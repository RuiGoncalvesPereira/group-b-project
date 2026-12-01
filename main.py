# =============================================
# main.py
# Author(s): Amanuel Isaak, Rui Goncalves Pereira
# Created on Thu 26/11/2026
# =============================================

from questions import add_flashcard, edit_flashcard
from results import choose_score_filter

def manage_flashcards():
    while True:
        choice = (input("=== Manage Flashcards ==\n1. Add Flashcards\n2. Edit Flashcards \n3. Back to menu \nYour input: "))
        match choice:
                    case "1":
                        add_flashcard()
                    case "2":
                        edit_flashcard()
                    case "3":
                        return
                    case _:
                        print("Invalid choice")

def main():

    while True:
        choice = (input("=== Flashcard Quiz ==\n1. Start Quiz\n2. View Past Scores \n3. Manage Flashcards \n4. Quit \nYour input: "))

        match choice:
            case "1":
                print("choice 1")
            case "2":
                choose_score_filter()
            case "3":
                manage_flashcards()
            case "4":
                print("Good bye!")
                return
            case _:
                print("Invalid choice")

if __name__ == "__main__":
    main()
