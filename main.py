import random
import time
from idlelib.debugobj_r import remote_object_tree_item

import nltk
from nltk.corpus import wordnet

import json
import os

file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scores.txt")

nltk.download('wordnet', quiet=True)
nltk.download('omw-2.0', quiet=True)
translation_table = str.maketrans("éèêëàâäùûüîïôöç", "eeeeaaaauuiiocc")
"""Global Variables"""
available_languages = ["eng", "fra"]
selected_language = 1
selected_word = ""
word_played = []
tried = []
username = ""
current_level = 0
user_score = 0
life_points = 6
score = 0
score_bonus = { 1 : 30, 2: 20, 3:10}
exit = False
etapes = [
        # 0: Rien
        """
        ---
        |
        |
        |
        |
        """,
        # 1: Tête
        """
        ---
        |   O
        |
        |
        |
        """,
        # 2: Corps
        """
        ---
        |   O
        |   |
        |
        |
        """,
        # 3: Bras gauche
        """
        ---
        |   O
        |  /|
        |
        |
        """,
        # 4: Bras gauche et droit
        """
        ---
        |   O
        |  /|\\
        |
        |
        """,
        # 5: Jambe gauche
        """
        ---
        |   O
        |  /|\\
        |  /
        |
        """,
        # 6: Perdu (Jambe gauche et droite)
        """
        ---
        |   O
        |  /|\\
        |  / \\
        |
        """
    ]


def get_random_word_lang(length, lang='eng'):
    """Get a random word from the list of available languages"""
    words = [
        word for word in wordnet.all_lemma_names(lang=lang)
        if len(word) == length and word.isalpha()
    ]
    return random.choice(words) if words else None

def select_language():
    """Select the language from the list of available languages"""
    global selected_language
    while True:
        print("Select a language from the following options:")
        print("1. English")
        print("2. French")
        print("Type 1 or 2")
        user_input = input()
        if user_input.isnumeric() and user_input in ["1", "2"]:
            selected_language = int(user_input) - 1  # index into available_languages
            break

def getUserName():
    """ Return the user name """
    global username  # was a local: the name never reached the global
    print("Write your username here:")
    username = input().strip() or "anonymous"
    print("Welcome " + username + "!")

def selectRandomCharacter():
    """ Return a random character from the list of selected word """
    index = random.randint(0, len(selected_word) - 1)

    global word_played
    word_played[index ] = selected_word[index]

def findAllPositions(substring):
    """ Return a list of all positions starting from substring """
    positions = []

    start = 0
    while True:
        start = selected_word.find(substring, start)
        if start == -1:
            break
        positions.append(start)
        start += len(substring)

    return positions

def wordGuessed(round):
    """ Return true if word is guessed or not"""
    global score
    if selected_word == ''.join(word_played):
        score += score_bonus.get(round) + (len(selected_word) * 10)
        print("You guessed the word!")
        print("Your score is: ", score)
        return True

def load_scores():
    """ Load scores from file"""
    try:
        with open(file_path) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_score():
    """ Save scores to file"""
    scores = load_scores()
    scores[username] = max(score, scores.get(username, 0))  # keep the highest
    with open(file_path, "w") as f:
        json.dump(scores, f, indent=2)

def show_scores():
    """ Display scores """
    top = sorted(load_scores().items(), key=lambda kv: -kv[1])[:5]
    print("\n========== Top 5 ==========")
    for rank, (name, pts) in enumerate(top, 1):
        print(f"{rank}. {name:<15} {pts}")
    if not top:
        print("No scores yet")
    print()

def hasLife():
    """ Return true if user has enough life"""
    return life_points > 0


def display():
    """ Display user input """
    print(etapes[min(6 - life_points, 6)])
    print("  Word :", " ".join(word_played))
    lives = max(life_points, 0)
    print("  Lives:", "♥" * lives + "♡" * (6 - lives))
    print("  Tried:", " ".join(tried) or "-")
    print()

def processUserInput():
    """ Process user input """
    global word_played, life_points
    round = 0
    display()
    while hasLife():
        userIn = input("Your guess (letter or word): ").strip().lower()
        if len(userIn) == 0:
            continue
        if len(userIn) > 1 and len(userIn) < len(word_played) :
            print("Please enter only one letter at a time or the entire word")
            continue
        for i in userIn:
            if i in selected_word:
                positions = findAllPositions(i)
                for position in positions:
                    word_played[position] = i
            else:
                life_points -= 1
        if userIn not in tried:
            tried.append(userIn)
        display()
        round+=1
        if wordGuessed(round):
            break

def level_gameplay():
    """ Level gameplay Loop, each level has its word and tried."""

    global selected_word
    global current_level
    selected_word = str(get_random_word_lang(current_level + 5, available_languages[selected_language])).lower().translate(translation_table)
    print(selected_word)
    global word_played,exit
    word_played = [ "_" for i in selected_word]

    selectRandomCharacter()

    tried.clear()
    print(f"\n========== Level {current_level + 1} ==========")
    print(f"A word of {len(selected_word)} letters has been selected\n")
    processUserInput()
    print("Do you want to play again? (y/n)")
    if input().strip().lower() != "y":
        exit = True
    current_level += 1

def gameLoop():
    """ Core Game loop"""
    while hasLife():
        print("Let the game begin!")
        print("Selecting a word!!")
        level_gameplay()
        if exit:
            break
    save_score()
    print("========== Result ============")
    print("Final score is: ", score)
    print(f"selected word is : ", selected_word)
    print(f"Your guess", word_played)

def init():
    """ Initialise the game variables"""
    global life_points, current_level, score, word_played, exit
    exit = False
    life_points = 6
    current_level = 0
    score = 0
    word_played = []
def menu():
    """ Main Menu Loop"""
    while True:
        print("Welcome to Dead Man game!")
        print("1- Play")
        print("2- Show scores")
        print("3- Quit")
        user_choice = input()
        if  user_choice == "1":
            init()
            select_language()
            getUserName()
            gameLoop()
        elif user_choice == "2":
            show_scores()
        elif user_choice == "3":
            quit()
def main():
    menu()

if __name__ == "__main__":
    main()