# CryptoBox

Outil de chiffrement classique codé à la main, sans bibliothèque de cryptographie.
Projet BSD, en binôme (groupe 18). Python 3, aucune dépendance externe
(uniquement `string`, `unicodedata` et `collections` de la bibliothèque standard).

## Contenu du dépôt

| Fichier | Rôle |
|---|---|
| `cryptobox.py` | Brique 1 : César, substitution, transposition par colonnes |
| `challenge.py` | Résolution du challenge de la brique 1 |
| `vigenere.py` | Brique 2 : Vigenère (chiffrement, déchiffrement) et casseur |
| `texte_casseur.txt` | Texte chiffré du challenge « casseur » (clé de 7 lettres) |
| `texte_bonus.txt` | Texte chiffré du bonus (longueur de clé inconnue) |

Sous Windows, remplacez `python` par `py`.

---

## Brique 1 : César, substitution, transposition

### Lancer

```bash
python cryptobox.py     # lance les tests du sujet, puis le challenge
python challenge.py     # résolution du message à trois couches
```

### Fonctionnement

- **César** : `C = (M + k) mod 26`. Chaque lettre est convertie en nombre
  (A = 0 … Z = 25), décalée de `k`, puis le `mod 26` revient au début de
  l'alphabet après Z. Déchiffrer revient à chiffrer avec `-k`.
  La force brute teste les 25 clés et renvoie un dictionnaire `{k: texte}`.
- **Substitution** : la clé est un alphabet de 26 lettres. Chiffrer : la lettre
  de position `i` dans l'alphabet est remplacée par `cle[i]` (A par la 1re lettre
  de la clé, B par la 2e, etc.). Déchiffrer : on cherche la lettre dans la clé,
  sa position donne la lettre d'origine.
- **Transposition par colonnes** :
  - Chiffrer : le message est écrit en lignes sous le mot-clé, la dernière ligne
    est complétée par des `X`. Les colonnes sont numérotées dans l'ordre
    alphabétique des lettres du mot-clé (`_ordre`, qui départage les lettres
    identiques de gauche à droite), puis lues de haut en bas dans cet ordre.
  - Déchiffrer : la hauteur est `longueur du texte / longueur du mot-clé`.
    Le texte est découpé en blocs de cette hauteur, chaque bloc est remis à sa
    colonne d'origine, puis le tout est relu ligne par ligne.
- `clean` met le texte en majuscules et ne garde que A à Z (convention du sujet).

### Tests du sujet (vérifiés par `assert`)

| Chiffrement | Entrée | Sortie |
|---|---|---|
| César, k = 3 | `BONJOUR` | `ERQMRXU` |
| Substitution, clé `QWERTYUIOPASDFGHJKLZXCVBNM` | `ATTAQUE` | `QZZQJXT` |
| Transposition, mot-clé `PORTE` | `RENDEZVOUSAMIDI` | `ESIEVMRZANOIDUD` |

### Challenge (message `VNTGUXHXRXBX`)

Chiffrement : substitution, puis César (k inconnu), puis transposition `CASQUE`.
On retire les couches dans l'ordre inverse :

1. Transposition `CASQUE` : `VNTGUXHXRXBX` donne `TVRHBUGNXXXX`, soit `TVRHBUGN`
   après suppression des 4 `X` de bourrage.
2. César par force brute : pour chaque k de 1 à 25, on retire aussi la
   substitution. Seul k = 9 donne un texte lisible.
3. Substitution inverse avec la clé `MYBRZHNJODCQIASUVXEKLTGPFW`.

Résultat : `TAMBOURS`, soit le flag `BSD{TAMBOURS}`.

```
$ py cryptobox.py
Tests OK
...
9 TAMBOURS
...
```

---

## Brique 2 : Vigenère (chiffrement et casseur)

### Lancer

```bash
python vigenere.py                                   # tests (exemples du sujet)
python vigenere.py chiffrer   "ATTAQUE A L'AUBE" CLE
python vigenere.py dechiffrer "CEXCBYG L P'CFFG" CLE
python vigenere.py casser texte_casseur.txt 7        # retrouve la clé (L connue)
python vigenere.py longueurs texte_bonus.txt         # bonus : essaie L = 2 à 10
```

### Partie A : chiffrement et déchiffrement

- `normaliser` : décompose les accents (NFD), supprime les marques diacritiques,
  passe en majuscules (`Clé à l'école` devient `CLE A L'ECOLE`).
- `chiffrer` / `dechiffrer` (via `_decaler`) : pour chaque lettre A-Z, on décale
  de la lettre de clé courante (`+` pour chiffrer, `-` pour déchiffrer,
  modulo 26) et on avance dans la clé. Espaces, chiffres et ponctuation sont
  recopiés tels quels et la clé n'avance pas.
- Exemples vérifiés : clé `CLE` : `ATTAQUE A L'AUBE` donne `CEXCBYG L P'CFFG` ;
  clé `TP` : `LA CLE, 14H` donne `EP VAX, 14W`.

### Partie B : casseur

`casser(texte, L)` :
1. garde uniquement les lettres du texte chiffré ;
2. découpe en L colonnes (`lettres[j::L]`) : comme la clé se répète, chaque
   colonne est un simple chiffrement de César ;
3. prend la lettre la plus fréquente de chaque colonne : c'est un E chiffré
   (E est la lettre la plus fréquente en français) ;
4. décalage = (lettre − E) mod 26, la lettre de clé est celle de rang ce décalage
   (A = 0, B = 1…) ;
5. assemble les L lettres : c'est la clé. On vérifie en déchiffrant avec la partie A.

`tester_longueurs` (bonus) applique `casser` pour L = 2 à 10 et affiche le début
du texte déchiffré : la bonne longueur est la plus petite qui donne un texte lisible.

### Résultats (groupe 18)

| Question | Résultat |
|---|---|
| Flag Vigenère (clé `COTRTXNEO`, message `ZXZRTENG`) | `XJGAAHAC` |
| Flag casseur (L = 7) | `KXLRZOG` |
| Bonus (L inconnue) | `OSLKUPSQ` (L = 8) |

Sortie du terminal :

```
$ py vigenere.py
Tests OK

$ py vigenere.py casser texte_casseur.txt 7
KXLRZOG

$ py vigenere.py longueurs texte_bonus.txt
L= 2  cle=SZ        'HX CLTTIE ZX FL IHAEZ-FXCG UTREM NY OENUA T ILTJ. ...'
L= 4  cle=UPSQ      'FH CURDIN XH FU GRANX-PXLE ETACW NH MONDY D IURT. ...'
L= 8  cle=OSLKUPSQ  'LE JARDIN DE MA GRAND-MERE ETAIT UN MONDE A PART. AU MILIEU DE ...'
```

Pour L = 8, le texte est lisible. Pour L = 2 à 7, il reste du charabia :
8 est donc la plus petite longueur correcte.

### Limites

Le casseur suppose un texte français assez long : sur un texte court, la lettre
la plus fréquente d'une colonne peut ne pas être un E. Un multiple de la bonne
longueur (ici L = 16) donne aussi un texte lisible, mais avec une clé répétée.

