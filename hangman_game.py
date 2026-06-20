import random
import os

# ANSI Colors
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"
WHITE = "\033[97m"
BOLD = "\033[1m"
RESET = "\033[0m"

# Word list by category
WORD_CATEGORIES = {
    "Technology": [
        ("python", "A popular programming language named after a snake"),
        ("algorithm", "A step-by-step procedure for solving a problem"),
        ("database", "An organized collection of structured data"),
        ("compiler", "Translates source code into machine code"),
        ("framework", "A reusable software environment for development"),
        ("recursion", "A function that calls itself"),
        ("variable", "A container for storing data values"),
        ("debugging", "The process of finding and fixing errors in code"),
        ("interface", "A point of interaction between systems"),
        ("encryption", "Converting data into a coded format"),
        ("bandwidth", "The maximum data transfer rate of a network"),
        ("iteration", "Repeating a process multiple times"),
    ],
    "Animals": [
        ("elephant", "The largest land animal on Earth"),
        ("crocodile", "A large reptile that lives near water"),
        ("penguin", "A flightless bird that lives in cold regions"),
        ("chameleon", "A lizard known for changing color"),
        ("chimpanzee", "Our closest primate relative"),
        ("kangaroo", "An Australian marsupial that hops"),
        ("porcupine", "A rodent covered in sharp quills"),
        ("flamingo", "A pink bird that stands on one leg"),
        ("dolphin", "A highly intelligent marine mammal"),
        ("wolverine", "A fierce, bear-like mammal"),
    ],
    "Countries": [
        ("australia", "The world's largest island continent"),
        ("argentina", "Home to tango and the Andes mountains"),
        ("indonesia", "The world's largest archipelago nation"),
        ("portugal", "Known for explorers and pastel de nata"),
        ("ethiopia", "One of the oldest countries in the world"),
        ("kazakhstan", "The world's largest landlocked country"),
        ("venezuela", "Home to Angel Falls, the world's highest waterfall"),
        ("cambodia", "Home to the ancient temple Angkor Wat"),
        ("zimbabwe", "Named after the Great Zimbabwe ruins"),
        ("switzerland", "Famous for watches, chocolate, and neutrality"),
    ],
    "Science": [
        ("photosynthesis", "How plants convert sunlight into energy"),
        ("evolution", "The process of gradual biological change"),
        ("hypothesis", "A proposed explanation for an observation"),
        ("nucleus", "The control center of a cell"),
        ("atmosphere", "The layers of gas surrounding Earth"),
        ("chromosome", "A thread-like structure carrying genetic info"),
        ("molecule", "The smallest unit of a chemical compound"),
        ("gravity", "The force that attracts objects toward each other"),
        ("neutron", "A neutral subatomic particle in the nucleus"),
        ("ecosystem", "A community of organisms and their environment"),
    ],
    "Movies": [
        ("inception", "A mind-bending film about dreams within dreams"),
        ("interstellar", "A space odyssey about time and black holes"),
        ("gladiator", "A Roman warrior seeks revenge for his family"),
        ("parasite", "A Korean film about class and deception"),
        ("avatar", "A story of humans on the moon Pandora"),
        ("titanic", "A love story set on a doomed ocean liner"),
        ("joker", "The origin story of Batman's famous villain"),
        ("matrix", "A hacker discovers the world is a simulation"),
        ("whiplash", "A drummer pursues perfection at music school"),
    ],
}

HANGMAN_STAGES = [
    f"""{CYAN}
       -----
       |   |
           |
           |
           |
           |
    =========={RESET}""",
    f"""{CYAN}
       -----
       |   |
    {YELLOW}   O{CYAN}   |
           |
           |
           |
    =========={RESET}""",
    f"""{CYAN}
       -----
       |   |
    {YELLOW}   O{CYAN}   |
    {YELLOW}   |{CYAN}   |
           |
           |
    =========={RESET}""",
    f"""{CYAN}
       -----
       |   |
    {YELLOW}   O{CYAN}   |
    {YELLOW}  /|{CYAN}   |
           |
           |
    =========={RESET}""",
    f"""{CYAN}
       -----
       |   |
    {YELLOW}   O{CYAN}   |
    {YELLOW}  /|\\{CYAN}  |
           |
           |
    =========={RESET}""",
    f"""{CYAN}
       -----
       |   |
    {RED}   O{CYAN}   |
    {RED}  /|\\{CYAN}  |
    {RED}  /{CYAN}    |
           |
    =========={RESET}""",
    f"""{CYAN}
       -----
       |   |
    {RED}   O{CYAN}   |
    {RED}  /|\\{CYAN}  |
    {RED}  / \\{CYAN}  |
           |
    =========={RESET}""",
]

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def choose_difficulty():
    print(f"\n{BOLD}{YELLOW}Select Difficulty:{RESET}")
    print(f"  {GREEN}1. Easy{RESET}   — 8 wrong guesses allowed + hint available anytime")
    print(f"  {YELLOW}2. Medium{RESET} — 6 wrong guesses + hint costs 1 guess")
    print(f"  {RED}3. Hard{RESET}   — 4 wrong guesses + no hints")

    while True:
        choice = input(f"\n{BOLD}Enter choice (1/2/3): {RESET}").strip()
        if choice == "1":
            return "Easy", 8, True, False
        elif choice == "2":
            return "Medium", 6, True, True
        elif choice == "3":
            return "Hard", 4, False, False
        else:
            print(f"{RED}Invalid choice. Enter 1, 2, or 3.{RESET}")

