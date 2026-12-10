# 28 — La parole du baobab

- **Catégorie** : Misc
- **Points** : 100
- **CTF** : ARPT Cyber Challenge 2026 (ctf.arpt.gov.gn)
- **Fichier** : `challenge.txt`

## L'énoncé

> Le Baobab, arbre de vie de la savane guinéenne, cache ses secrets sous plusieurs couches.
> Décodez le message suivant pour trouver le flag.
> Hint 1 : Commencez par du Base64...
> Hint 2 : ...puis regardez si la chaîne a été inversée...
> Hint 3 : ...puis encore du Base64...
> Hint 4 : ...puis Hex...
> Hint 5 : ...puis ROT13.

Message encodé fourni :
```
a2RUTTNNek14Y0RNekF6TnpNVE0zWVdOeFlUTXpRek0xY0RNM1lXTjBjVE0yRXpNeGNETXpBek54WXpNellXTm1aRE56WW1Od01ETnpZbU5pZFRNMFFUTg==
```

## Résolution

Les hints décrivent exactement la chaîne de décodage à suivre dans l'ordre :
Base64 → reverse (miroir de chaîne) → Base64 → Hex → ROT13.

J'ai tapé ce script :

```python
import base64, codecs

s = 'a2RUTTNNek14Y0RNekF6TnpNVE0zWVdOeFlUTXpRek0xY0RNM1lXTjBjVE0yRXpNeGNETXpBek54WXpNellXTm1aRE56WW1Od01ETnpZbU5pZFRNMFFUTg=='

# 1. Base64 decode
d = base64.b64decode(s).decode()
print('step1:', d)

# 2. Reverse la chaîne
rev = d[::-1]
print('step2 rev:', rev)

# 3. Base64 decode
d2 = base64.b64decode(rev).decode()
print('step3 b64:', d2)

# 4. Hex decode
h = bytes.fromhex(d2).decode()
print('step4 hex:', h)

# 5. ROT13
print('step5 rot13:', codecs.decode(h, 'rot13'))
```

J'ai obtenu :

```
step1: kdTM3MzMxcDMzAzNzMTM3YWNxYTMzQzM1cDM3YWN0cTM2EzMxcDMzAzNxYzMzYWNmZDNzYmNwMDNzYmNidTM0QTN
step2 rev: NTQ0MTdiNmYzNDMwNmYzNDZmNWYzMzYxNzAzMDcxMzE2MTc0NWY3MDc1MzQzMTYxNWY3MTMzNzAzMDcxMzM3MTdk
step3 b64: 54417b6f34306f346f5f33617030713161745f70753431615f713370307133717d
step4 hex: TA{o40o4o_3ap0q1at_pu41a_q3p0q3q}
step5 rot13: GN{b40b4b_3nc0d1ng_ch41n_d3c0d3d}
```


## Flag

```
GN{b40b4b_3nc0d1ng_ch41n_d3c0d3d}
```

## Ce que j'en retiens

Challenge purement mécanique : suivre scrupuleusement l'ordre indiqué par les hints
(Base64 → reverse → Base64 → Hex → ROT13), sans essayer de deviner un ordre "logique"
différent — l'énoncé donnait déjà la recette complète, inutile de bruteforcer les
permutations d'encodages.

---
*Write-up par Katagiri*
