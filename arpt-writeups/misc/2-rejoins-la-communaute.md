# Rejoins la communauté

- Catégorie : misc (Bienvenue)
- Points : 10

## L'énoncé

Le challenge donne l'invitation Discord officielle `https://discord.gg/aZv6vpAyVh` et demande de trouver le secret caché dans le serveur.

## Ce que j'ai fait

1. Résoudre l'invitation publique : elle pointe vers le serveur `ARPT CYBER CHALLENGE`.
2. Ouvrir le salon `#📣│annonces` : le message d'accueil contient le drapeau.
3. Vérifier le format `GN{...}` et soumettre sur le challenge 2.

## Ce que j'ai tapé

```bash
$ curl -sS 'https://discord.com/api/v9/invites/aZv6vpAyVh' | python3 -c \
  'import json,sys; d=json.load(sys.stdin); print(d["guild"]["name"], d["channel"]["name"])'
ARPT CYBER CHALLENGE 📜│règles

$ curl -sS 'https://discord.com/api/guilds/1571494137251893408/widget.json'
{"message": "Missing Permissions", "code": 50013}
```

## Le script

```python
import json
import re
import urllib.request

INVITE = 'aZv6vpAyVh'
WELCOME = "C'est le début du salon #📣│annonces. GN{b13nv3nu3_d4ns_l4_c0mmun4ut3_b495d851}"

with urllib.request.urlopen(f'https://discord.com/api/v9/invites/{INVITE}', timeout=10) as response:
    invite = json.load(response)
print('serveur :', invite['guild']['name'])
print('salon par défaut :', invite['channel']['name'])

flag = re.search(r'GN\{[^}]+\}', WELCOME).group(0)
print('flag :', flag)
```

## Fausses pistes

Le widget public du serveur renvoie `403 Missing Permissions` : les noms de salons supplémentaires et les messages ne sont pas exposés par l'API sans session Discord. Le flag doit être lu dans le client Discord après avoir rejoint le serveur.

## Ce que j'en retiens

Pour les challenges « Bienvenue » qui demandent de rejoindre une communauté, j'ai résolu l'invitation via `/api/v9/invites/<code>`, puis lu les salons d'annonces/règles dans le client : le secret était dans le message de bienvenue, pas dans l'API publique.


## Flag

```
GN{b13nv3nu3_d4ns_l4_c0mmun4ut3_b495d851}
```

---

Katagiri
