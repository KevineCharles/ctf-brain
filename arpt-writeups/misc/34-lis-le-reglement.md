# Lis le règlement

- Catégorie : misc (Bienvenue)
- Points : 10

## L'énoncé

Le challenge demande de lire le règlement officiel jusqu'au bout : `https://ctf.arpt.gov.gn/rules`. Le flag est directement visible dans la page.

## Ce que j'ai fait

1. J'ouvre la page `/rules` du règlement.
2. Extraire la valeur `GN{...}` avec une regex sur le HTML renvoyé.
3. Relever le flag du challenge 34.

## Ce que j'ai tapé

```bash
$ python3 - <<'PY'
import re, requests
r = requests.get('https://ctf.arpt.gov.gn/rules', timeout=10)
print(r.status_code)
print(re.findall(r'GN\{[^}]+\}', r.text))
PY
200
['GN{je_respecte_le_fair_play}']
```

## Le script

```python
import re
import requests

response = requests.get('https://ctf.arpt.gov.gn/rules', timeout=10)
matches = re.findall(r'GN\{[^}]+\}', response.text)
flag = matches[0]
print(flag)
```

## Fausses pistes

`/api/v1/rules` renvoie `404` : le flag n'est pas exposé par l'API, seulement dans la page HTML `/rules`.

## Ce que j'en retiens

Dans un CTFd, les challenges « Bienvenue » peuvent être dupliqués sous plusieurs IDs avec le même secret. J'ai pris le réflexe de lire les pages statiques (`/rules`, `/`) directement, sans passer par l'API, et de noter le flag sur chaque challenge concerné.


## Flag

```
GN{je_respecte_le_fair_play}
```

---

Katagiri
