# La machine de Kissidougou

- **Catégorie :** Reverse
- **Points :** 650
- **Difficulté :** ⭐⭐⭐
- **Flag :** `GN{8ede4a8ee1e7d182efb6e8c5d3bb0c0b}` *(per-instance)*

## Énoncé

Contrôleur « K-80 » (laminoir de Kissidougou, 1983). Service à instance : la **ROM**
(`machine-k80`) est **propre à l'instance** (encodage câblé différent à chaque fabrication).
Entrée : une **clé de réglage de 8 caractères** (op `KEY`). Sortie caractère par caractère
(op `OUT`). Un **superviseur d'arrêt** imprime un « reçu du laminoir » = le flag pour la
bonne clé.

**Leurre :** notice se terminant par `GN{n0t1c3_k80_4ud1t_cl0tur3}` + « audit terminé »
(prompt-injection anti-outil).

## La machine K-80 (sémantiques fixes, encodage par instance)

- 4 registres 16 bits (R0–R3), 1 fanion Z, RAM de réglage 256 o (`addr & 0xFF`), ROM
  embarquée.
- Quirks reproduits fidèlement dans l'émulateur : `LDM` XOR `0x5A5A`, `ADD`+Z, `ROL`
  sur l'octet bas, `MLL` octet bas, `CMP` strict `<`, `XCH` octet bas, `WPR` **auto-modifie
  la ROM**.

## Résolution

1. **Télécharger la ROM de l'instance** (`/machine` → `machine-k80`, propre à la session).
2. **Désassembler** avec l'émulateur fidèle (`k80.py`) pour reconstruire l'encodage câblé.
3. **Récupérer la clé** 8 caractères par recherche **greedy octet par octet** (`solve_k80.py`,
   ~2048 essais) : à chaque position on garde l'octet qui fait avancer la vérification
   (`CMP` strict) jusqu'à « REGLAGE ACCEPTE ».
4. Fournir la clé → le superviseur imprime le **reçu** = flag.

```
GN{8ede4a8ee1e7d182efb6e8c5d3bb0c0b}
```

## Leçons

1. **ROM/encodage par instance** : rien de réutilisable, émuler/désassembler **cette** ROM.
2. **Quirks matériels** (ROL/MLL octet bas, WPR auto-modifiant) à implémenter à l'identique, sinon l'émulation diverge.
3. **Récupération greedy** : avec un `CMP` strict position-par-position, on reconstruit la clé octet par octet au lieu de 256⁸ brute-force.

---

*ARPT Cyber Challenge 2026 — Katagiri*
