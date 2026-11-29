---
title: Projet Python
---

# Projet Python : Mini-Maze (petit labyrinthe)

<link rel="stylesheet" href="../../assets/style.css" />


## Séance 3 et demi : Tiles et tilemap

### Partie 1 : code d'explication 
Il est possible de générer votre décor de plusieurs manières :  
• Une **tile** (tuile) est un petit carré de 8 × 8 pixels dessiné dans une banque d'images. On la repère par sa case (colonne, ligne) dans cette banque : *la tuile (2, 0) commence au pixel (16, 0)*.  
• Une **tilemap** est une grille qui range, pour chaque case du niveau, la tuile à afficher. Elle ne contient pas d'images, seulement des références (colonne, ligne).  
• **bltm** dessine d'un coup une zone de la tilemap à l'écran.
Le programme fabrique quatre tuiles, remplit la carte à partir d'un plan écrit en texte, puis affiche la case survolée par la souris.  

<div style="display: flex; flex-direction:column;  text-align: center; ">
  <img style="margin: auto;" src="./bltm.png" alt="Bltm" width="800" />
</div>

Voici un petit programme pour comprendre les tuiles, testez le ! 

```python
import pyxel

TAILLE = 8   # une tuile = 8 x 8 pixels

# Les tuiles, repérées par (colonne, ligne) dans la banque d'images 0
SOL, MUR, EAU, PIECE = (0, 0), (1, 0), (2, 0), (3, 0)

pyxel.init(128, 128, title='Tuiles')
pyxel.mouse(True)

# 1) Dessiner le jeu de tuiles dans la banque d'images 0
img = pyxel.images[0]
img.rect(0, 0, 8, 8, 3)        # SOL : vert foncé
img.pset(2, 3, 11)             #       quelques brins d'herbe
img.pset(5, 6, 11)
img.rect(8, 0, 8, 8, 5)        # MUR : gris
img.rectb(8, 0, 8, 8, 1)       #       avec un contour sombre
img.rect(16, 0, 8, 8, 12)      # EAU : bleu
img.line(18, 3, 21, 3, 6)      #       un reflet
img.rect(24, 0, 8, 8, 3)       # PIECE : fond vert...
img.circ(28, 4, 2, 10)         #         ...et disque jaune

# 2) Remplir la tilemap 0 à partir d'un plan en texte (16 colonnes x 16 lignes)
carte = pyxel.tilemaps[0]
carte.imgsrc = 0               # la carte utilise la banque d'images 0

PLAN = [
    'MMMMMMMMMMMMMMMM',
    'M..............M',
    'M.oM...~~~~..o.M',
    'M..M...~~~~....M',
    'M..MMMM.....MM.M',
    'M..............M',
    'M..o.....MMM...M',
    'M........M.....M',
    'M..~~~...M..o..M',
    'M..~~~.........M',
    'M..............M',
    'M.MMMM...o.....M',
    'M..............M',
    'M....o....~~...M',
    'M..............M',
    'MMMMMMMMMMMMMMMM',
]

# Dictionnaire, vu plus tard dans l'année
LEGENDE = {'M': MUR, '.': SOL, '~': EAU, 'o': PIECE}

for ty, ligne in enumerate(PLAN):
    for tx, c in enumerate(ligne):
        carte.pset(tx, ty, LEGENDE[c])     # case (tx, ty) <- tuile

# 3) Affichage
def update():
    if pyxel.btnp(pyxel.KEY_Q):
        pyxel.quit()

def draw():
    pyxel.cls(0)
    # on dessine la zone (0, 0) de taille 128 x 128 pixels de la tilemap 0
    pyxel.bltm(0, 0, 0, 0, 0, 128, 128)

    # calcul du pyxel où se trouve la souris et l'affiche
    tx, ty = pyxel.mouse_x // TAILLE, pyxel.mouse_y // TAILLE
    if 0 <= tx < 16 and 0 <= ty < 16:
        pyxel.rectb(tx * TAILLE, ty * TAILLE, TAILLE, TAILLE, 7)
        pyxel.rect(0, 0, 128, 9, 0)
        pyxel.text(2, 2, f'case ({tx},{ty}) = tuile {carte.pget(tx, ty)}', 7)

pyxel.run(update, draw)
```

### Partie 2 : dessiner ses tuiles dans l'éditeur 

Jusqu'ici, les tuiles et les niveaux étaient fabriqués par le code, dans le code. Dans le jeu final, ils seront dessinés dans l'éditeur de Pyxel et enregistrés dans un fichier `.pyxres`. 

Pour les élèves utilisant le site <a href="pyxelstudio.net">pyxelstudio.net</a> , un onglet spécifique existe.

Pour les élèves utilisant Thonny, rendez vous dans l'onglet "OUTILS", puis "OUVRIR LA CONSOLE DU SYSTEME", et enfin taper cette commande 

```shell
pyxel edit mes_tuiles.pyxres
```

Cela va ouvrir un fichier `mes_tuiles.pyxres` à l'endroit de votre fichier python, que vous pourrez enregistrer et modifier.

**REMARQUE** : Si vous souhaitez ajouter le fichier pyxres à votre programme, il faudra utiliser le code suivant :

```python
pyxel.load('mes_tuiles.pyxres')    
```

**CONSEILS**:
- Différencier la tilemap des tuiles pour vos personnages; 
- Vous pouvez passer d'une image à une autre dans l'éditeur;
- Vous pouvez choisir la couleur de transparence avec le paramètre `colkey`.

> ### Partie 3 : A vous de jouer
>
> 1. Créer un personnage ( ou plusieurs ) trop mignon/badass/méchant ou quoi que se soit dans la tuile (0,0)
>
> Attention, il ne devra pas dépasser la taille 8x8.
>
> 2. Ajouter ce personnage au décor précédent.
>
> 3. Le faire se déplacer dans le décor.
>
> 4. Ajouter d'autres fonctionnalités (plusieurs personnages qui se déplacent, une animation du personnage, des actions différentes avec les touches, etc etc).

**PAS DE RAPPORT CETTE SEMAINE (POUR CE PROJET)**

