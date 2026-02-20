# ==================================================
# HANGMAN GAME
# Features:
# - Difficulty Levels (Easy / Medium / Hard)
# - Words are unique per difficulty
# - Clues for each word
# - "hint" command reveals a letter (costs 1 try)
# - Score System
# - High Scores CSV
# - TOP 5 Leaderboard (Auto Sorted)
# ==================================================

import random
import csv
import os

# --------------------------------------------------
# WORD DATABASE (category -> difficulty -> list of {word, clue})
# --------------------------------------------------
WORDS = {
    "programming": {
        "easy": [
            {"word": "python", "clue": "Popular programming language named after a comedy group"},
            {"word": "loop", "clue": "Repeats code until a condition changes"},
            {"word": "bug", "clue": "A mistake in the code"},
            {"word": "array", "clue": "A list-like data structure"},
            {"word": "class", "clue": "Blueprint for creating objects"},
        ],
        "medium": [
            {"word": "variable", "clue": "Named storage for a value"},
            {"word": "function", "clue": "Reusable block of code"},
            {"word": "boolean", "clue": "True or False"},
            {"word": "recursion", "clue": "When a function calls itself"},
            {"word": "iterator", "clue": "Object that lets you loop over data"},
        ],
        "hard": [
            {"word": "polymorphism", "clue": "One interface, many forms"},
            {"word": "asynchronous", "clue": "Non-blocking, concurrent execution model"},
            {"word": "serialization", "clue": "Turn objects into bytes or text"},
            {"word": "idempotent", "clue": "Same result no matter how many repeats"},
            {"word": "memoization", "clue": "Cache results to speed up future calls"},
        ],
    },
    "technology": {
        "easy": [
            {"word": "computer", "clue": "Electronic device that processes data"},
            {"word": "keyboard", "clue": "You type on it"},
            {"word": "screen", "clue": "You look at it while using a PC"},
            {"word": "mouse", "clue": "Pointer device"},
            {"word": "router", "clue": "Distributes internet in your home"},
        ],
        "medium": [
            {"word": "internet", "clue": "Global network of networks"},
            {"word": "software", "clue": "Programs that run on devices"},
            {"word": "firmware", "clue": "Software stored on hardware chips"},
            {"word": "protocol", "clue": "Rules for how devices communicate"},
            {"word": "encryption", "clue": "Protects data by scrambling it"},
        ],
        "hard": [
            {"word": "virtualization", "clue": "Run multiple OSes on one machine"},
            {"word": "microservices", "clue": "Small, independent services that work together"},
            {"word": "containerization", "clue": "Package apps with dependencies"},
            {"word": "observability", "clue": "Understand system state from outputs"},
            {"word": "orchestration", "clue": "Automate deployment and scaling of services"},
        ],
    },
    "general": {
        "easy": [
            {"word": "holiday", "clue": "A day of celebration or rest"},
            {"word": "garden", "clue": "Place where plants are grown"},
            {"word": "banana", "clue": "Curved yellow fruit"},
            {"word": "school", "clue": "Place where students learn"},
            {"word": "family", "clue": "Your closest relatives"},
        ],
        "medium": [
            {"word": "elephant", "clue": "Largest land animal"},
            {"word": "mountain", "clue": "Very large hill"},
            {"word": "picture", "clue": "Another word for image"},
            {"word": "diamond", "clue": "Precious gemstone and a shape"},
            {"word": "journey", "clue": "Travel from one place to another"},
        ],
        "hard": [
            {"word": "labyrinth", "clue": "Complex maze"},
            {"word": "crescendo", "clue": "Gradual increase in loudness"},
            {"word": "serendipity", "clue": "Finding good things by chance"},
            {"word": "ephemeral", "clue": "Lasting a very short time"},
            {"word": "chiaroscuro", "clue": "Art technique with light and shadow contrast"},
        ],
    },
}

# --------------------------------------------------
# DIFFICULTY SETTINGS
# attempts = allowed mistakes
# multiplier = score weight
# --------------------------------------------------
DIFFICULTY = {
    "1": {"name": "Easy", "attempts": 8, "multiplier": 1, "key": "easy"},
    "2": {"name": "Medium", "attempts": 6, "multiplier": 2, "key": "medium"},
    "3": {"name": "Hard", "attempts": 5, "multiplier": 3, "key": "hard"},
}

# HANGMAN VISUAL STAGES
HANGMAN_PICS = [
    """
   -----
   |   |
       |
       |
       |
       |
=========
""",
    """
   -----
   |   |
   O   |
       |
       |
       |
=========
""",
    """
   -----
   |   |
   O   |
   |   |
       |
       |
=========
""",
    """
   -----
   |   |
   O   |
  /|   |
       |
       |
=========
""",
    """
   -----
   |   |
   O   |
  /|\\  |
       |
       |
=========
""",
    """
   -----
   |   |
   O   |
  /|\\  |
  /    |
       |
=========
""",
    """
   -----
   |   |
   O   |
  /|\\  |
  / \\  |
       |
=========
""",
]

# --------------------------------------------------
# SAVE HIGH SCORE
# --------------------------------------------------
def save_high_score(name, score, difficulty, word):
    file_exists = os.path.isfile("highscores.csv")
    with open("highscores.csv", "a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Name", "Score", "Difficulty", "Word"])
        writer.writerow([name, score, difficulty, word])

