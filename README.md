
# Group B Project: Flashcard Quiz

## Project problem

Learners need a simple way to practise subjects with flashcards, check their answers and track their progress. We propose a Python terminal application that loads flashcards from a file and allows learners to review their past results.

The quiz uses short-answer questions with predefined correct answers. Answers are checked without considering capitalization or spaces at the beginning or end. Each quiz includes all questions from the selected chapter in a random order.

Possible app flow:

1. Show a menu to start a quiz, view past scores, manage flashcards or quit.
2. Let the player choose a chapter and load all questions from that chapter in a random order.
3. Show questions one at a time, check answers and keep score.
4. Show the final result and allow the player to review or retry mistakes.
5. Save results to a file, allow players to view previous results and handle invalid input or file errors.

## Shared functionality

Some basic features are needed for the application to work. These are shared responsibilities of the group rather than individual user stories.

- Provide a main menu with options to start a quiz, view past scores, manage flashcards and quit.
- Save completed quiz results to a file with the chapter, date/time, total questions, correct answers and percentage.
- Keep previous results when new results are saved and make them available after restarting the application.
- Display an error if saving fails.
- Handle invalid menu inputs and file errors without crashing.

## User stories

### Marisa

#### 1. Add flashcards 

As a learner, I want to add new flashcards so that I can expand my study material.

Acceptance criteria:

- Given I choose to add a flashcard, when I enter a chapter, question and correct answer, then the flashcard is saved to the file.
- Given I leave a required field empty, when I try to save the flashcard, then the app displays an error and lets me try again.
- Given I successfully add a flashcard, when I restart the app, then the new flashcard is available.

#### 2. Final score

As a learner, I want to see my final score so that I know how well I performed.

Acceptance criteria:

- Given I finish a quiz, when the results appear, then the app shows the number of correct and incorrect answers.
- Given I finish a quiz, when the score is calculated, then the app displays the percentage correct.
- Given I answer three out of five questions correctly, when the result appears, then my score is 60%.

#### 3. Review mistakes

As a learner, I want to review my incorrect answers so that I know what to study again.

Acceptance criteria:

- Given I made mistakes, when I choose to review them, then the app shows each incorrect question, my answer and the correct answer.
- Given I made no mistakes, when I choose to review them, then the app displays "No mistakes to review."

### Dahye

#### 1. Choose a chapter

As a learner, I want to choose a chapter so that I can focus on the material I need to study.

Acceptance criteria:

- Given chapters are available, when I start a quiz, then the app displays them in a numbered menu.
- Given I select a valid chapter, when the quiz starts, then only questions from that chapter are used.
- Given I enter an invalid selection, when the app checks my input, then it displays an error and lets me try again.
- Given no chapters are available, when I try to start a quiz, then the app displays an explanatory message.

#### 2. View quiz progress

As a learner, I want to see my progress during a quiz so that I know how many questions are left.

Acceptance criteria:

- Given I start a quiz, when a question appears, then the app shows the current question number and total number of questions.
- Given I answer a question, when the next question appears, then the question number increases by one.
- Given I answer the last question, when the answer is checked, then the quiz ends and displays my final result.

#### 3. View past scores

As a learner, I want to view my past scores so that I can compare my performance over time.

Acceptance criteria:

- Given previous results exist, when I select "Past Scores", then the app displays them newest first.
- Given results are displayed, when I view a result, then it shows the chapter, date/time, correct answers out of total questions and percentage.
- Given no results exist, when I select "Past Scores", then the app displays "No previous results."

### Rui

#### 1. Check answers

As a learner, I want feedback after each answer so that I can learn from mistakes.

Acceptance criteria:

- Given I submit a short answer, when the app compares it with the predefined correct answer, then it displays whether my answer is correct or incorrect.
- Given my answer differs only in capitalization or surrounding spaces, when it is checked, then the app accepts it as correct.
- Given my answer is incorrect, when the app displays feedback, then it also shows the correct answer.
- Given I submit an empty answer, when the app checks my input, then it displays an error without advancing the quiz.

#### 2. Edit flashcards

As a learner, I want to edit existing flashcards so that I can correct mistakes in my study material.

Acceptance criteria:

- Given flashcards exist, when I choose to edit a flashcard, then the app lets me select one from a chapter.
- Given I select a flashcard, when I change its question or correct answer, then the changes are saved to the file.
- Given I leave a required field empty, when I try to save the changes, then the app displays an error and lets me try again.
- Given I successfully edit a flashcard, when I restart the app, then the updated information is still available.

