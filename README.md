# English-spell-checker
A simple English spell checker built with Python.

About the Project

This project is a basic English spell checker that helps users find possible spelling corrections for incorrectly typed words.

It uses a dictionary of 50,000 common English words and a weighted distance algorithm to find the closest matching word.

Features

- Checks English words.
- Suggests possible spelling corrections.
- Considers neighboring keys on a QWERTY keyboard.
- Uses word frequency to choose between equally scored suggestions.
- Supports continuous word input.
- Simple command-line interface.

Technologies Used

- Python
- wordfreq library

Installation

First, install the required library:

pip install -r requirements.txt

How to Run

Run the following command:

python spell_checker.py

Enter an English word when prompted.

Type "exit" to quit the program.

Project Structure

English-Spell-Checker/

│

├── spell_checker.py

├── requirements.txt

├── README.md

└── .gitignore

Purpose

This is one of my first Python projects, created to practice Python programming, working with dictionaries, string processing, and basic spelling correction algorithms.

👨‍💻 Author

Created by hamidreza as a personal learning project.

