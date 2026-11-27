from cryptobox import *

KEY = "MYBRZHNJODCQIASUVXEKLTGPFW"
t = trans_dechiffre("VNTGUXHXRXBX", "CASQUE")[:8]
for k, s in cesar_force_brute(t).items():
    print(k, sub_dechiffre(s, KEY))