#### 3. Filter past scores

As a learner, I want to filter past scores by chapter so that I can track my progress in a particular subject.

Acceptance criteria:

- Given previous results exist, when I choose to filter scores, then I can select a chapter or show all results.
- Given I select a chapter, when the results appear, then only matching results are displayed, newest first.
- Given I enter an invalid selection, when the app checks my input, then it displays an error and lets me try again.
- Given no results match my selection, when the filter is applied, then the app displays an explanatory message.

### Amanuel

#### 1. Load flashcards

As a learner, I want flashcards loaded from a file so that study material can be updated without changing the code.

Acceptance criteria:

- Given a valid flashcard file exists, when the app starts, then it loads each flashcard's chapter, question and correct answer.
- Given new flashcards have been added to the file, when the app restarts, then those flashcards are available.
- Given the file is missing, unreadable or incorrectly formatted, when the app tries to load it, then it displays an error without crashing or overwriting the file.
- Given the file is empty, when I try to start a quiz, then the app explains that no questions are available.

#### 2. Random questions

As a learner, I want questions to appear in a random order so that I can practise without memorizing their sequence.

Acceptance criteria:

- Given I select a chapter, when the quiz starts, then all available questions from that chapter are included.
- Given a quiz starts, when the questions are presented, then they appear in a randomized order.
- Given I complete a quiz, when all questions have been presented, then no flashcard has appeared more than once.

#### 3. Retry mistakes

As a learner, I want to retry questions I answered incorrectly so that I can practise difficult material.

Acceptance criteria:

- Given I answered some questions incorrectly, when I choose "Retry Mistakes", then a new quiz starts with only those questions.
- Given I start a retry, when the quiz begins, then the score starts at zero.
- Given I finish the retry, when the result is calculated, then it is saved as a separate attempt.
- Given I answered everything correctly, when I choose to retry mistakes, then the app explains that there are no questions to retry.

# Group B Project: Flashcard Quiz

## 📝 Analysis

**Problem**

Students preparing for tests need to recall facts without looking at their notes. Re-reading material can make it feel familiar without showing whether they can remember it independently. This makes it difficult to identify gaps in their knowledge and decide which topics need more practice. When studying several chapters, students can also lose track of recurring mistakes and whether their recall is improving over time.

**Scenario**

Before a test, a student wants to check what they can remember from a chapter without consulting their notes. They select the chapter and answer its questions. Afterwards, they review their mistakes, retry difficult questions and compare the result with previous attempts. They can also add or correct flashcards as their study material changes.

**Proposed solution**

We propose a small Python terminal application that lets learners practise flashcards by chapter, receive feedback, review mistakes and compare quiz attempts. Flashcards and quiz results are stored in local files.

Each flashcard contains a chapter, a question and one predefined short answer, such as a word or a brief factual phrase. The app compares the submitted answer with the predefined answer after ignoring capitalization and removing leading and trailing spaces from both. Otherwise, the answers must match exactly; the app does not assess unrestricted written responses or accept alternative wording automatically. Empty answers, including answers containing only spaces, are rejected without advancing the quiz.

A normal quiz asks all available questions from the selected chapter once, in a random order. There is no fixed five-question limit or option to choose the number of questions. A retry asks only the questions answered incorrectly in the preceding attempt.

App flow:

1. Show a menu to start a quiz, view past scores, manage flashcards or quit.
2. Let the player choose a chapter and load all questions from that chapter in a random order.
3. Show questions one at a time, display progress, check answers and give feedback.
4. Show the final result and save it as a separate attempt.
5. Allow the player to review or retry mistakes, view past scores or return to the menu.

### 👤 User Roles

| Role | Description |
|------|-------------|
| Learner | A student who practises chapter material, adds and edits their own flashcards, reviews mistakes and compares quiz results over time. |

The same learner manages the flashcards and takes quizzes. The project does not require separate accounts or administrator roles.

### 📖 User Stories

Each student is responsible for three project-specific stories. Every story has a unique ID and a named owner. Acceptance criteria use **Given** for the starting context, **When** for the action or event, and **Then** for the observable result.

#### US-01: Add flashcards

**Responsible:** Marisa

As a learner, I want to add new flashcards so that I can expand my study material.

**Acceptance criteria**

- **Given** I have chosen to add a flashcard, **when** I enter a non-empty chapter, question and correct answer and confirm saving, **then** the flashcard is saved to the file.
- **Given** a required field is empty or contains only spaces, **when** I try to save the flashcard, **then** the app displays an error, saves no new flashcard and lets me correct the input.
- **Given** a new flashcard has been saved successfully, **when** I restart the app and select its chapter, **then** the new flashcard is available for a quiz.

