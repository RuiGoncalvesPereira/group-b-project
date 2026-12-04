# =============================================
# results.py
# Authors: Amanuel Isaak, Dahye Kim, Marisa Kiener,
#          Rui Gonçalves Pereira
# Created: 2026-11-11
# =============================================

import csv
from datetime import datetime

from questions import load_flashcard

RESULTS_FILE = "data/results.csv"
RESULT_FIELDS = [
    "chapter", "completed_at", "total_questions", "correct_answers",
    "percentage",
]


def view_past_scores():
    """Show saved scores and let the user filter them by chapter."""
    try:
        with open(RESULTS_FILE, newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            if reader.fieldnames not in (None, RESULT_FIELDS):
                print("Could not read results.")
                return
            results = list(reader)
    except FileNotFoundError:
        results = []
    except (OSError, UnicodeError):
        print("Could not read results.")
        return

    if not results:
        print("No previous results.")
        return

    chapters = []
    for result in results:
        chapter = result["chapter"]
        if chapter not in chapters:
            chapters.append(chapter)

    for chapter in load_flashcard() or {}:
        if chapter not in chapters:
            chapters.append(chapter)

    back_number = len(chapters) + 2
    filter_results(results)

    while True:
        print("\n=== View Past Scores ===\n1. All chapters")

        for number, chapter in enumerate(chapters, start=2):
            print(f"{number}. {chapter}")

        print(f"{back_number}. Back to menu")
        choice = input("Your input: ").strip()

        match choice:
            case "1":
                filter_results(results)
            case _ if choice == str(back_number):
                return
            case _:
                for number, chapter in enumerate(chapters, start=2):
                    if choice == str(number):
                        filter_results(results, chapter)
                        break
                else:
                    print("Invalid choice.")


def filter_results(results, selected_chapter=None):
    """Display matching scores, starting with the most recent."""
    filtered_results = []

    for result in reversed(results):
        if selected_chapter is None or result["chapter"] == selected_chapter:
            filtered_results.append(result)

    if not filtered_results:
        print("No results.")
        return

    for result in filtered_results:
        chapter = result["chapter"]
        date_time = result["completed_at"]
        if date_time:
            chapter = f"{chapter} | {date_time}"
        print(
            f"{chapter} | {result['correct_answers']}/"
            f"{result['total_questions']} correct | {result['percentage']}%"
        )


def score_percentage(correct, total):
    """Return the rounded percentage of correct answers."""
    return round(correct / total * 100)


def save_result(chapter, correct, total):
    """Append a completed quiz attempt to the results CSV."""
    percentage = score_percentage(correct, total)
    completed_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        with open(RESULTS_FILE, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if file.tell() == 0:
                writer.writerow(RESULT_FIELDS)
            writer.writerow([
                chapter, completed_at, total, correct, percentage,
            ])
    except OSError:
        print("Could not save result.")


def show_final_score(correct, total):
    """Display the number of correct and incorrect answers."""
    if total == 0:
        print("No questions were answered.")
        return

    incorrect = total - correct
    percentage = score_percentage(correct, total)

    print("\n=== Final Score ===")
    print(f"Correct: {correct}/{total} ({percentage}%)")
    print(f"Incorrect: {incorrect}")
