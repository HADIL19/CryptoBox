"""CryptoBox - module Vigenere (parties A et B du TP2)."""
import sys
import unicodedata
from collections import Counter

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def normaliser(texte):
    """Majuscules, accents retires (Cle a l'ecole -> CLE A L'ECOLE)."""
    texte = unicodedata.normalize("NFD", texte)
    texte = "".join(c for c in texte if unicodedata.category(c) != "Mn")
    return texte.upper()


def _decaler(texte, cle, sens):
    cle = [ord(c) - 65 for c in normaliser(cle) if c in ALPHA]
    if not cle:
        raise ValueError("La cle doit contenir au moins une lettre A-Z.")
    res, i = [], 0
    for c in normaliser(texte):
        if c in ALPHA:                      # seules les lettres avancent la cle
            res.append(ALPHA[(ord(c) - 65 + sens * cle[i % len(cle)]) % 26])
            i += 1
        else:                               # espaces, chiffres, ponctuation : tels quels
            res.append(c)
    return "".join(res)


def chiffrer(texte, cle):
    return _decaler(texte, cle, +1)


def dechiffrer(texte, cle):
    return _decaler(texte, cle, -1)


def lettres(texte):
    return [c for c in normaliser(texte) if c in ALPHA]


def casser(texte, L):
    """Retourne la cle de longueur L (lettre la plus frequente de chaque colonne = E)."""
    ls = lettres(texte)
    cle = ""
    for j in range(L):
        colonne = ls[j::L]
        plus_frequente = Counter(colonne).most_common(1)[0][0]
        decalage = (ord(plus_frequente) - ord("E")) % 26
        cle += ALPHA[decalage]
    return cle


def tester_longueurs(texte, bornes=range(2, 11), apercu=80):
    """Bonus : affiche un apercu du dechiffrement pour chaque longueur L."""
    for L in bornes:
        k = casser(texte, L)
        print(f"L={L:2d}  cle={k:<10s} {dechiffrer(texte, k)[:apercu]!r}")


def _tests():
    assert chiffrer("ATTAQUE A L'AUBE", "CLE") == "CEXCBYG L P'CFFG"
    assert chiffrer("LA CLE, 14H", "TP") == "EP VAX, 14W"
    assert dechiffrer("CEXCBYG L P'CFFG", "CLE") == "ATTAQUE A L'AUBE"
    assert normaliser("Clé à l'école") == "CLE A L'ECOLE"
    print("Tests OK")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 3 and a[0] in ("chiffrer", "dechiffrer"):
        print((chiffrer if a[0] == "chiffrer" else dechiffrer)(a[1], a[2]))
    elif len(a) == 3 and a[0] == "casser":
        print(casser(open(a[1], encoding="utf-8").read(), int(a[2])))
    elif len(a) == 2 and a[0] == "longueurs":
        tester_longueurs(open(a[1], encoding="utf-8").read())
    else:
        _tests()
