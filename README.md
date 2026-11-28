# 🎯 Pendu Arena

Projet réalisé par **Kévin MADIVANANE** et **Ahmed KHIARI** – Novembre 2026

---

## 📖 À propos

**Pendu Arena** est une version compétitive du jeu du pendu, jouable dans le terminal en Python.

Le pendu est un jeu très connu, simple et divertissant… mais on y joue une fois, puis on arrête. Notre but : **lui donner plus de vie et donner envie d'y rejouer**, en transformant un simple divertissement en une petite compétition entre joueurs.

## 🎮 Le jeu de base

- Un mot secret est choisi ; le joueur doit le deviner.
- Le mot est affiché sous forme de tirets : un tiret par lettre.
- Le joueur propose une lettre à la fois (ou tente le mot entier) :
  - lettre présente → elle est révélée à toutes ses positions ;
  - lettre absente → on ajoute un morceau au pendu et on perd une vie.
- **Victoire** : le mot est trouvé avant que le pendu soit complet.
- **Défaite** : le pendu est complet (6 erreurs).

## 🚀 Ce qui rend Pendu Arena différent

| Fonctionnalité | Description |
|---|---|
| **Plusieurs niveaux** | Chaque mot trouvé fait passer au niveau suivant, avec un mot plus long. Le mot est tiré au hasard grâce à la bibliothèque `random`, et une lettre est révélée dès le départ pour lancer la partie. |
| **Score cumulé** | Quand le joueur trouve le mot, il gagne **10 × la longueur du mot** + un **bonus de rapidité** : **+30** s'il trouve du 1ᵉʳ coup, **+20** au 2ᵉ coup, **+10** au 3ᵉ coup. Le score **s'additionne à chaque niveau passé** : plus on est rapide et plus on enchaîne de niveaux, plus on marque. |
| **Tableau des scores** | Le nom et le score de chaque joueur sont affichés dans un Top 5 pour comparer les résultats. Chaque joueur voit sa place au classement et veut faire mieux que les autres : on rejoue pour battre les scores ! |
| **Sauvegarde des scores** | À la fin de la partie, le score est enregistré dans un fichier `scores.txt` au format JSON, créé à côté de `main.py`. La bibliothèque `json` sert à lire et écrire les scores, et `os` à retrouver l'emplacement du fichier. Pour chaque joueur, seul son **meilleur score** est conservé. |
| **Deux langues** | Les mots peuvent être tirés en **français** ou en **anglais**. La bibliothèque `nltk` (corpus WordNet) fournit les listes de mots dans les deux langues. Les accents sont retirés des mots français pour faciliter la saisie. |

## ▶️ Lancer le jeu

```bash
python main.py
```

1. Choisissez **Play**, puis la langue (anglais ou français).
2. Entrez votre nom de joueur.
3. Devinez le mot : tapez une **lettre** ou le **mot entier**.
4. Enchaînez les niveaux pour faire grimper votre score !

## 👥 Auteurs

- Kévin MADIVANANE
- Ahmed KHIARI