# --------------------------------------------------
# LEADERBOARD (TOP 5 SORTED)
# --------------------------------------------------
def view_leaderboard():
    try:
        scores = []
        with open("highscores.csv", "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                scores.append({
                    "name": row["Name"],
                    "score": int(row["Score"]),
                    "difficulty": row["Difficulty"],
                    "word": row["Word"]
                })

        scores.sort(key=lambda x: x["score"], reverse=True)

        print("\n🏆 TOP 5 LEADERBOARD")
        print("--------------------------------")
        for i, player in enumerate(scores[:5], start=1):
            print(f"{i}. {player['name']} - {player['score']} pts ({player['difficulty']})")
    except FileNotFoundError:
        print("No leaderboard yet. Play a game first!")

# --------------------------------------------------
# SELECT CATEGORY
# --------------------------------------------------
def choose_category():
    print("\nChoose category:")
    categories = list(WORDS.keys())
    for c in categories:
        print("-", c)
    choice = input("Category: ").strip().lower()
    if choice not in WORDS:
        print("Invalid category. Using 'general'.")
        choice = "general"
    return choice

# --------------------------------------------------
# SELECT DIFFICULTY
# --------------------------------------------------
def choose_difficulty():
    print("\nSelect Difficulty:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")
    choice = input("Choice: ").strip()
    if choice not in DIFFICULTY:
        print("Invalid choice. Using Easy.")
        choice = "1"
    return DIFFICULTY[choice]

# --------------------------------------------------
# SELECT WORD (by category + difficulty)
# --------------------------------------------------
def choose_word(category, difficulty_key):
    pool = WORDS[category].get(difficulty_key, [])
    if not pool:
        # Safety fallback
        pool = WORDS["general"]["easy"]
    selection = random.choice(pool)
    return selection["word"], selection["clue"]

# --------------------------------------------------
# DISPLAY WORD PROGRESS
# --------------------------------------------------
def display_word(word, guessed):
    output = ""
    for letter in word:
        if letter in guessed:
            output += letter + " "
        else:
            output += "_ "
    print("\nWord:", output.strip())

# --------------------------------------------------
# MAIN GAME LOGIC
# --------------------------------------------------
def play_game():
    player = input("\nEnter your name: ").strip() or "Player"

    difficulty = choose_difficulty()
    category = choose_category()
    word, clue = choose_word(category, difficulty["key"])

    guessed_letters = []
    wrong_guesses = 0
    max_attempts = difficulty["attempts"]

    print(f"\n🎮 Game Started ({difficulty['name']} Mode) | Category: {category.title()}")
    print(f"💡 Clue: {clue}")
    print('👉 Tip: Type a single letter to guess, or type "hint" to reveal a letter (-1 try).')

    while True:
        print(HANGMAN_PICS[min(wrong_guesses, len(HANGMAN_PICS) - 1)])
        display_word(word, guessed_letters)

        remaining = max_attempts - wrong_guesses
        print(f"Remaining tries: {remaining}")
        if remaining == 1:
            print("⚠ FINAL WARNING: One mistake left!")

        guess = input('Guess letter (or type "hint"): ').strip().lower()

        # --- HINT COMMAND ---
        if guess == "hint":
            unrevealed_letters = [ch for ch in set(word) if ch not in guessed_letters]
            if not unrevealed_letters:
                print("No letters left to reveal.")
                continue

            reveal = random.choice(unrevealed_letters)
            guessed_letters.append(reveal)
            wrong_guesses += 1  # costs 1 try
            print(f"💡 Hint used: revealed the letter '{reveal}'. (-1 try)")
            display_word(word, guessed_letters)

            # WIN CHECK after hint
            if all(letter in guessed_letters for letter in word):
                score = len(word) * difficulty["multiplier"]
                print("\n🎉 YOU WIN!")
                print("Word:", word)
                print("Score:", score)
                save_high_score(player, score, difficulty["name"], word)
                break

            # LOSS CHECK after hint
            if wrong_guesses >= max_attempts:
                print(HANGMAN_PICS[-1])
                print("\n💀 YOU WERE HANGED!")
                print("Word was:", word)
                break

            continue  # next loop iteration

        # --- REGULAR GUESS VALIDATION ---
        if len(guess) != 1 or not guess.isalpha():
            print('Enter one valid letter (a-z), or type "hint".')
            continue

        if guess in guessed_letters:
            print("Already guessed.")
            continue

        guessed_letters.append(guess)

        if guess not in word:
            wrong_guesses += 1
            print("❌ Wrong guess")
        else:
            print("✅ Correct!")

        # WIN CHECK
        if all(letter in guessed_letters for letter in word):
            score = len(word) * difficulty["multiplier"]
            print("\n🎉 YOU WIN!")
            print("Word:", word)
            print("Score:", score)
            save_high_score(player, score, difficulty["name"], word)
            break

        # LOSS CHECK
        if wrong_guesses >= max_attempts:
            print(HANGMAN_PICS[-1])
            print("\n💀 YOU WERE HANGED!")
            print("Word was:", word)
            break

# --------------------------------------------------
# MAIN MENU
# --------------------------------------------------
def menu():
    while True:
        print("\n===== HANGMAN MENU =====")
        print("1. Start Game")
        print("2. View Leaderboard (Top 5)")
        print("3. Exit")

        choice = input("Select option: ").strip()
        if choice == "1":
            play_game()
        elif choice == "2":
            view_leaderboard()
        elif choice == "3":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice.")

# Runs menu when script is executed
if __name__ == "__main__":
    menu()