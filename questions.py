# =============================================
# questions.py
# Author(s): Amanuel Isaak
# Created on Tue 22/11/2026
# =============================================

import csv
from pathlib import Path

FLASHCARDS_FILE = Path("data/flashcards.csv")
Fields = ["chapter", "question", "answer"]


def manage_flashcards():
    while True:
        choice = input("=== Manage Flashcards ===\n1. Add Flashcards\n2. Edit Flashcards\n3. Back to menu\nYour input: ").strip()
        match choice:
            case "1":
                add_flashcard()
            case "2":
                edit_flashcard()
            case "3":
                return
            case _:
                print("Invalid choice.")


def load_flashcard(filename=FLASHCARDS_FILE):
    try:
        with open(filename, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames is None:
                return {}
            if reader.fieldnames != Fields:
                print("CSV needs chapter, question, and answer columns.")
                return None
            cards = {}
            for row in reader:
                chapter, question, answer = (
                    (row[i] or "").strip() for i in ("chapter", "question", "answer")
                )
                if not chapter or not question or not answer or None in row:
                    print("Invalid flashcard data. Each row needs a chapter, question and answer.")
                    return None
                cards.setdefault(chapter, []).append({"question": question, "answer": answer})
            return cards
    except FileNotFoundError:
        print("There is no flashcard file")
        return {}
    except (OSError, UnicodeError):
        print("Could not retrieve flashcards.")
        return None


def confirm_save():
    print("1. Save\n2. Cancel")
    while True:
        choice = input("Your input: ").strip()
        if choice in ("1", "2"):
            return choice == "1"
        print("Invalid choice.")

def add_flashcard():
    print("\n=== Add a new flashcard ===")
    cards = load_flashcard()
    if cards is None:
        return

    chapter = choose_chapter(list(cards), allow_new=True)
    if chapter is None:
        chapter = input("Enter chapter: ").strip()
        while not chapter:
            print("Chapter cannot be empty.")
            chapter = input("Enter chapter: ").strip()

    question = input("Add question: ").strip()

    while question == "":
        print("Question cannot be empty.")
        question = input("Add question: ").strip()

    answer = input("Enter correct answer: ").strip()

    while answer == "":
        print("Answer cannot be empty.")
        answer = input("Enter correct answer: ").strip()

    if not confirm_save():
        print("Flashcard not saved.")
        return

    try:
        with FLASHCARDS_FILE.open("a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=Fields)
            if file.tell() == 0:
                writer.writeheader()

            writer.writerow({
                "chapter": chapter,
                "question": question,
                "answer": answer})

        print("Flashcard successfully saved!")
    except OSError:
        print("Could not save flashcard.")


def edit_flashcard():
    cards = load_flashcard()

    if not cards:
        print("No flashcards available.")
        return

    print("\n=== Edit a flashcard ===")
    chapter = choose_chapter(list(cards))

    for number, card in enumerate(cards[chapter], start=1):
        print(f"{number}. {card['question']}")

    choice = input("Enter flashcard number: ").strip()

    while not choice.isdecimal() or not 1 <= int(choice) <= len(cards[chapter]):
        print("Invalid flashcard number.")
        choice = input("Enter flashcard number: ").strip()

    card = cards[chapter][int(choice) - 1]

    question = input("Enter new question: ").strip()

    while question == "":
        print("Question cannot be empty.")
        question = input("Enter new question: ").strip()

    answer = input("Enter new correct answer: ").strip()

    while answer == "":
        print("Answer cannot be empty.")
        answer = input("Enter new correct answer: ").strip()

    if not confirm_save():
        print("Changes cancelled.")
        return

    card["question"] = question
    card["answer"] = answer

    try:
        with FLASHCARDS_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=Fields)
            writer.writeheader()

            for chapter in cards:
                for card in cards[chapter]:
                    writer.writerow({
                        "chapter": chapter,
                        "question": card["question"],
                        "answer": card["answer"]
                    })

        print("Flashcard successfully updated!")

    except OSError:
        print("Could not save flashcards.")

# ======================================
# Author: Dahye Kim
# created on Mon/30/11/2026
# ======================================

def choose_chapter(chapters, *, allow_new=False):
    options = dict(enumerate(chapters, start=1))
    if allow_new:
        options[len(chapters) + 1] = None

    print("Choose a chapter:")
    for number, chapter in options.items():
        label = "New chapter" if chapter is None else chapter
        print(f"{number}. {label}")
    while True:
        choice = input("Chapter number: ").strip()
        for number, chapter in options.items():
            if choice == str(number):
                return chapter
        print("Invalid selection. Please try again.")


if __name__ == "__main__":
    from pprint import pprint
    cards = load_flashcard()
    pprint(cards)