#### US-02: Final score

**Responsible:** Marisa

As a learner, I want to see my final score so that I know how well I performed.

**Acceptance criteria**

- **Given** I am answering the last question of an attempt, **when** I submit a non-empty answer, **then** the app displays the final numbers of correct and incorrect answers.
- **Given** all questions in an attempt have been answered, **when** the final result is displayed, **then** the percentage equals the number of correct answers divided by the total number of questions, multiplied by 100.
- **Given** a chapter contains five questions and I answer three correctly, **when** the final result appears, **then** it shows three correct answers, two incorrect answers and 60%.
- **Given** I answer every question incorrectly, **when** the final result appears, **then** it shows zero correct answers and 0%.

#### US-03: Review mistakes

**Responsible:** Marisa

As a learner, I want to review my incorrect answers so that I know what to study again.

**Acceptance criteria**

- **Given** I have completed an attempt with incorrect answers, **when** I choose to review mistakes, **then** the app shows each incorrectly answered question, my submitted answer and the correct answer from that attempt.
- **Given** I have completed an attempt without incorrect answers, **when** I choose to review mistakes, **then** the app displays "No mistakes to review."

---

#### US-04: Choose a chapter

**Responsible:** Dahye

As a learner, I want to choose a chapter so that I can focus on the material I need to study.

**Acceptance criteria**

- **Given** chapters are available, **when** I start a quiz, **then** the app displays them in a numbered menu.
- **Given** the chapter menu is displayed, **when** I select a valid chapter, **then** the quiz starts using only questions from that chapter.
- **Given** the chapter menu is displayed, **when** I enter a selection that is not listed, **then** the app displays an error and lets me try again without starting a quiz.
- **Given** no chapters are available, **when** I try to start a quiz, **then** the app displays an explanatory message.

#### US-05: View quiz progress

**Responsible:** Dahye

As a learner, I want to see my progress during a quiz so that I know how many questions are left.

**Acceptance criteria**

- **Given** an attempt contains N questions, **when** a question is displayed, **then** the app shows its position as "Question X of N", starting with "Question 1 of N".
- **Given** the current question is not the last one, **when** I submit a non-empty answer, **then** the next question appears and the question number increases by one.
- **Given** the last question is displayed, **when** I submit a non-empty answer, **then** the attempt ends and displays my final result.

#### US-06: View past scores

**Responsible:** Dahye

As a learner, I want to view my past scores so that I can compare my performance over time.

**Acceptance criteria**

- **Given** previous results exist, **when** I select "Past Scores", **then** the app displays them newest first.
- **Given** previous results exist, **when** I select "Past Scores", **then** each displayed result includes the chapter, date/time, correct answers out of total questions and percentage.
- **Given** no results exist, **when** I select "Past Scores", **then** the app displays "No previous results."

---

#### US-07: Check answers

**Responsible:** Rui

As a learner, I want feedback after each answer so that I can learn from mistakes.

**Acceptance criteria**

- **Given** a quiz question is displayed, **when** I submit a non-empty short answer, **then** the app compares it with the predefined answer and displays whether it is correct or incorrect.
- **Given** the predefined answer is "Paris", **when** I submit "  pArIs  ", **then** the app accepts it as correct.
- **Given** the predefined answer is "Paris", **when** I submit "Lyon", **then** the app marks the answer incorrect and displays "Paris" as the correct answer.
- **Given** a quiz question is displayed, **when** I submit an empty answer or only spaces, **then** the app displays an error without changing the score or advancing the quiz.

#### US-08: Edit flashcards

**Responsible:** Rui

As a learner, I want to edit existing flashcards so that I can correct mistakes in my study material.

**Acceptance criteria**

- **Given** flashcards exist, **when** I choose to edit a flashcard, **then** the app lets me select one from a chapter.
- **Given** I have selected a flashcard to edit, **when** I enter a non-empty question and correct answer and confirm saving, **then** the app saves the changes to the file.
- **Given** an edited required field is empty or contains only spaces, **when** I try to save the changes, **then** the app displays an error, preserves the saved flashcard and lets me correct the input.
- **Given** changes to a flashcard have been saved successfully, **when** I restart the app and select that flashcard, **then** its updated question and correct answer are available.

#### US-09: Filter past scores

**Responsible:** Rui

