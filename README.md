# 🎮 Hangman Game — CodeAlpha Python Internship

A feature-rich terminal-based Hangman game built with Python, featuring multiple difficulty levels, word categories, a hint system, and colorful ASCII visuals.

---

## 📌 Project Overview

This project is a classic Hangman word-guessing game implemented in Python. The player guesses a hidden word one letter at a time before running out of lives. The game features colored terminal output, multiple categories, difficulty settings, and a live score tracker.

---

## ✨ Features

- 🎯 **3 Difficulty Levels** — Easy (8 lives), Medium (6 lives), Hard (4 lives)
- 📂 **5 Word Categories** — Technology, Animals, Countries, Science, Movies
- 💡 **Hint System** — Every word has a unique hint clue
- 🎨 **Colored ASCII Art** — Hangman turns red as you lose lives
- ❤️ **Lives Bar** — Visual heart indicator for remaining guesses
- 🏆 **Score Tracker** — Tracks wins and losses across multiple rounds
- 🔄 **Play Again** — Keeps running until the player exits

---

## 🗂️ Project Structure

```
CodeAlpha_HangmanGame/
│
├── hangman_v2.py       # Main game file
└── README.md           # Project documentation
```

---

## 🚀 How to Run

### Prerequisites
- Python 3.x installed

### Steps
```bash
# Clone the repository
git clone https://github.com/luckyyydude/CodeAlpha_HangmanGame.git

# Navigate into the folder
cd CodeAlpha_HangmanGame

# Run the game
python3 hangman_v2.py
```

> **Note:** No external libraries required. Uses only Python built-ins.

---

## 🎮 How to Play

1. Select a **difficulty level** (Easy / Medium / Hard)
2. Choose a **word category** or pick Random
3. Guess one **letter at a time**
4. Type `H` to use a hint (availability depends on difficulty)
5. Guess the full word before running out of lives to win!

---

## 🧠 Key Concepts Used

| Concept | Usage |
|---|---|
| `random` | Random word selection |
| `os` | Screen clearing between turns |
| `while` loop | Game loop and input validation |
| `if-elif-else` | Game logic and guess checking |
| `sets` | Tracking guessed letters |
| `f-strings` | Colored terminal output with ANSI codes |
| `functions` | Modular game structure |
| `lists & tuples` | Word list with hints |
| `dictionaries` | Word categories |

---

## 📸 Sample Output

```
=============================================
   🎮 HANGMAN  |  Medium  |  Category: Technology
=============================================

       -----
       |   |
       O   |
      /|\  |
           |
           |
    ==========

  Word:  p _ t h _ n
  Correct: h, p, t   Wrong: z, x
  Lives: ❤️ ❤️ ❤️ ░ ░ ░
```

---

## 👨‍💻 Author

**Lucky** — BCA Student, Amity University Jharkhand
GitHub: [@luckyyydude](https://github.com/luckyyydude)
Internship: CodeAlpha Python Programming Internship