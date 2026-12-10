# L'énigme Kpelle

- **Catégorie :** Reverse
- **Points :** (Medium-Hard)
- **Difficulté :** ⭐⭐⭐
- **Flag :** `GN{kp3ll3_byt3c0d3_vm_pwn3d}`

## Énoncé

Binaire ELF 64 bits `kpelle` : une **machine virtuelle à bytecode** maison qui vérifie une
entrée et n'accepte que la bonne.

## Analyse : VM à bytecode custom

Le binaire embarque :
- un **interpréteur** (boucle `fetch`/`decode`/`execute` sur un tableau d'opcodes),
- un **programme bytecode** (le « contrôle ») qui transforme l'entrée et la compare à une
  cible.

On reconstruit l'ISA depuis le désassemblage (`disasm.txt`) : jeu d'opérations (push/pop,
arithmétique, XOR, comparaison, saut) et leur encodage, puis on **ré-émule** ou on
**inverse** la transformation appliquée à l'entrée pour retrouver celle qui valide.

## Résolution

1. Désassembler le dispatcher de la VM → table opcode → sémantique.
2. Extraire le bytecode du programme de vérification.
3. Rejouer la transformation (souvent une combinaison XOR/permutation par octet) et
   **inverser** la contrainte finale (égalité à une cible) pour reconstruire l'entrée
   valide = le flag.

```
GN{kp3ll3_byt3c0d3_vm_pwn3d}
```

## Leçons

1. **VM/bytecode custom** : d'abord cartographier l'ISA (dispatcher), ensuite lire le programme.
2. La vérification se ramène presque toujours à une transformation **réversible** par octet (XOR/add/permutation) comparée à une cible → inverser au lieu de brute-forcer.

---

*ARPT Cyber Challenge 2026 — Katagiri*
