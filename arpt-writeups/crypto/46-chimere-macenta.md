# La chimère de Macenta

- **Catégorie :** Crypto
- **Points :** (Hard)
- **Difficulté :** ⭐⭐⭐
- **Flag :** `GN{52b5c88cfcd0b462d3128593f4d769c1}`

## Énoncé

Coffre « Chimera v1 » (banque de Macenta). Chiffrement **ChaCha20 RFC 8439**. L'outil
`vault-macenta <fichier> <mot-de-sel>` : depuis la v1.2 le « mot-de-sel » est **ignoré**,
l'outil « tire un sel aléatoire interne à chaque exécution » et sort le **chiffré brut**.
On dispose du coffre chiffré et on peut obtenir un **accusé de réception** (plaintext connu
scellé par la même chambre forte).

## Vulnérabilité : réutilisation du keystream (nonce/clé réutilisés)

ChaCha20 est un **chiffre de flux** : `C = P ⊕ keystream(clé, nonce)`. La « v1.2 » prétend
tirer un sel aléatoire, mais en pratique la **même clé maîtresse + même nonce** sont
réutilisés → **même keystream** pour tous les scellés. Deux chiffrés sous le même keystream
vérifient `C₁ ⊕ C₂ = P₁ ⊕ P₂`.

En disposant d'un **accusé de réception** dont on connaît le texte clair `P_known`, on
récupère le keystream :

```
keystream = C_known ⊕ P_known
flag       = C_vault ⊕ keystream[:len(C_vault)]
```

Les probes (`p0.bin`, `p1.bin`, `p16.bin`, `p80.bin`, `pt.bin`) confirment la réutilisation
octet par octet (keystream identique à différents offsets connus), puis on XOR le coffre.

```python
ks   = bytes(a^b for a,b in zip(C_known, P_known))   # keystream récupéré
flag = bytes(a^b for a,b in zip(C_vault, ks))
```

Résultat :

```
GN{52b5c88cfcd0b462d3128593f4d769c1}
```

**Leurres :** `GN{ch1m3r4_f1ch3_4ud1t_cl0tur3}`, `GN{3xtr41t_v1_n0t_r34l}`,
`GN{v4ult_c0nf0rm1t3_p455_ch3m1n}`.

## Leçons

1. **« Sel aléatoire interne » ≠ sécurité** : si clé+nonce sont en fait fixes, le keystream se réutilise → **two-time pad**.
2. **Accusé de réception = known-plaintext** : il suffit à récupérer le keystream et déchiffrer le coffre.
3. ChaCha20/stream cipher : la sécurité repose **entièrement** sur l'unicité (clé, nonce).

---

*ARPT Cyber Challenge 2026 — Katagiri*
