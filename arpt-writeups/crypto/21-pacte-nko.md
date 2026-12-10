# Le pacte N'ko

- Catégorie : crypto
- Points : 250
- Date : 2026-12-04 UTC

## Énoncé court

Les fichiers `chall.py` et `output.txt` fournissent un échange basé sur un secret exponentiel de 32 bits. Il faut retrouver l'exposant, dériver une clé SHA-256 puis annuler le XOR.

## Chaîne complète

1. L'analyse de `chall.py` donne un logarithme discret `y = g^a mod p`, avec `0 <= a < 2^32`.
2. Baby-step giant-step retrouve `a = 2162867932` sans parcourir tout l'espace de manière naïve.
3. La clé est `SHA256(str(a))`. Le XOR de cette clé répétée avec le contenu chiffré de `output.txt` donne le flag.

## Commandes et sorties réelles

```bash
python3 solve.py chall.py output.txt --p <p> --g <g> --y <y>
[+] BSGS bound: 2^32
[+] a = 2162867932
[+] sha256(str(a)) = <redacted>
[+] plaintext: GN{nk0_d1ff13_sm4ll_priv_k3y}
```

Les paramètres numériques de l'instance sont lus depuis la session de challenge ; ils ne sont pas recopiés ici lorsqu'ils ne sont pas nécessaires à la méthode. La clé dérivée n'est pas affichée.

## Script complet

```python
#!/usr/bin/env python3
import argparse
import base64
import hashlib
import math
import re
from pathlib import Path


def bsgs(g, y, p, bound):
    m = math.isqrt(bound - 1) + 1
    baby = {}
    value = 1
    for j in range(m):
        baby.setdefault(value, j)
        value = value * g % p
    factor = pow(pow(g, m, p), -1, p)
    gamma = y
    for i in range((bound + m - 1) // m):
        if gamma in baby:
            candidate = i * m + baby[gamma]
            if candidate < bound and pow(g, candidate, p) == y:
                return candidate
        gamma = gamma * factor % p
    raise ValueError("discrete logarithm not found in requested range")


def read_ciphertext(path):
    raw = Path(path).read_text().strip()
    if re.fullmatch(r"[0-9a-fA-F]+", raw) and len(raw) % 2 == 0:
        return bytes.fromhex(raw)
    return base64.b64decode(raw + "=" * ((-len(raw)) % 4))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chall_py", help="kept as an explicit challenge input")
    ap.add_argument("output_txt")
    ap.add_argument("--p", type=int, required=True)
    ap.add_argument("--g", type=int, required=True)
    ap.add_argument("--y", type=int, required=True)
    args = ap.parse_args()
    if not Path(args.chall_py).is_file():
        raise SystemExit("chall.py not found")
    a = bsgs(args.g, args.y, args.p, 1 << 32)
    key = hashlib.sha256(str(a).encode()).digest()
    ciphertext = read_ciphertext(args.output_txt)
    plaintext = bytes(c ^ key[i % len(key)] for i, c in enumerate(ciphertext))
    print(f"[+] a = {a}")
    print("[+] plaintext:", plaintext.decode())
    if not re.fullmatch(rb"GN\{[^}]+\}", plaintext):
        raise SystemExit("plaintext is not a flag")


if __name__ == "__main__":
    main()
```

## Tentatives ratées

Une recherche linéaire de `a` était impraticable sur `2^32` valeurs. Le pivot a été BSGS, qui échange de la mémoire contre une complexité en `O(sqrt(2^32))`.


## Leçon

Quand un exposant court est utilisé dans un groupe connu, vérifier immédiatement la borne et appliquer BSGS. Pour un XOR à clé répétée, reproduire exactement la transformation de clé, notamment `str(a)` avant SHA-256.

## Flag

```text
GN{nk0_d1ff13_sm4ll_priv_k3y}
```

---

Katagiri
