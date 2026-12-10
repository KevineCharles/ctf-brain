# Manifeste d'intention

- **Catégorie :** Reverse
- **Points :** (Easy)
- **Difficulté :** ⭐
- **Flag :** `GN{l35_n0mbr3_pr3m13r_4u_c03ur_d35_m47h5}`

## Énoncé

> Une application « SyliProtect » circule sur WhatsApp. Elle promet de protéger vos comptes
> mobile money contre la fraude…

Fichier : `ARPT_Securite.apk` (package `gn.syliprotect`).

## Analyse de l'APK

Le `MainActivity` ne fait quasiment rien : il lit une **meta-data du manifeste** et
**ping** l'URL correspondante.

```xml
<!-- AndroidManifest.xml (aapt dump xmltree) -->
<meta-data android:name="gn.syliprotect.API_ENDPOINT"
           android:value="https://syliprotect-7f3k2.netlify.app"/>
```

```java
// MainActivity.ping()
new URL(metaData.getString("gn.syliprotect.API_ENDPOINT")).openConnection();
```

→ le « manifeste d'intention » pointe vers un **endpoint Netlify**.

## L'endpoint : un défi crypto côté client

La page `https://syliprotect-7f3k2.netlify.app` (titre « CTF Challenge — GN Prime »)
contient un terminal JS qui **déchiffre le flag en AES-GCM**, la clé étant **dérivée par
PBKDF2 d'un nombre** entré par l'utilisateur :

```js
const ENC={s:"ksu9Za2ozUFoEmYGm7R1EQ==", i:"GPpa4QrM46izrsLk",
           c:"sQfkSzlitWnITXncNdExx1XSKlCqgDnQPjaFFWrE8frWr3sQtRkx+ZZxCmAszJkYohzJtBJM/h2n",
           n:3e5};
// PBKDF2(SHA-256, salt=s, iter=300000) -> AES-GCM-256 ; decrypt(iv=i, c)
```

Les **hints** du JS donnent les contraintes sur le nombre `X` :

- `X` premier (`isPrime`)
- `67 ≤ X ≤ 500`
- `Σ chiffres(X) ≡ 0 (mod 13)` → comme `Σ ≤ 22`, cela force **Σ = 13**
- `ord(X, P) == 7`

## Résolution : brute-force des candidats contre le déchiffrement réel

Les premiers de `[67,500]` à somme de chiffres 13 : `67,139,157,193,229,283,337,373,409,463`.
On teste chacun : celui dont l'AES-GCM **authentifie** (tag valide) est le bon.

```python
import base64, hashlib
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
s=base64.b64decode("ksu9Za2ozUFoEmYGm7R1EQ==")
iv=base64.b64decode("GPpa4QrM46izrsLk")
ct=base64.b64decode("sQfkSzlitWnITXncNdExx1XSKlCqgDnQPjaFFWrE8frWr3sQtRkx+ZZxCmAszJkYohzJtBJM/h2n")
for x in [67,139,157,193,229,283,337,373,409,463]:
    key=hashlib.pbkdf2_hmac('sha256', str(x).encode(), s, 300000, 32)
    try:
        print(x, AESGCM(key).decrypt(iv, ct, None).decode()); break
    except Exception: pass
```

→ **X = 337** (premier, Σchiffres = 13) déchiffre :

```
GN{l35_n0mbr3_pr3m13r_4u_c03ur_d35_m47h5}
```

## Leçons

1. **« Manifeste d'intention »** = jeu de mots sur l'`AndroidManifest` + les `Intent` : le secret est une **meta-data** pointant un endpoint.
2. **Crypto côté client** : clé AES-GCM dérivée PBKDF2 d'un nombre → le **tag GCM** sert d'oracle, on brute-force le petit espace de candidats.
3. **Réduire l'espace** avec les contraintes (premier + intervalle + somme de chiffres ≡ 0 mod 13 ⇒ Σ=13) : ~10 candidats seulement.

---

*ARPT Cyber Challenge 2026 — Katagiri*
