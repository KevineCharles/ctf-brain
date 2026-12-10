# La licence Syli

- **Catégorie :** Reverse
- **Points :** (Medium)
- **Difficulté :** ⭐⭐
- **Flag :** `GN{syl1_l1c3ns3_cr4ck3d_0k}`

## Énoncé

> Le système de licence **Syli** vérifie chaque clé avant d'accorder l'accès. Trouvez la
> clé de licence valide.

Binaire ELF 64 bits **strippé** (`syli`). Demande une clé, répond
`longueur invalide / checksum incorrect / structure incorrecte / format invalide`, et sur
clé valide : `[+] Licence valide ! Bienvenue.` puis `[+] Flag : %s`.

## Analyse de la validation (désassemblage)

La clé attendue est elle-même au format flag, **27 caractères** :

| Contrôle | Contrainte |
|----------|-----------|
| longueur | `strlen == 0x1b` (27) |
| préfixe | `[0]='G' (0x47)`, `[1]='N' (0x4e)`, `[2]='{' (0x7b)`, `[26]='}' (0x7d)` |
| checksum | somme des octets d'**indice pair** (0,2,…,26) `== 0x4ef` (1263) |
| miroir XOR | `key[i] ^ key[26-i] == T[i]` pour `i=0..12` (table 13 o @ `0x402238`) |
| structure | `key[5..25]` imprimables ; au moins un `_` **et** au moins un chiffre |

## Le raccourci : le flag est indépendant de la clé

Après `Licence valide`, le flag affiché est **une table séparée** à `0x404050`,
décodée par `XOR 0x2a` — il **ne dépend pas** de la clé saisie :

```asm
movzx edx, BYTE PTR [rcx+rax*1]   ; rcx = 0x404050
xor   edx, 0x2a
mov   BYTE PTR [r8+rax*1], dl      ; 27 octets
```

On extrait donc directement les 27 octets à `0x404050` et on XOR `0x2a` :

```python
import struct
d=open("syli","rb").read()
# mapper VA 0x404050 -> offset fichier via les section headers, puis:
raw=d[0x3050:0x3050+27]                 # offset résolu
print(bytes(b^0x2a for b in raw).decode())
```

Résultat :

```
GN{syl1_l1c3ns3_cr4ck3d_0k}
```

*(Le flag est aussi une clé valide : il respecte le format `GN{…}` 27 car.)*

## Leçons

1. **Le flag n'est pas toujours la clé.** Ici la validation complexe (checksum + miroir XOR + structure) est une diversion : le flag est une chaîne `XOR 0x2a` à part.
2. **Repérer la routine d'affichage** (`Flag : %s`) et remonter à la table source + son XOR.
3. **Mapper VA→offset** via les en-têtes de section pour extraire les octets statiques.

---

*ARPT Cyber Challenge 2026 — Katagiri*
