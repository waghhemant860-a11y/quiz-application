# Python Quiz Application

A simple command-line quiz game built using Python. This project was made as part of my internship assignment during 1st year of B.Tech.

---

## About the Project

This is a multiple-choice quiz application that runs in the terminal. It randomly picks 10 questions from a question bank and scores the user at the end.

I built this to practice Python basics like loops, functions, exception handling, and working with lists and dictionaries.

---

## Features

- 15 Python/CS related multiple choice questions
- Randomly selects 10 questions each time you play
- Validates user input and handles wrong entries
- Shows correct answer if you get it wrong
- Gives a final score with percentage and feedback
- Option to play again after finishing

---

## Concepts Used

- Input/Output operations
- Functions
- Loops and conditional statements
- Exception Handling (try/except)
- Lists and Dictionaries
- Randomization using random module
- Modular code (split into two files)

---

## File Structure

```
quiz-application/
|
├── quiz.py          # Main program file
├── questions.py     # All quiz questions stored here
└── README.md        # Project documentation
```

---

## How to Run

Make sure Python 3 is installed on your system.

Clone the repository:
```bash
git clone https://github.com/yourusername/quiz-application.git
cd quiz-application
```

Run the program:
```bash
python quiz.py
```

No extra libraries needed.

---

## Sample Output

```
==================================================
       Welcome to the Python Quiz Game!
==================================================
Rules:
  - You will be asked 10 multiple choice questions
  - Enter the option number (1, 2, 3, or 4)
  - You get 1 point for each correct answer
==================================================

Question 1: Which keyword is used to define a function in Python?

  1. function
  2. define
  3. def
  4. func

Your answer (1-4): 3
Correct! Great job!
```

---

## What I Learned

Building this project helped me understand how to break a program into smaller functions, handle wrong inputs using try-except so the program doesn't crash, store data using dictionaries, and use the random module to shuffle questions every time.

---

## Future Improvements

- Add a timer for each question
- Save high scores to a file
- Add more question categories
- Build a GUI version using Tkinter

---

## Author

GitHub: [@Manishvispute](https://github.com/Manishvispute)
