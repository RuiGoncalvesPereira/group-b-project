# =============================================
# main.py
# Author(s): Amanuel Isaak, Rui Goncalves Pereira
# Created on Thu 26/11/2026
# =============================================

import sys


def main():

    while True:
        choice = (input("=== Flashcard Quiz ==\n1. Start Quiz\n2. View Past Scores \n3. Manage Flashcards \n4. Quit \nYour input: "))

        match choice:
            case "1":
                print("choice 1")
            case "2":
                print("choice 2")
            case "3":
                print("choice 3")
            case "4":
                print("Good bye!")
                return
            case _:
                print("Invalid choice")

if __name__ == "__main__":
    main()
