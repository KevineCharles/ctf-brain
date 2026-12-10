# Le post-it numérique

- **Catégorie :** Forensics
- **Points :** (Medium)
- **Difficulté :** ⭐⭐
- **Flag :** `GN{4d1m_c0mmun1ty_g04l}`

## Énoncé

On récupère un **post-it** (archive `trailer.zip` → `pense-bete.txt`, et un fond d'écran /
portail HTML) laissé par un administrateur.

## Analyse : identifiants ROT18 → portail de transfert

```
Pense-bete - A SUPPRIMER !!
Portail de transfert : https://sylishare-x9q4.netlify.app
Identifiants (ROT18) : vlm4i53M2m/l4ip9iib
```

Les identifiants sont encodés en **ROT18** (= ROT13 sur les lettres **+** ROT5 sur les
chiffres). On les décode :

```python
import codecs
s="vlm4i53M2m/l4ip9iib"
def rot18(s):
    out=[]
    for ch in s:
        if ch.isalpha(): out.append(codecs.encode(ch,'rot13'))
        elif ch.isdigit(): out.append(str((int(ch)+5)%10))
        else: out.append(ch)
    return "".join(out)
print(rot18(s))   # login/password du portail
```

On se connecte au **portail Netlify** `sylishare-x9q4.netlify.app` avec les identifiants
décodés → le flag est délivré sur le portail.

```
GN{4d1m_c0mmun1ty_g04l}
```

## Leçons

1. **ROT18 = ROT13 (lettres) + ROT5 (chiffres)** : attention aux chiffres dans l'identifiant.
2. Suivre la chaîne **post-it → portail externe** : le flag n'est pas dans le fichier mais derrière l'authentification du service pointé.
3. Un « pense-bête à supprimer » contenant des creds = classique de forensics.

---

*ARPT Cyber Challenge 2026 — Katagiri*
