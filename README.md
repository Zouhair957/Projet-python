# Projet-python
# Kart-Engine – Jeu de course 2D

## Présentation du projet

Kart-Engine est un jeu de course en 2D développé en Python avec la bibliothèque Pygame. Il permet à deux joueurs de s'affronter sur un même clavier, sur différents circuits.

Le jeu s'inspire de jeux de course comme *Mario Kart* et *Trackmania*. Il propose notamment un système de déplacement des voitures, des collisions, des checkpoints, des boosts et une gestion des tours de circuit.

Le projet est organisé selon l'architecture Modèle-Vue-Contrôleur (MVC), afin de séparer la gestion du jeu, son affichage et les interactions avec le clavier.

## Auteurs

- Colas Letient
- Zouhair Hassani

## Installation

### 1. Récupérer le projet

Cloner le dépôt GitHub et accéder au dossier du projet :

```bash
git clone https://github.com/Zouhair957/Projet-python
cd Projet-python
```

### 2. Créer un environnement virtuel

```bash
python3 -m venv env_projet
```

### 3. Activer l'environnement virtuel

**Sur macOS / Linux :**

```bash
source env_projet/bin/activate
```

**Sur Windows :**

```powershell
.\env_projet\Scripts\activate
```

### 4. Installer les dépendances

Une fois l'environnement activé, installer les bibliothèques nécessaires :

```bash
pip install -r requirements.txt
```

## Lancement du jeu

Pour démarrer une partie, exécuter la commande suivante depuis le dossier du projet :

```bash
python3 main.py
```

Sur certains systèmes, il peut être nécessaire d'utiliser `python` à la place de `python3`.

## Commandes

Les deux joueurs utilisent le même clavier pour contrôler leur voiture.

| Actions | Joueur 1 | Joueur 2 |
|---|---|---|
| Accélérer | Z / W | Flèche haut |
| Freiner / Reculer | S | Flèche bas |
| Tourner à gauche | Q / A | Flèche gauche |
| Tourner à droite | D | Flèche droite |

## Utilisation de l'intelligence artificielle

Des outils d'intelligence artificielle ont été utilisés ponctuellement comme aide au cours du développement, notamment pour clarifier certaines notions, explorer des pistes de résolution de problèmes, améliorer la rédaction de la documentation ainsi que la lecture et l'aide a la rédaction des documentations pygame.

Les choix techniques, le développement et l'intégration des différentes fonctionnalités ont été réalisés dans le cadre du travail du groupe. Les suggestions proposées par ces outils ont servi de support et ont été adaptées aux besoins du projet.
Nous avons utilisé l'IA Gemini, uniquement.

## Technologies utilisées

- **Python** : langage de programmation utilisé pour le développement.
- **Pygame** : bibliothèque utilisée pour l'affichage, les déplacements et les interactions avec le jeu.
- **JSON** : format utilisé pour stocker les données des circuits.
- **Git / GitHub** : gestion et partage du code source.


