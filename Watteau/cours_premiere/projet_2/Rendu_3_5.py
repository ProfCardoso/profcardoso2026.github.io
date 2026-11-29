import pyxel


TAILLE = 8   # une tuile = 8 x 8 pixels

# Les tuiles, repérées par (colonne, ligne) dans la banque d'images 0
SOL, MUR, EAU, PIECE = (0, 0), (1, 0), (2, 0), (3, 0)

pyxel.init(128, 128, title='Tuiles')
pyxel.mouse(True)

pyxel.load('niveau.pyxres')    # tuiles, niveau ET personnage dessinés dans l'éditeur

# 1) Dessiner le jeu de tuiles dans la banque d'images 0
img = pyxel.images[1]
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
carte.imgsrc = 1              # la carte utilise la banque d'images 0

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


#carte = pyxel.tilemaps[0]

persox , persoy= 8,  8 # position en pixels 
VITESSE = 1

def tuile_en(x, y):
    return carte.pget(x // TAILLE, y // TAILLE)


def update():
    global persox,persoy
    dx, dy = 0,0
    if pyxel.btnp(pyxel.KEY_Q):
        pyxel.quit()
    if pyxel.btn(pyxel.KEY_LEFT):
        dx = -VITESSE
    if pyxel.btn(pyxel.KEY_RIGHT):
        dx = VITESSE
    if pyxel.btn(pyxel.KEY_UP):
        dy = -VITESSE
    if pyxel.btn(pyxel.KEY_DOWN):
        dy = VITESSE
        
    # Limite du personnage    
    persox = min(max(8,persox + dx),112)
    persoy = min(max(8,persoy + dy),112)
    
    
    

def draw():
    pyxel.cls(0)
    pyxel.bltm(0, 0, 0, 0, 0, 128, 128)
    # le personnage est la tuile (0, 0) de la banque 0, soit les pixels (0, 0) à (7, 7)
    
    pyxel.blt(persox, persoy, 0, 0, 0, 8, 8, 0)
    cx, cy = persox // TAILLE, persoy // TAILLE
    pyxel.rect(0, 0, 128, 8, 0)
    pyxel.text(2, 1, f'case ({cx},{cy}) = tuile {carte.pget(cx, cy)}', 7)

pyxel.run(update, draw)