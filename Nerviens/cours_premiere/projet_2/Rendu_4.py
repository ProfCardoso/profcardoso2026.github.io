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
    if x >= 0 and x < largeur and y >= 0 and y < hauteur :
        return True
    return False


def touche_un_mur(x, y, w, h, murs):
    # À ÉCRIRE (partie A) : True si le joueur placé en (x, y) touche au moins un mur de la liste de tuples murs
    for mx, my, mw, mh in murs:
        if collision(x, y, w, h, mx, my, mw, mh):
            return True
    return False


def touche_pieces(x , y, w, h , pieces):
    # À ÉCRIRE (partie B) : True si le joueur (x,y) touche une pièce de la liste pieces.
    # ATTENTION ! Si la pièce est touché, il faut la supprimer de la liste pieces.
    for piece in pieces:
        px, py, pw, ph = piece 
        if collision(x, y, w, h, px, py, pw, ph):
            pieces.remove(piece)
            return True
    return False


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
    if touche_pieces(joueurx+dx,joueury+dy,joueurw,joueurh,pieces):
        score += 1
        
    # ICI : SI je ne touche pas le mur ET je suis dans l'écran, je déplace le personnage
    if not( touche_un_mur(joueurx+dx,joueury+dy,joueurw,joueurh,murs) ) and dans_ecran(joueurx+dx,joueury+dy, LARGEUR_ECRAN-joueurw, HAUTEUR_ECRAN-joueurh):
        joueurx += dx
        joueury += dy
    
def draw():
    pyxel.cls(0)
    for (mx, my, mw, mh) in murs:
        pyxel.rect(mx, my, mw, mh, 5)
    for (px, py, pw, ph) in pieces:
        pyxel.rect(px, py, pw, ph, 10)
    pyxel.rect(joueurx, joueury, joueurw, joueurh, 11)
    
    pyxel.text(2, 2, 'Score : ' + str(score), 7)
    if len(pieces) == 0:
        pyxel.text(2, HAUTEUR_ECRAN - 10 , 'BRAVO !', 10)


pyxel.run(update, draw)