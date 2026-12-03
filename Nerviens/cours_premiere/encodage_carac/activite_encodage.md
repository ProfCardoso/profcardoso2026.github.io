---
title: Représentation des nombres
---

<link rel="stylesheet" href="../../assets/style.css" />

<script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>

# Activité préparatoire

## Les mots et leurs significations en machine

Durant les différents conflits, la communication a toujours été un point crucial dans la victoire. 
Que ce soit des messages ou des informations importantes, les Hommes ont toujours été inventifs pour cacher à l’ennemi leurs intentions.

Pour faciliter l'envoi et la réception des messages secrets, des machines de plus en plus sophistiquées ont été utilisées pour cacher le sens des phrases et des mots.

C'est le cas par exemple de la célèbre machine [Enigma](https://fr.wikipedia.org/wiki/Enigma_(machine)), qui permit le chiffrement et déchiffrement des messages secrets allemand durant la seconde guerre mondiale.

<div style="display: flex; flex-direction:column;  text-align: center; ">
  <img style="margin: auto;" src="../../images/Enigma_1942.jpg" alt="Python" width="400" />
</div>

## Activité : Python

1. Vous interceptez une suite de nombres censée représenter un message texte. Votre mission : retrouver le message et trouver comment faire pour passer du nombre au caractère.

Voici la suite de numéro :

```python
message_1 = [ ( 2, 4, 2, 8 ),
            ( 4, 18, 19 ),
            ( 20, 13 ),
            ( 12, 4, 18, 18, 0, 6, 4 ),
            ( 2, 0, 2, 7, 4 ) ]
```

a/ Trouvez le message caché.

b/ Ici, à quoi chaque chiffre correspond ?

2. Après cette première tentative, vos ennemis cherche un moyens plus compliqué de crypter leurs messages, voici le nouveau que vous interceptez :


```python
message_2 = [ ( 73, 108, 115 ),
            ( 110, 101 ),
            ( 116, 114, 111, 117, 117, 101, 114, 111, 110, 116 ),
            ( 112, 97, 115 ),
            ( 99, 101, 108, 117, 105 ),
            ( 108, 97) ]
```

a/ Trouvez le message caché.

b/ Ici, à quoi chaque chiffre correspond ?

3. La fin de la guerre approche, et vous avez l'avatange, voici l'ultime tentative de vos ennemis pour crypter leurs communications , voici le dernier message intercepté :

```python
message_3 = [ "01001110", "01101111", "01110101", "01110011", "00100000", "01101110", "01110101", "01110011", "01110010", "01100101", "01101110", "01100100", "01101111", "01101110", "01110011" ]
```

a/ Trouvez le message caché.

b/ Ici, à quoi chaque chiffre en base 2 correspond ?

c/ Quels sont les avantages de ce genre de représentation pour l’ordinateur ?

## Bonus pour les plus rapides :

Écrire une fonction `decode(texte)` qui prend en paramètre une chaîne de caractère composée uniquement de 0 ou 1 pour la retranscrire en texte sous la forme d’une chaîne de caractère.

Exemple :
```python
message = "010011100101001101001001"

>>> print(decode(message))
"NSI"
```