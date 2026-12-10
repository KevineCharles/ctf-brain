# Le code du Kankélé

- Catégorie : reverse
- Points : 100

## L'énoncé

Binaire ELF x86_64 strippé `kankel` : retrouver la phrase attendue, sans nécessairement l'exécuter.

## Ce que j'ai fait

1. Le binaire lit 0x40 octets, tronque au `\n`, puis compare avec un buffer de 0x1b octets en `.rodata` (0x4021b0) déchiffré par XOR `0x42`.
2. Le buffer chiffré étant statique, le décoder directement depuis le fichier.

## Ce que j'ai tapé

```bash
objdump -d -M intel kankel
# lea rcx, [rip+...] pointe vers 0x4021b0 (.rodata)
# xor $0x42 applique un XOR octet par octet
```

## Le script

```python
data = open('kankel', 'rb').read()
off = 0x4021b0 - 0x402000 + 0x2000
ct = data[off:off + 0x1b]
pt = bytes(b ^ 0x42 for b in ct)
print(pt.decode())
```

## Fausses pistes

Aucune.

## Ce que j'en retiens

Pour un crackme XOR constant + `strcmp`, décoder statiquement le `.rodata` est plus rapide que de triturer le binaire.


## Flag

```
GN{k4nk3l3_x0r_1s_t00_3asy}
```

---

Katagiri
