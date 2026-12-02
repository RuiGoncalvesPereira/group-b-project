# =============================================
# results.py
# Author(s): Rui Goncalves Pereira
# Created on Sun 22.11.2026
# =============================================

# TODO: currently hardcoded - of which chapter do we want to find out the score? 

#test results
results = [
    {"chapter": "Math", "percentage": 80, "completed_at": "2026-11-15T14:00:00"},
    {"chapter": "Geography", "percentage": 90, "completed_at": "2026-11-18T12:00:00"},
    {"chapter": "Math", "percentage": 60, "completed_at": "2026-11-20T10:00:00"}
]

def view_past_scores():
    if not results:
        print("No results")
        return

    chapters = []
    for result in results:
        chapter = result["chapter"]
        if chapter not in chapters:
            chapters.append(chapter)

    back_number = len(chapters) + 2

    while True:
        print("\n=== View Past Scores ===\n1. All chapters")

        for number, chapter in enumerate(chapters, start=2):
            print(f"{number}. {chapter}")

        print(f"{back_number}. Back to menu")
        choice = input("Your input: ").strip()

        match choice:
            case "1":
                filter_results(results, "All")
            case _ if choice == str(back_number):
                return
            case _:
                for number, chapter in enumerate(chapters, start=2):
                    if choice == str(number):
                        filter_results(results, chapter)
                        break
                else:
                    print("Invalid choice")


def get_date(result):
    return result["completed_at"]

def choose_score_filter():
    chapters = []

    for result in results:
        if result["chapter"] not in chapters:
            chapters.append(result["chapter"])

    while True:
        print("=== Filter Past Scores ==\n1. All chapters")

        for number, chapter in enumerate(chapters, start=2):
            print(f"{number}. {chapter}")

        #to print back to menu last
        last_option = len(chapters) + 2 
        print(f"{last_option}. Back to menu")

        choice = input("Your input: ").strip()

        match choice:
            case "1":
                filter_results(results, "All")
            case _ if choice == str(last_option):
                return
            case _: 
                if choice.isdigit() and 2 <= int(choice) < last_option:
                    chapter = chapters[int(choice) -2]
                    filter_results(results, chapter)
                else:
                    print("Invalid choice")
            
                

def filter_results(results, selected_chapter):
    filtered_results = []

    for result in results:
        if selected_chapter == "All" or result["chapter"] == selected_chapter:
            filtered_results.append(result)
    
    #sort by the newest results
    filtered_results.sort(key=get_date, reverse=True)

    if not filtered_results:
        print("No results.")
        return
    else:
        for result in filtered_results:
            print(result)

# show final score

def show_final_score(correct, total):

    if total == 0:
        print("No questions were answered.")
        return 

    incorrect = total-correct
    percentage = round((correct/total)*100)

    print("\n--- FINAL SCORE ---")
    print(f"Correct: {correct}/{total} ({percentage}%)")
    print(f"Incorrect: {incorrect}")

    # ------------------------------
    # Author: Dahye Kim
    # Created on 02/12/2026
    # ------------------------------

results = [['Chapter 1', '02.12.2026 09:00', 1, 5],
    ['Chapter 2', '03.12.2026 11:30', 3, 5],]

choice = input('Select an option: ')

if choice == 'Past Scores':
    if len(results) == 0:
        print('No previous results.')

    else:
        for result in reversed(results):
            chapter = result[0]
            date_time = result[1]
            correct = result[2]
            total = result[3]
            percent = round(correct / total * 100)

            print(chapter + ' | ' + date_time + ' | ' + str(correct) + ' / ' + str(total) + ' correct | ' + str(percent) + '%')
