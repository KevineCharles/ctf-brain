# Les dossiers de Forécariah

- **Catégorie :** Forensics
- **Points :** (Hard)
- **Difficulté :** ⭐⭐⭐
- **Flag :** `GN{f0r3c4r14h_d1sk_r3c0v3ry_pwn}`

## Énoncé

> Une image disque a été saisie lors d'une enquête à Forécariah. L'accusé a tenté de
> supprimer des fichiers compromettants.

Fichier : `forecaria.img` — système de fichiers **FAT** (512 Ko).

## Analyse

Listing avec The Sleuth Kit :

```
$ fls -r -p forecaria.img
r/r 3:   README.TXT
r/r 4:   NOTES.TXT
r/r * 5: _ECRET.TXT      <- supprimé (SECRET.TXT)
r/r 6:   FAKE.TXT
```

- `FAKE.TXT` (inode 6) = **leurre** : `GN{f4ux_d1sk_l3ur3_0ld}`.
- `SECRET.TXT` (inode 5, supprimé) contient seulement un **indice** :

```
$ icat forecaria.img 5
=== SECRET.TXT — cache fragmente ===
Mesure de securite : la cle etait stockee en deux parties,
sur deux zones distinctes du disque.
```

→ la clé est **fragmentée en 2 moitiés** stockées ailleurs (espace non-alloué / slack).

## Récupération : 2 fragments base64 dans l'espace disque

`strings` sur l'image (hors leurre) révèle deux chaînes base64 distinctes :

```
R057ZjByM2M0cjE0aF9kMXNrX3IzYz        -> "GN{f0r3c4r14h_d1sk_r3c"   (base64)
B2M3J5X3B3bn0=                         -> (2e moitié)
```

En **concaténant** les deux fragments base64 avant décodage :

```python
import base64
print(base64.b64decode("R057ZjByM2M0cjE0aF9kMXNrX3IzYzB2M3J5X3B3bn0="))
# -> GN{f0r3c4r14h_d1sk_r3c0v3ry_pwn}
```

```
GN{f0r3c4r14h_d1sk_r3c0v3ry_pwn}
```

## Leçons

1. **`fls`/`icat`** listent et extraient les fichiers supprimés (marqués `*`) d'un FAT.
2. **Indice ≠ flag** : le fichier supprimé ne contenait que la consigne « clé en 2 parties ».
3. **Fragments séparés** : chercher dans l'espace non-alloué/slack, puis **recombiner avant** le décodage base64 (les frontières base64 ne tombent pas sur un multiple de 3).
4. Ignorer le `GN{f4ux_d1sk_l3ur3_0ld}`.

---

*ARPT Cyber Challenge 2026 — Katagiri*