As a learner, I want to filter past scores by chapter so that I can track my progress in a particular subject.

**Acceptance criteria**

- **Given** previous results exist, **when** I choose to filter scores, **then** I can select a chapter or show all results.
- **Given** the score-filter menu is displayed, **when** I select a chapter, **then** only results for that chapter are displayed, newest first.
- **Given** the score-filter menu is displayed, **when** I enter a selection that is not listed, **then** the app displays an error and lets me try again.
- **Given** no saved results exist for a chapter, **when** I filter scores by that chapter, **then** the app displays an explanatory message.

---

#### US-10: Load flashcards

**Responsible:** Amanuel

As a learner, I want flashcards loaded from a file so that study material can be updated without changing the code.

**Acceptance criteria**

- **Given** a valid flashcard file exists, **when** the app starts, **then** it loads each flashcard's chapter, question and correct answer.
- **Given** new flashcards have been added to the file, **when** the app restarts, **then** those flashcards are available.
- **Given** the file is missing, unreadable or incorrectly formatted, **when** the app tries to load it, **then** it displays an error without crashing or overwriting the file.
- **Given** the file is empty, **when** I try to start a quiz, **then** the app explains that no questions are available.

#### US-11: Random questions

**Responsible:** Amanuel

As a learner, I want questions to appear in a random order so that I can practise without memorizing their sequence.

**Acceptance criteria**

- **Given** a chapter contains N flashcards, **when** I select it and start a normal quiz, **then** the quiz includes all N flashcards.
- **Given** the question set for an attempt is ready, **when** the attempt starts, **then** the app shuffles the set before presenting the first question. A shuffled order may happen to match a previous order.
- **Given** an attempt contains N flashcards, **when** I complete the attempt, **then** each of those N flashcards has been asked exactly once.
- **Given** a chapter contains one flashcard, **when** I start a normal quiz for that chapter, **then** that flashcard is asked exactly once and the attempt ends after I submit a non-empty answer.

#### US-12: Retry mistakes

**Responsible:** Amanuel

As a learner, I want to retry questions I answered incorrectly so that I can practise difficult material.

**Acceptance criteria**

- **Given** the most recently completed attempt contains incorrect answers, **when** I choose "Retry Mistakes", **then** a new attempt starts with exactly those incorrectly answered questions, each asked once in a random order.
- **Given** the most recently completed attempt contains incorrect answers, **when** I start a retry, **then** its correct-answer count starts at zero and its total question count equals the number of questions being retried.
- **Given** a retry is in progress and the results file is writable, **when** I submit a non-empty answer to its last question, **then** its result is saved as a separate attempt without changing previous results.
- **Given** the most recently completed attempt has no incorrect answers, **when** I choose "Retry Mistakes", **then** the app explains that there are no questions to retry and does not start a new attempt.

### Shared functionality

Some basic features are needed for the application to work. These are shared responsibilities of the group rather than individual user stories.

- Provide a main menu with options to start a quiz, view past scores, manage flashcards and quit.
- Automatically save each completed quiz or retry as a separate attempt with the chapter, date/time, total questions, correct answers and percentage.
- Keep previous results when new results are saved and make them available after restarting the application.
- Display an error if saving fails, while still showing the learner their final result.
- Handle invalid menu inputs and file errors without crashing.

### Use cases

- Add or edit a flashcard in a chapter.
- Select a chapter and answer all its flashcards in a random order.
- Check answers and view quiz progress.
- View the final score, review mistakes and retry incorrectly answered questions.
- View past scores and filter them by chapter.
- Exit the application while keeping saved flashcards and results.

---

## ✅ Project Requirements

The quiz meets the three requirements in the course reference template.

### 1. Interactive App (Console Input)

The learner can use the terminal to:

- Choose a chapter from a numbered menu.
- Enter short answers and receive feedback.
- See the current question number and final score.
- Add and edit flashcards.
- Review and retry mistakes.
- View previous results and filter them by chapter.

### 2. Data Validation

The application validates input before using or saving it:

- **Menu selections:** Reject options that are not listed, display an error and let the learner try again.
- **Flashcard fields:** Require a chapter, question and correct answer. Empty fields and fields containing only spaces will be rejected.
- **Quiz answers:** Reject empty answers and answers containing only spaces without changing the score or advancing the quiz.
- **Answer comparison:** Ignore capitalization and surrounding spaces; otherwise require an exact match with the predefined answer. For example, `  pArIs  ` will match `Paris`, while `Lyon` will be incorrect.
- **Flashcard files:** Display an error for missing, unreadable or incorrectly formatted files without crashing or overwriting them. An empty file will prevent a quiz from starting and produce an explanatory message.
- **Saving results:** Display an error if saving fails while still showing the learner their final result.

