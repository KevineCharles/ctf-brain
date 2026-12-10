# Les sentiers Loma

- **Catégorie :** Misc
- **Points :** 100
- **Difficulté :** ⭐
- **Flag :** `GN{l0m4_m4z3_207_p4rf3ct}`

## Énoncé

> Naviguez dans ce labyrinthe pour trouver le chemin vers le flag.
>
> - Entrée : rangée 1, colonne 0 (gauche) ; Sortie : rangée 39, colonne 40 (droite)
> - `#` = mur, ` ` = couloir ; trouvez le chemin **le PLUS COURT (BFS)**
> - **Le flag est la longueur du chemin** : `GN{l0m4_m4z3_<longueur>_p4rf3ct}`

Le labyrinthe est fourni en **base64** dans `challenge.txt`.

## Résolution : BFS plus court chemin

On décode le labyrinthe, puis BFS de l'entrée `(1,0)` à la sortie `(39,40)` ; la longueur
du chemin le plus court complète le flag.

```python
import base64
from collections import deque
grid = base64.b64decode(open("maze_b64.txt").read()).decode().splitlines()
start, end = (1,0), (39,40)
q=deque([(start,0)]); seen={start}
while q:
    (r,c),d=q.popleft()
    if (r,c)==end: print("len =",d); break
    for dr,dc in ((1,0),(-1,0),(0,1),(0,-1)):
        nr,nc=r+dr,c+dc
        if 0<=nr<len(grid) and 0<=nc<len(grid[nr]) and grid[nr][nc]!='#' and (nr,nc) not in seen:
            seen.add((nr,nc)); q.append(((nr,nc),d+1))
```

Longueur trouvée = **207** →

```
GN{l0m4_m4z3_207_p4rf3ct}
```

## Leçons

1. **BFS** = plus court chemin dans une grille non pondérée.
2. Bien respecter l'énoncé : le flag **est** la longueur (pas le chemin), à injecter dans le gabarit.

---

*ARPT Cyber Challenge 2026 — Katagiri*
