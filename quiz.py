# =============================================
# quiz.py
# Authors: Amanuel Isaak, Dahye Kim, Marisa Kiener,
#          Rui Gonçalves Pereira
# Created: 2026-11-11
# =============================================

from random import shuffle

from questions import choose_chapter, load_flashcard
from results import save_result, show_final_score


def check_answer(answer, question_answer):
    """Print answer feedback and return 1 for a correct answer or 0."""
    if answer.strip().lower() != question_answer.strip().lower():
        print(f"Incorrect!\nCorrect answer: {question_answer}")
        return 0
    print("Correct!")
    return 1


def review_mistakes(mistakes):
    """Show each missed question with the given and correct answers."""
    print("\n=== Review Your Mistakes ===")
    if not mistakes:
        print("No mistakes to review.")
        return

    for item in mistakes:
        print(f"\nQuestion: {item['question']}")
        print(f"Your answer: {item['user_answer']}")
        print(f"Correct answer: {item['answer']}")


def run_attempt(chapter, cards):
    """Run one attempt, save its score and return missed cards."""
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


def start_quiz():
    """Run a chapter quiz and offer to review or retry missed cards."""
    cards = load_flashcard()
    if not cards:
        print("No questions are available.")
        return

    chapter = choose_chapter(list(cards))
    mistakes = run_attempt(chapter, cards[chapter])

    while True:
        choice = input(
            "\n1. Review Mistakes\n"
            "2. Retry Mistakes\n"
            "3. Back to menu\n"
            "Your input: "
        ).strip()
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
