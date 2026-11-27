import string
A = string.ascii_uppercase

def clean(t):
    return "".join(c for c in t.upper() if c in A)

# ---------- César ----------
def cesar_chiffre(m, k):
    return "".join(A[(A.index(c) + k) % 26] for c in clean(m))

def cesar_dechiffre(c, k):
    return cesar_chiffre(c, -k)

def cesar_force_brute(c):
    return {k: cesar_dechiffre(c, k) for k in range(1, 26)}

# ---------- Substitution ----------
def sub_chiffre(m, cle):
    return "".join(cle[A.index(c)] for c in clean(m))

def sub_dechiffre(c, cle):
    return "".join(A[cle.index(x)] for x in clean(c))

# ---------- Transposition par colonnes ----------
def _ordre(mot):
    return sorted(range(len(mot)), key=lambda i: (mot[i], i))

def trans_chiffre(m, mot):
    m, n = clean(m), len(mot)
    while len(m) % n:
        m += "X"
    lignes = [m[i:i + n] for i in range(0, len(m), n)]
    return "".join("".join(l[i] for l in lignes) for i in _ordre(mot))

def trans_dechiffre(c, mot):
    n = len(mot)
    h = len(c) // n
    cols = {i: c[r * h:(r + 1) * h] for r, i in enumerate(_ordre(mot))}
    return "".join(cols[i][r] for r in range(h) for i in range(n))

# ---------- Tests ----------
if __name__ == "__main__":
    assert cesar_chiffre("BONJOUR", 3) == "ERQMRXU"
    assert sub_chiffre("ATTAQUE", "QWERTYUIOPASDFGHJKLZXCVBNM") == "QZZQJXT"
    assert trans_chiffre("RENDEZVOUSAMIDI", "PORTE") == "ESIEVMRZANOIDUD"
    assert trans_dechiffre("ESIEVMRZANOIDUD", "PORTE") == "RENDEZVOUSAMIDI"
    print("Tests OK")

    # Challenge binôme 18
    KEY = "MYBRZHNJODCQIASUVXEKLTGPFW"
    t = trans_dechiffre("VNTGUXHXRXBX", "CASQUE")[:8]
    for k, s in cesar_force_brute(t).items():
        print(k, sub_dechiffre(s, KEY))