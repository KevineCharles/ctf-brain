# L'ordinateur de Boké

- Catégorie : forensics
- Points : 200
- Date : 2026-12-04 UTC

## Énoncé court

Un dump mémoire doit être inspecté pour retrouver la trace utile. Les chaînes contiennent un faux flag et une donnée encodée provenant de `enc.dat`.

## Chaîne complète

1. L'extraction des chaînes révèle `GN{f4ux_fl4g_dump_l3ur3}`, qui est un leurre.
2. La chaîne base64 `R057YjBrM192MGw0dDFsMXR5X20zbTByeV9kdW1wfQ` est repérée comme le contenu pertinent de `enc.dat`.
3. Après ajout du padding base64 manquant et décodage, elle donne le flag.

## Commandes et sorties réelles

```bash
strings memory.dump | grep -E 'GN\{|R057YjBrM'
GN{f4ux_fl4g_dump_l3ur3}
R057YjBrM192MGw0dDFsMXR5X20zbTByeV9kdW1wfQ

python3 solve.py enc.dat
[+] decoded: GN{b0k3_v0l4t1l1ty_m3m0ry_dump}
```

## Script complet

```python
#!/usr/bin/env python3
import base64
import re
import sys

if len(sys.argv) != 2:
    raise SystemExit(f"usage: {sys.argv[0]} enc.dat")
raw = open(sys.argv[1], "rb").read().strip()
decoded = base64.b64decode(raw + b"=" * ((-len(raw)) % 4))
print("[+] decoded:", decoded.decode())
if not re.fullmatch(rb"GN\{[^}]+\}", decoded):
    raise SystemExit("decoded data is not a flag")
```

## Tentatives ratées

Le premier résultat de `strings` était le faux flag. Le pivot a été de continuer l'inventaire des chaînes et de décoder la donnée base64 associée à `enc.dat`.


## Leçon

Dans un dump, une chaîne qui ressemble à un flag n'est pas nécessairement la preuve finale. Comparer les artefacts voisins, reconnaître les encodages et gérer explicitement le padding base64.

## Flag

```text
GN{b0k3_v0l4t1l1ty_m3m0ry_dump}
```

---

Katagiri
