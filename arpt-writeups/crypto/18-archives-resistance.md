# Archives de la résistance

- Catégorie : crypto
- Points : 100

## L'énoncé

`chall.py` chiffre le texte en Vigenère sur l'ASCII imprimable (32-126) avec une clé de 8 lettres ; `message.txt` contient le ciphertext, flag inclus.

## Ce que j'ai fait

1. Le préfixe clair `GN{` donne les 3 premières lettres de la clé par soustraction mod 95 : `M`, `A`, `N`.
2. La clé complète est `MANDINKA` ; déchiffrer tout `message.txt` avec cette clé.

## Ce que j'ai tapé

```bash
python3 solve.py
Le commandant Mandinka garde les archives de la resistance. Le mot de passe est GN{m4nd1nk4_v1g3n3r3_k3y}. ...
```

## Le script

```python
def vigenere_decrypt(cipher, key):
    out, ki = [], 0
    for c in cipher:
        if 32 <= ord(c) <= 126:
            shift = ord(key[ki % len(key)]) - ord('A')
            out.append(chr((ord(c) - 32 - shift) % 95 + 32))
            ki += 1
        else:
            out.append(c)
    return ''.join(out)

ct_full = open('message.txt').read()
print(vigenere_decrypt(ct_full, "MANDINKA"))
```

## Fausses pistes

Deviner un peuple de Guinée de 8 lettres (Kpellé, Toma, Kissi, Mano) : aucun ne convient, l'indice du code est un leurre.

## Ce que j'en retiens

Sur un Vigenère à alphabet étendu, un known-plaintext sur `GN{` suffit à retrouver le début de la clé, même si l'indice fourni est faux.


## Flag

```
GN{m4nd1nk4_v1g3n3r3_k3y}
```

---

Katagiri