### 3. File Processing

The application reads and saves flashcards and records completed quiz attempts in local CSV files. Saved data remains available after restarting.

**Flashcard file: `data/flashcards.csv`**

Each row contains a chapter, question and predefined answer.

```csv
chapter,question,answer
Geography,What is the capital of France?,Paris
Geography,What is the capital of Portugal?,Lisbon
```

**Results file: `data/results.csv`**

Each completed quiz or retry appends a separate row with the chapter, completion date/time, total questions, correct answers and percentage. Earlier results are preserved.

```csv
chapter,completed_at,total_questions,correct_answers,percentage
Geography,2026-10-28 14:30:00,2,1,50
Geography,2026-10-28 14:35:00,1,1,100
```

These example rows show a two-question quiz followed by a retry of its one incorrect answer. The CSV reader and writer handle quoting for fields containing commas.

---

## ⚙️ Implementation

### Technology

- Language: Python 3.10 or newer.
- Interface: console application.
- Development environment: Visual Studio Code or GitHub Codespaces.
- Storage: local CSV files.
- No external packages are required.

### 📂 Repository Structure

Current structure:

```text
group-b-project/
├── main.py             # main menu and entry point
├── questions.py        # flashcard loading, chapter selection, add and edit
├── quiz.py             # quiz attempts, answer checking, review and retry
├── results.py          # scoring, saving attempts and viewing scores
├── data/
│   ├── flashcards.csv  # study material and saved flashcard changes
│   └── results.csv     # created when the first result is saved
├── LICENSE
└── README.md
```

### How to Run

1. Open the project folder in Visual Studio Code or GitHub Codespaces.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python main.py
   ```

If your system uses `python3`, run `python3 main.py`. The app opens the main menu.

### Function Tree

```mermaid
flowchart TD
    main["main()"] --> quiz["start_quiz()"]
    main --> scores["view_past_scores()"]
    main --> cards["manage_flashcards()"]

    quiz --> load["load_flashcard()"]
    quiz --> chapter["choose_chapter()"]
    quiz --> attempt["run_attempt()"]
    quiz --> review["review_mistakes()"]
    attempt --> check["check_answer()"]
    attempt --> display["show_final_score()"]
    attempt --> save["save_result()"]
    display --> percentage["score_percentage()"]
    save --> percentage

    scores --> load
    scores --> filter["filter_results()"]
    cards --> add["add_flashcard()"]
    cards --> edit["edit_flashcard()"]
    add --> load
    edit --> load
    add --> chapter
    edit --> chapter
    add --> confirm["confirm_save()"]
    edit --> confirm
```

**Quiz flow:** Load flashcards → choose a chapter → shuffle and check answers
→ display and save the score → review, retry, or return to the main menu.
A retry uses only the missed cards and saves a separate attempt.

### Libraries Used

The app uses these Python standard library modules:

| Module | Purpose |
|--------|---------|
| `csv` | Read and write flashcards and quiz results. |
| `random` | Shuffle questions for each attempt. |
| `datetime` | Record when an attempt was completed. |
| `pathlib` | Work with local data-file paths. |
| `pprint` | Display loaded cards when running `questions.py` directly. |

---

## 👥 Team & Contributions

| Name | Assigned stories | Contribution |
|------|------------------|----------------------|
| Marisa | US-01, US-02, US-03 | Add flashcards, calculate and display final scores, and review mistakes. |
| Dahye | US-04, US-05, US-06 | Chapter selection, quiz progress and past-score display. |
| Rui | US-07, US-08, US-09 | Answer checking and feedback, flashcard editing and score filtering. |
| Amanuel | US-10, US-11, US-12 | Flashcard loading, random question order and retrying mistakes. |
| Whole group | Shared functionality | Main menu, saving results, shared error handling and integration. |

## 🤝 Contributing

- Use this repository as a starting point by importing it into your own GitHub account.
- Work only within your own copy — do not push to the original template.
- Commit regularly to track your progress.

The documentation structure follows the [PizzaRP Pizzeria Reference Project](https://github.com/Python-Foundations-Programming/PizzaRP-Pizzeria-Reference-Project), adapted to this group's flashcard quiz.

## 📝 License

This project is developed for educational use as part of the Programming Foundations module and is licensed under the [MIT License](LICENSE).
