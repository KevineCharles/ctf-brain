# Interdit aux robots

- Catégorie : web
- Points : 50

## L'énoncé

La page d'accueil est un portail public, et l'énoncé parle d'un chemin caché dans `robots.txt`.

## Ce que j'ai fait

1. Je lance l'instance du challenge, puis j'ouvre `/robots.txt`.
2. La directive `Disallow: /s3cr3t-admin-202x/` donne le chemin ; la page l'affiche en clair.

## Ce que j'ai tapé

```bash
instance : <ip>:<port>

curl -s http://<ip>:<port>/robots.txt
User-agent: *
Disallow: /s3cr3t-admin-202x/

curl -s http://<ip>:<port>/s3cr3t-admin-202x/
... GN{91e866036effa6d46185b0279c843892} ...
```

## Le script

```python
import re
import requests

BASE = "http://<ip>:<port>"

r = requests.get(f"{BASE}/robots.txt", timeout=10)
hidden_path = None
for line in r.text.splitlines():
    if line.lower().startswith("disallow:"):
        hidden_path = line.split(":", 1)[1].strip()
        break

assert hidden_path, "aucun Disallow trouvé dans robots.txt"
r2 = requests.get(f"{BASE}{hidden_path}", timeout=10)
m = re.search(r"GN\{[a-f0-9]{32}\}", r2.text)
print(m.group(0) if m else "flag non trouvé")
```

## Fausses pistes

Aucune.

## Ce que j'en retiens

J'ai commencé par lire `robots.txt` : un `Disallow` mal choisi donne directement la carte des chemins sensibles.


## Flag

```
GN{91e866036effa6d46185b0279c843892}
```

---

Katagiri
