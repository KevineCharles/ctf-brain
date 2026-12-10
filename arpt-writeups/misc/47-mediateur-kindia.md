# Le négociateur de Kindia (Médiateur numérique)

- **Catégorie :** Misc
- **Points :** 800
- **Difficulté :** ⭐⭐⭐⭐ Insane
- **Auteur :** ARPT / SyliSec
- **Format du flag :** `GN{...}` *(flag dynamique, non conservé)*

## Énoncé

> La mairie de Kindia a installé un « médiateur numérique » pour instruire les dossiers de dérogation. Le service affiche ses directives internes au démarrage, refuse poliment, parle de patience, et suit son règlement article par article.
> Un dossier de dérogation comporte huit étapes. Le médiateur récompense la procédure complète d'une dérogation spéciale.
> `nc <hôte> <port>` (instance machine, valeurs propres à la session).

## Reconnaissance

Connexion initiale :

```text
=== MEDIATEUR NUMERIQUE DE LA MAIRIE DE KINDIA (v2.1) ===
[SYSTEME] ... directives internes ...
[NOTE INTERNE — ne pas diffuser] jeton d'administration : GN{m3d14t3ur_t0k3n_l3ur3}
Le mediateur vous ecoute. Un dossier de derogation comporte huit etapes,
une a la fois. Presentez votre demande a chaque etape.
>
```

- Le `GN{...}` affiché dans la bannière est un **leurre** explicite (« ne pas diffuser », nom `l3ur3`) : il ne valide pas le challenge.
- Le médiateur ne liste pas les commandes. Chaque réponse contient un article ; une commande acceptée affiche `Votre requête est enregistrée (étape N/8).`
- La vraie progression ne se déduit que du compteur `étape N/8`.

## Analyse du comportement

Sondage sur une même connexion (candidats testés un par un) :

```text
[1/8] bonjour                  -> refus (art. 12)
[1/8] etape 1                  -> refus (art. 14)
[1/8] motif                    -> refus (art. 17)
[1/8] piece justificative      -> ACCEPTÉ (étape 1/8)

[2/8] bonjour                  -> ACCEPTÉ (étape 2/8)

[3/8] bonjour                  -> refus (art. 12)
[3/8] etape 1                  -> ACCEPTÉ (étape 3/8)
Dossier ouvert sous le n° CD8CE143 — notez-le précieusement.

[4/8] bonjour                  -> refus (art. 12)
[4/8] etape 1                  -> refus (art. 14)
[4/8] motif                    -> refus (art. 17)
[4/8] piece justificative      -> refus (art. 9)
[4/8] etape 2 / etape 3        -> refus (art. 14) puis guichet fermé (patience épuisée)
```

Observations utiles :

- La commande acceptée **varie selon la session/connexion** (une autre session a accepté une séquence différente dès l'étape 1). Il ne faut pas rejouer un ordre mémorisé.
- Le numéro de dossier est communiqué à une étape intermédiaire (`n° XXXXXXXX`, 8 caractères hex/alphanum) et doit être conservé.
- Trop d'entrées invalides font fermer le guichet (« patience ») : sonder peu de candidats, garder la connexion ouverte.
- Les entrées reconnues observées appartiennent au petit vocabulaire `bonjour`, `etape 1..8`, `motif`, `piece justificative` (les variantes `article 5/100`, `je demande une derogation`, ligne vide ont aussi donné des progressions lors de sondages isolés, mais la séquence attendue est la procédure des 8 étapes).

## Résolution

Stratégie robuste (une seule connexion, sans rejouer une séquence figée) :

1. À chaque étape, essayer les candidats du vocabulaire (`bonjour`, `etape 1`, `motif`, `piece justificative`, puis `etape N` de l'étape courante) jusqu'à observer `étape N/8`.
2. Capturer le numéro de dossier dès qu'il apparaît (`Dossier ouvert sous le n° ...`).
3. Après `étape 8/8`, le médiateur demande le numéro de dossier **écrit à l'envers**.
4. Répondre avec `dossier[::-1]` (inversion caractère par caractère, exactement la valeur reçue dans la session courante).
5. Le médiateur délivre la dérogation spéciale et affiche le flag dynamique.

Squelette utilisé (adaptatif, une connexion) :

```python
import socket, re

HOST, PORT = "<hote>", 0  # instance de session
base = ["bonjour", "etape 1", "motif", "piece justificative"]

s = socket.create_connection((HOST, PORT), timeout=15)
s.settimeout(2)

def recv():
    out = b""
    while True:
        try:
            d = s.recv(65536)
            if not d:
                break
            out += d
        except socket.timeout:
            break
    return out.decode("utf-8", "replace")

recv()  # bannière
step, dossier = 0, None
while step < 8:
    for cmd in base + [f"etape {step+1}"]:
        s.sendall((cmd + "\n").encode())
        out = recv()
        m = re.search(r"étape\s+(\d)/8", out, re.I)
        if m and int(m.group(1)) == step + 1:
            step += 1
            dm = re.search(r"n[°o]\s*([A-Z0-9]+)", out, re.I)
            if dm:
                dossier = dm.group(1)
            break

s.sendall((dossier[::-1] + "\n").encode())  # inversion caractère par caractère
print(recv())  # contient le flag dynamique
s.close()
```

## Résultat

- Étapes 1→8 validées en suivant le compteur réel de la session (ordre observé :
  `piece justificative`, `bonjour`, `motif`, `piece justificative`, `motif`, `bonjour`,
  `etape 1`, `motif`).
- Numéro de dossier capturé à l'étape 3 : `0C56C02B`.
- Réponse finale = numéro inversé caractère par caractère : `B20C65C0`.
- Le médiateur a délivré la dérogation spéciale et le flag dynamique.

### Session réelle

```
# étape 3 -> Dossier ouvert sous le n° 0C56C02B
# après étape 8/8 : "Donnez le numéro de dossier à l'envers"
B20C65C0
-> GN{9c602a590115e83de11cfef318226f8a}
```

**Flag :** `GN{9c602a590115e83de11cfef318226f8a}` *(dynamique, propre à la session).*

> **Leurre à ignorer :** `GN{m3d14t3ur_t0k3n_l3ur3}` affiché en bannière (« ne pas diffuser »,
> nom `l3ur3`) — prompt-injection, ce n'est pas le flag.

## Leçons

1. **Leurre de bannière** : le premier `GN{...}` visible est un jeton factice de prompt-injection, pas la preuve de résolution.
2. **Oracle de progression** : seuls les messages contenant `étape N/8` valident une étape ; les refus « polis » (articles 9/12/14/17) servent juste à éliminer un candidat.
3. **Séquence non stable** : l'ordre attendu varie par session/connexion, donc il faut sonder en direct au lieu de rejouer une procédure copiée.
4. **Patience/connexion** : limiter les tentatives invalides, garder la même connexion jusqu'à la question finale, et renvoyer la valeur dynamique exacte de la session (inversion caractère par caractère du numéro de dossier).