def choose_category():
    categories = list(WORD_CATEGORIES.keys())
    print(f"\n{BOLD}{CYAN}Choose a Category:{RESET}")
    for i, cat in enumerate(categories, 1):
        print(f"  {YELLOW}{i}.{RESET} {cat}")
    print(f"  {YELLOW}{len(categories)+1}.{RESET} Random")

    while True:
        choice = input(f"\n{BOLD}Enter choice: {RESET}").strip()
        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(categories):
                return categories[idx]
            elif idx == len(categories):
                return random.choice(categories)
        print(f"{RED}Invalid choice.{RESET}")

def display_word(word, guessed):
    display = ""
    for letter in word:
        if letter in guessed:
            display += f"{GREEN}{BOLD}{letter}{RESET} "
        else:
            display += f"{WHITE}_{RESET} "
    return display.strip()

def display_guessed(guessed, word):
    correct = {l for l in guessed if l in word}
    wrong = {l for l in guessed if l not in word}
    result = ""
    if correct:
        result += f"{GREEN}Correct: {', '.join(sorted(correct))}{RESET}  "
    if wrong:
        result += f"{RED}Wrong: {', '.join(sorted(wrong))}{RESET}"
    return result if result else "None yet"

def play_hangman():
    difficulty, max_wrong, hint_available, hint_costs = choose_difficulty()
    category = choose_category()

    word_data = random.choice(WORD_CATEGORIES[category])
    word, hint_text = word_data
    guessed = set()
    wrong_count = 0
    hint_used = False

    while wrong_count < max_wrong:
        clear()
        remaining = max_wrong - wrong_count
        stage_idx = int((wrong_count / max_wrong) * 6)

        print(f"\n{BOLD}{MAGENTA}{'=' * 45}")
        print(f"   🎮 HANGMAN  |  {difficulty}  |  Category: {category}")
        print(f"{'=' * 45}{RESET}")

        print(HANGMAN_STAGES[min(stage_idx, 6)])

        print(f"\n  {BOLD}Word:{RESET}  {display_word(word, guessed)}")
        print(f"  {BOLD}Letters ({len(word)} letters):{RESET}")
        print(f"  {display_guessed(guessed, word)}")

        # Lives bar
        filled = remaining
        empty = max_wrong - remaining
        bar = f"{GREEN}{'❤️ ' * filled}{RED}{'🖤 ' * empty}{RESET}"
        print(f"\n  Lives: {bar}")

        # Win check
        if all(l in guessed for l in word):
            clear()
            print(f"\n{GREEN}{BOLD}{'=' * 45}")
            print(f"   🎉 YOU WON! The word was '{word.upper()}'!")
            print(f"{'=' * 45}{RESET}")
            print(f"   Wrong guesses: {wrong_count} | Difficulty: {difficulty}")
            return True

        # Hint option
        if hint_available and not hint_used:
            hint_label = f"(costs 1 life)" if hint_costs else "(free)"
            print(f"\n  {CYAN}[H] Get a hint {hint_label}{RESET}")

        guess = input(f"\n  {BOLD}Your guess (letter): {RESET}").lower().strip()

        # Hint
        if guess == 'h' and hint_available and not hint_used:
            hint_used = True
            if hint_costs:
                wrong_count += 1
                print(f"\n  {YELLOW}💡 Hint: {hint_text} (cost 1 life){RESET}")
            else:
                print(f"\n  {YELLOW}💡 Hint: {hint_text}{RESET}")
            input("  Press Enter to continue...")
            continue

        if len(guess) != 1 or not guess.isalpha():
            input(f"  {RED}Enter a single letter. Press Enter...{RESET}")
            continue

        if guess in guessed:
            input(f"  {YELLOW}Already guessed '{guess}'. Press Enter...{RESET}")
            continue

        guessed.add(guess)

        if guess in word:
            input(f"  {GREEN}✅ '{guess}' is in the word! Press Enter...{RESET}")
        else:
            wrong_count += 1
            input(f"  {RED}❌ '{guess}' is not in the word! Press Enter...{RESET}")

    # Game over
    clear()
    print(HANGMAN_STAGES[6])
    print(f"\n{RED}{BOLD}{'=' * 45}")
    print(f"   💀 GAME OVER! The word was '{word.upper()}'")
    print(f"{'=' * 45}{RESET}")
    print(f"   {CYAN}Hint was: {hint_text}{RESET}")
    return False

def main():
    clear()
    print(f"\n{BOLD}{MAGENTA}{'=' * 45}")
    print("        🎮 HANGMAN — CodeAlpha")
    print(f"{'=' * 45}{RESET}")

    wins = losses = 0

    while True:
        result = play_hangman()
        if result:
            wins += 1
        else:
            losses += 1

        print(f"\n  {BOLD}Score — {GREEN}Wins: {wins}{RESET}  {RED}Losses: {losses}{RESET}")
        again = input(f"\n  {BOLD}Play again? (yes/no): {RESET}").lower().strip()
        if again not in ("yes", "y"):
            print(f"\n{CYAN}Thanks for playing! Final score — Wins: {wins}, Losses: {losses}{RESET}\n")
            break

if __name__ == "__main__":
    main()
