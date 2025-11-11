-->> Jeu du Pendu (Hangman)

Un petit jeu du Pendu en Python 🎯
Le but est de deviner un mot caché, lettre par lettre, avant d’épuiser toutes tes vies !

-->> Description du projet

Ce projet est une version console du jeu classique Hangman (Le Pendu).
Le joueur doit deviner un mot choisi aléatoirement parmi une liste.
Chaque mauvaise réponse fait perdre une vie et affiche progressivement le dessin du pendu.
Le jeu se termine quand :

Le mot est entièrement découvert ✅

Ou toutes les vies sont perdues ❌

-->> Fonctionnalités

Choix aléatoire du mot secret.

Affichage progressif du pendu selon le nombre d’erreurs.

Suivi des lettres correctes déjà trouvées.

Gestion des vies et du message de fin (victoire ou défaite).

Interface simple dans le terminal.

-->> Exemple d’exécution
_ _ _ _ _

Devine une lettre : a
_ a _ _ _

Devine une lettre : e
Mauvaise lettre ! Il te reste 5 vie(s)

  +---+
  |   |
  0   |
      |
      |
      |
 ==========

Devine une lettre : c
c a _ _ _

...

*********************** Tu as gagné ! ***********************

-->> Structure du code -->>
Le code est divisé en plusieurs parties :

Liste des dessins du pendu (stage) : affiche la progression du pendu.

Liste de mots (words) : contient les mots possibles à deviner.

Variables principales :

lives : nombre de vies restantes.

correct_letter : liste des lettres trouvées.

GameOver : contrôle la boucle du jeu.

Boucle principale : demande à l’utilisateur une lettre, met à jour l’affichage, et vérifie la victoire ou la défaite.