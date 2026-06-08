# Quiz Application
# Made by: [Your Name]
# Date: May 2025
# Description: A simple multiple choice quiz game in Python

import random
from questions import quiz_questions

def display_welcome():
    print("=" * 50)
    print("       Welcome to the Python Quiz Game!")
    print("=" * 50)
    print("Rules:")
    print("  - You will be asked 10 multiple choice questions")
    print("  - Enter the option number (1, 2, 3, or 4)")
    print("  - You get 1 point for each correct answer")
    print("=" * 50)
    print()

def ask_question(question_data, question_number):
    print(f"Question {question_number}: {question_data['question']}")
    print()
    
    options = question_data['options']
    for i, option in enumerate(options, 1):
        print(f"  {i}. {option}")
    
    print()
    
    # Keep asking until valid input is given
    while True:
        try:
            user_input = input("Your answer (1-4): ")
            answer = int(user_input)
            
            if answer < 1 or answer > 4:
                print("Please enter a number between 1 and 4!")
                continue
            
            return answer
        
        except ValueError:
            print("Invalid input! Please enter a number.")

def check_answer(user_answer, question_data):
    correct_option = question_data['correct']
    
    if user_answer == correct_option:
        print("Correct! Great job!\n")
        return True
    else:
        correct_text = question_data['options'][correct_option - 1]
        print(f"Wrong! The correct answer was: {correct_option}. {correct_text}\n")
        return False

def show_result(score, total):
    print("=" * 50)
    print("           QUIZ COMPLETED!")
    print("=" * 50)
    print(f"  Your Score: {score} / {total}")
    
    percentage = (score / total) * 100
    print(f"  Percentage: {percentage:.1f}%")
    print()
    
    # Give feedback based on score
    if percentage == 100:
        print("  Perfect score! Outstanding!!")
    elif percentage >= 80:
        print("  Excellent! You did really well!")
    elif percentage >= 60:
        print("  Good job! Keep practicing!")
    elif percentage >= 40:
        print("  Not bad, but there's room to improve.")
    else:
        print("  Keep studying! You'll do better next time.")
    
    print("=" * 50)

def play_quiz():
    display_welcome()
    
    # Randomly pick 10 questions from the question bank
    selected_questions = random.sample(quiz_questions, min(10, len(quiz_questions)))
    
    score = 0
    total = len(selected_questions)
    
    for index, question in enumerate(selected_questions, 1):
        is_correct = False
        user_answer = ask_question(question, index)
        is_correct = check_answer(user_answer, question)
        
        if is_correct:
            score += 1
        
        print("-" * 40)
    
    show_result(score, total)

def main():
    play_quiz()
    
    # Ask if user wants to play again
    print()
    again = input("Do you want to play again? (yes/no): ").strip().lower()
    
    if again == "yes" or again == "y":
        print()
        main()
    else:
        print("\nThanks for playing! Goodbye!")

# This runs the program
if __name__ == "__main__":
    main()
