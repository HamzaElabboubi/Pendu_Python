import random

# Étapes du pendu
stage = [
    """ 
    +---+
    |   |
        |
        |
        |
        |
    =========    
    """,
    """ 
    +---+
    |   |
    0   |
        |
        |
        |
    ========
    """,
    """ 
    +---+
    |   |
    0   |
    |   |
        |
        |
    ========
    """,
    """ 
    +---+
    |   |
    0   |
   /|\  |
        |
        |
    ========
    """,
    """ 
    +---+
    |   |
    0   |
   /|\  |
        |
   /    |
    ========
    """,
    """ 
    +---+
    |   |
    0   |
   /|\  |
        |
   / \  |
    ========
    """
]

# Liste de mots possibles
words = ["camel", "cat", "dog"]
getword = random.choice(words)
lives = 6
correct_letter = []
GameOver = False

# Création du placeholder
placeholder = "_" * len(getword)
#print("Mot secret :", getword)  # (pour tester)
print(placeholder)

while not GameOver:
    yourchoice = input("Devine une lettre : ").lower()
    display = ""

    for i in getword:
        if i == yourchoice:
            correct_letter.append(yourchoice)
            display += i
        elif i in correct_letter:
            display += i
        else:
            display += "_"

    print(display)

    if yourchoice not in getword:
        lives -= 1
        print(f"Mauvaise lettre ! Il te reste {lives} vie(s)")
        mistakes = 5 - lives
        if mistakes >= len(stage):
            mistakes = len(stage) - 1
        print(stage[mistakes])  # affichage sécurisé

        if lives == 0:
            GameOver = True
            print(f"*********************** Game Over ! Le mot était : {getword} ***********************" )

    if "_" not in display:
        GameOver = True
        print("*********************** Tu as gagné ! ***********************")
