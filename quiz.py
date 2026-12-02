# =============================================
# quiz.py
# Author(s): Rui Goncalves Pereira
# Created on Tue 17/11/2026
# =============================================

def check_answer(answer, question_answer):
    while answer.strip() == "":
        print("Please enter an answer")
        answer = input("Answer:")

    if answer.strip().lower() != question_answer.strip().lower():
        print(f"Incorrect!\nCorrect answer: {question_answer}")
        return 0
    print("Correct!")
    return 1
        
    

result = check_answer("", "True")
print(result)

# reviw mistakes 
def review_mistakes(mistakes):

    print("\n--- REVIEW YOUR MISTAKES ---")
    
    if len(mistakes) == 0:
    print("No mistakes to review.")
    
    else:
    for item in mistakes:
            print("\nQuestion:")
            print(item["question"])
            print(f"Your answer: {item['user_answer']}")
            print(f"Correct answer: {item['correct_answer']}")

# ----------------------------------
# Author: Dahye Kim
# Created on Wed 02/12/2026
# ----------------------------------

# Show quiz progress 

def run_quiz(questions):
    total = len(questions)
    score = 0
    number = 1

for question in questions:
    print('Question ' + str(number) + ' of ' + str(total))
    print(question[0])

    answer = input('Your answer: ')
    while answer.strip() == '':
        print('Please enter an answer.')
        answer = input('Your answer: ')

    if answer.strip().lower() == question[1].lower():
        score = score + 1

    number = number + 1

print('Quiz finished!')
print('Your result: ' + str(score) + ' / ' + str(total))

