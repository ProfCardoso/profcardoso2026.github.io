---
title: Projet Python
---

# Projet Python : Mini-Maze (petit labyrinthe)

<link rel="stylesheet" href="../../assets/style.css" />


## Séance 4 : Murs et Objets

### Reprise du projet à partir de celui de la séance précédente

Voici le code de la séance précédente : <a href="Rendu_3.py"> Rendu 3</a>. Vous pouvez le tester pour comparer avec votre programme.

## Code à Faire

Vous aidez un collègue pour développer un petit jeu dont voici le cahier des charges :

### Cahier des charges

1.  Le joueur se déplace avec les flèches du clavier.
2.  Il ne peut ni traverser un mur ni sortir de l'écran, mais il peut longer un mur sans rester bloqué.
3.  Quand il touche une pièce, celle-ci disparaît et le score augmente de 1.
4.  Quand il ne reste plus de pièces, le message BRAVO ! s'affiche.

Les **murs et les pièces sont des tuples (x, y, w, h)**, comme à la séance précédente. Vous pouvez remplacer collision par votre propre version si elle est correcte.

Le code final sera à copier coller dans le rapport suivant : <a href="Rapport_4.odt">Rapport 4</a> :

```python
import pyxel

LARGEUR_ECRAN = 128
HAUTEUR_ECRAN = 128
joueurx = 10
joueury = 10
joueurw = 8
joueurh = 8
VITESSE = 2
murs = [(40, 0, 8, 70), (80, 50, 8, 80), (110, 20, 40, 8)]
pieces = [(25, 100, 6, 6), (60, 20, 6, 6), (100, 90, 6, 6), (55, 80, 6, 6), (100, 20, 6, 6)]
score = 0

pyxel.init(LARGEUR_ECRAN, HAUTEUR_ECRAN, title='Chasse aux pièces')

def collision(ax, ay, aw, ah, bx, by, bw, bh):
    """
    Renvoie True ou False selon si un joueur A de coordonnée (x,y) et de largeur et hauteur (w,h)
    touche un joueur B de coordonnée (x,y) et de largeur et hauteur (w,h).
    """
    return ax < bx + bw and ax + aw > bx and ay < by + bh and ay + ah > by


def dans_ecran(x, y, largeur, hauteur):
    # À ÉCRIRE (partie A) : True si le joueur placé en (x, y) reste entièrement dans la fenêtre (largeur, hauteur)
    return True


def touche_un_mur(x, y, w, h, murs):
    # À ÉCRIRE (partie A) : True si le joueur placé en (x, y) touche au moins un mur de la liste de tuples murs
    return False


def touche_pieces(x, y, w, h, pieces):
    # À ÉCRIRE (partie B) : True si le joueur (x,y) touche une pièce de la liste pieces.
    # ATTENTION ! Si la pièce est touché, il faut la supprimer de la liste pieces.
    pass


def update():
    global joueurx,joueury,joueurw,joueurh, score
    if pyxel.btnp(pyxel.KEY_Q):
        pyxel.quit()
    dx, dy = 0, 0
    if pyxel.btn(pyxel.KEY_LEFT):
        dx = -VITESSE
    if pyxel.btn(pyxel.KEY_RIGHT):
        dx = VITESSE
    if pyxel.btn(pyxel.KEY_UP):
        dy = -VITESSE
    if pyxel.btn(pyxel.KEY_DOWN):
        dy = VITESSE
        

    # RAMASSER PIECE (partie B) : augmentation du score, il faudra ajouter des CONDITIONS


    # VERSION NAÏVE À REMPLACER (partie A) : ici le carré vert avance sans probleme, il faudra ajouter des CONDITIONS
    joueurx += dx
    joueury += dy
    
    


def draw():
    pyxel.cls(0)
    # Dessin des murs
    for (mx, my, mw, mh) in murs:
        pyxel.rect(mx, my, mw, mh, 5)
    # Dessin des pièces
    for (px, py, pw, ph) in pieces:
        pyxel.rect(px, py, pw, ph, 10)
    # Dessin du joueur
    pyxel.rect(joueurx, joueury, joueurw, joueurh, 11)
    
    # Affichage des textes
    pyxel.text(2, 2, 'Score : ' + str(score), 7)
    if len(pieces) == 0:
        pyxel.text(2, HAUTEUR_ECRAN - 10 , 'BRAVO !', 10)


pyxel.run(update, draw)
```

### Partie A : Empecher une collision

Maintenant que nous savons détecter une collision, le but est de l'éviter pour empêcher votre joueur de rentrer dedans.

Dans cette première partie, vous devrez écrire les fonctions:
- dans_ecran(x, y):
- touche_un_mur()

Et empêcher le déplacement du joueur si celui-ci rencontre un mur.

### Partie B : Supprimer des objets après collision

Avant de commencer cette partie, essayer ce code dans la console de Thonny et répondre aux questions dans le rapport :

```python
L = [2, 4, 6, 8]
for x in L:
    L.remove(x)
print(L)
```

Dans la plupart des jeux, une fois un objet récupérer, celui-ci disparait de l'écran.

Dans cette seconde partie, écrire :

- le code de la fonction `touche_pieces(x,y,pieces)` ;
- le code pour vérifier que le score s'affiche, que les pièces disparaissent et que BRAVO ! apparaît à la fin une fois TOUTES les pièces récupérées.

### Bonus

Vous pouvez ajouter d'autres fonctionnalités à ce code :
- un visuel (skin) à votre personnage et aux pièces;
- un fond au jeu;
- un timer;
- etc etc ...