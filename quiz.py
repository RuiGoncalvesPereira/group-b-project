# =============================================
# quiz.py
# Author(s): Rui Goncalves Pereira
# Created on Tue 17/11/2026
# =============================================

from random import shuffle

from questions import choose_chapter, load_flashcard
from results import save_result, show_final_score


def check_answer(answer, question_answer):
    if answer.strip().lower() != question_answer.strip().lower():
        print(f"Incorrect!\nCorrect answer: {question_answer}")
        return 0
    print("Correct!")
    return 1


def review_mistakes(mistakes):
    print("\n--- REVIEW YOUR MISTAKES ---")
    if not mistakes:
        print("No mistakes to review.")
        return

    for item in mistakes:
        print(f"\nQuestion: {item['question']}")
        print(f"Your answer: {item['user_answer']}")
        print(f"Correct answer: {item['answer']}")


def run_attempt(chapter, cards):
    questions = list(cards)
    shuffle(questions)
    mistakes = []

    for number, card in enumerate(questions, start=1):
        print(f"\nQuestion {number} of {len(questions)}")
        print(card["question"])
        answer = input("Answer: ").strip()
        while not answer:
            print("Please enter an answer.")
            answer = input("Answer: ").strip()

        if not check_answer(answer, card["answer"]):
            mistakes.append({
                "question": card["question"],
                "answer": card["answer"],
                "user_answer": answer,
            })

    total = len(questions)
    correct = total - len(mistakes)
    show_final_score(correct, total)
    save_result(chapter, correct, total)
    return mistakes


def start_quiz(cards=None):
    if cards is None:
        cards = load_flashcard()
    if not cards:
        print("No questions are available.")
        return

    chapter = choose_chapter(list(cards))
    mistakes = run_attempt(chapter, cards[chapter])

    while True:
        choice = input("\n1. Review Mistakes\n2. Retry Mistakes\n3. Back\nYour input: ").strip()
        if choice == "1":
            review_mistakes(mistakes)
        elif choice == "2":
            if mistakes:
                mistakes = run_attempt(chapter, mistakes)
            else:
                print("No questions to retry.")
        elif choice == "3":
            return
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    demo_cards = {
        "Demo": [
            {"question": "What is 2 + 2?", "answer": "4"},
            {"question": "How many sides does a square have?", "answer": "4"},
            {"question": "What is half of 10?", "answer": "5"},
        ],
    }
    start_quiz(demo_cards)
