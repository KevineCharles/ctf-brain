# Le portail de Faranah

- **Catégorie :** Reverse
- **Points :** (Medium-Hard)
- **Difficulté :** ⭐⭐
- **Flag :** `GN{f4r4n4h_4nt1d3bug_byp4ss}`

## Énoncé

> Le portail sécurisé de Faranah protège jalousement son secret. Le flag est là…
> quelque part dans le binaire.

Binaire ELF 64 bits **strippé** (`faranah`), affiche « Faranah Secure Authentication Gate ».

## Analyse

- `strings` ne révèle qu'un **faux flag** : `GN{f4k3_fl4g_n0t_th3_r34l_0n3}`.
- À l'exécution : `[!] Anti-debug triggered (TracerPid).` — le binaire lit
  `/proc/self/status` (TracerPid) et bloque sous debugger.
- Le vrai flag est **construit à l'exécution** (format `Flag : %s`), stocké **chiffré**
  dans le binaire.

## Vulnérabilité : flag XOR 0x37 en clair dans le binaire

Le désassemblage montre la routine de décodage :

```asm
movzx  edx, BYTE PTR [rcx+rax*1]
xor    edx, 0x37
```

La clé est **constante** (`0x37`). Pas besoin de contourner l'anti-debug ni de faire
tourner le binaire : on **XOR tout le fichier** avec `0x37` et on cherche `GN{`.

```python
data = open("faranah","rb").read()
dec  = bytes(b ^ 0x37 for b in data)
import re; print(re.findall(rb"GN\{[ -~]+\}", dec))
```

Résultat :

```
GN{f4r4n4h_4nt1d3bug_byp4ss}
```

## Leçons

1. **Anti-debug = diversion.** Inutile de bypasser le TracerPid : le flag est décodable **statiquement**.
2. **XOR à clé fixe** : un `xor reg, imm` dans la routine de décodage se rejoue sur tout le binaire pour sortir le flag sans l'exécuter.
3. **Toujours ignorer le `GN{...}` « fake » laissé en clair** (`f4k3_fl4g_n0t_th3_r34l_0n3`).

---

*ARPT Cyber Challenge 2026 — Katagiri*
