# =============================================
# questions.py
# Author(s): Amanuel Isaak
# Created on Tue 22/11/2026
# =============================================

import csv
from pathlib import Path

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

Fields = ["chapter", "question", "answer"]

def load_flashcard(filename=Path("./data/flashcards.csv")):
    try:
        with open(filename, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames is None:
               print("The file is empty")
               return {}
            if reader.fieldnames != Fields:
                print("CSV needs chapter, question, and answer columns.")
                return {}
            cards = {}
            for row in reader:
                chapter, question, answer = (
                    (row[i] or "").strip() for i in ("chapter", "question", "answer")
                )
                if not chapter or not question or not answer or None in row:
                    print("Invalid flashcard data. Each row needs a chapter, question and answer.")
                    return {}
                cards.setdefault(chapter, []).append({"question": question, "answer": answer})
            return cards
    except (OSError) as e:
        print(f"Could not retrive flashcards {e}")
        return {}

# Add flashcard

def add_flashcard():
    print("\nAdd a new flashcard")

    chapter=input("Enter chapter: ").strip()

    while chapter=="":
        print("Chapter cannot be empty.")
        chapter=input("Enter chapter:").strip()

    question=input("Add question").strip()

    while question == "":
        print("Question cannot be empty.")
        question = input("Enter question: ").strip()

    answer = input("Enter correct answer: ").strip()

    while answer == "":
        print("Answer cannot be empty.")
        answer = input("Enter correct answer: ").strip()

    confirm = input("Save flashcard? (y/n): ").strip().lower()
    if confirm != "y":
        print("Flashcard not saved.")
        return

    # To save flashcard in the file
    try:
        with open("data/flashcards.csv", "a", newline="") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=["chapter", "question", "answer"])

            writer.writerow({
                "chapter": chapter,
                "question": question,
                "answer": answer})

        print("Flashcard successfully saved!")
    except OSError:
        print("Could not save flashcard.")

#Edit a flashcard
def edit_flashcard():
    cards = load_flashcard()

    if not cards:
        print("No flashcards available.")
        return

    print("\nEdit a flashcard")

    for chapter in cards:
        print(chapter)

    chapter = input("Enter chapter: ").strip()

    while chapter not in cards:
        print("Invalid chapter.")
        chapter = input("Enter chapter: ").strip()

    for number, card in enumerate(cards[chapter], start=1):
        print(f"{number}. {card['question']}")

    choice = input("Enter flashcard number: ").strip()

    while not choice.isdigit() or not 1 <= int(choice) <= len(cards[chapter]):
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

    confirm = input("Save changes? (y/n): ").strip().lower()

    if confirm != "y":
        print("Changes cancelled.")
        return

    card["question"] = question
    card["answer"] = answer

    try:
        with open("data/flashcards.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=["chapter", "question", "answer"]
            )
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

def choose_flashcards(flashcards):
    chapters = []
    for card in flashcards:
        chapter = card['chapter']
        if chapter not in chapters:
            chapters.append(chapter)
        if len(chapters) == 0:
            print('No chapters available.')
            return

# Choose a valid chapter
def choose_chapter(chapters):
    print('Choose a chapter:')
    for i in range(len(chapters)):
        print(f'{i + 1}. {chapters[i]}')
    while True:
        choice = input('Chapter number: ').strip()
        for i in range(len(chapters)):
            if choice == str(i + 1):
                return chapters[i]
        print('Invalid selection. Please try again')

# Select only the chosen chapter

def get_chapter_cards(flashcards, chapter):
    selected = []
    for card in flashcards:
        if card['chapter'] == chapter:
            selected.append(card)
    return selected


if __name__ == "__main__":
    from pprint import pprint
    cards = load_flashcard()
    pprint(cards)
