# Le secret des Baga

- Catégorie : reverse
- Points : 150

## L'énoncé

Binaire ELF x86_64 stripped. Je devais retrouver la phrase secrète de 27 caractères qui satisfait l'encodage maison. Le fichier initialement distribué était bugué ; les organisateurs l'ont remplacé par une version avec une vraie comparaison.

## Ce que j'ai fait

1. Télécharger la version corrigée depuis CTFd (`sha256 d25710cb55ba177db2500bc3beb08a50dc73829fb32ac77b4ed3e168a9d3690a`).
2. Désassembler `main` : `strlen == 0x1b`, puis `out[i] = (in[i] + i) ^ 0x55`, puis comparaison octet par octet avec la table de 27 bytes en `.rodata` à `0x4021d0`.
3. Inverser la contrainte `in[i] = ((target[i] ^ 0x55) - i) & 0xff`, obtenir `GN{b4g4_cust0m_3nc0d3r_r3v}` et valider avec le binaire.

## Ce que j'ai tapé

```bash
$ sha256sum /home/Katagiri/arpt-ctf-challenge/14/baga_fixed
d25710cb55ba177db2500bc3beb08a50dc73829fb32ac77b4ed3e168a9d3690a  /home/Katagiri/arpt-ctf-challenge/14/baga_fixed

$ objdump -d -M intel /home/Katagiri/arpt-ctf-challenge/14/baga_fixed | sed -n '/401169:/,/4011c5:/p'
401169: call strlen
401178: cmp r8,0x1b
401188: movzx edx,BYTE PTR [r12+rax]
40118d: add edx,eax
40118f: xor edx,0x55
4011a6: lea rsi,[rip+0x1023]        # 4021d0
4011be: cmp BYTE PTR [rcx+rax],dl

$ objdump -s -j .rodata /home/Katagiri/arpt-ctf-challenge/14/baga_fixed | grep -A2 4021d0
4021d0 121a2830 6d396f33 3e2b282a 692f3817
4021e0 2b211722 12d220dc 1edac2

$ printf '%s\n' 'GN{b4g4_cust0m_3nc0d3r_r3v}' | /home/Katagiri/arpt-ctf-challenge/14/baga_fixed
[+] Encodage correct ! Voici votre accès :
[+] Flag : GN{b4g4_cust0m_3nc0d3r_r3v}
```

## Le script

```python
import re
import subprocess

path = '/home/Katagiri/arpt-ctf-challenge/14/baga'

objdump = subprocess.check_output(['objdump', '-s', '-j', '.rodata', path], text=True)
blob = ''
for line in objdump.splitlines():
    match = re.match(r'\s*([0-9a-f]+)\s+((?:[0-9a-f]{2,8}\s+){1,4})', line)
    if match and int(match.group(1), 16) >= 0x4021d0:
        blob += ''.join(match.group(2).split())

target = bytes.fromhex(blob[:54])
flag = ''.join(chr(((byte ^ 0x55) - index) & 0xff) for index, byte in enumerate(target))

result = subprocess.run([path], input=(flag + '\n').encode(), capture_output=True, text=True, timeout=10)
assert 'Encodage correct' in result.stdout, result.stdout
print(flag)
```

## Fausses pistes

Le premier binaire fourni ne comparait jamais le résultat : toute chaîne de 29 caractères affichait « Encodage incorrect ». Le téléchargement d'un nouvel exemplaire avant correction donnait le même hash `35c05a4c...`. Après correction par les organisateurs, le hash a changé et la comparaison est apparue. Ne pas continuer à chercher dans l'ancien binaire.

## Ce que j'en retiens

Quand un reverse « sans comparaison » apparaît, revérifier le fichier distribué quelques minutes plus tard : un challenge peut être corrigé en direct. Les watchers de hash de fichiers permettent de détecter le remplacement sans refaire toute l'analyse.


## Flag

```
GN{b4g4_cust0m_3nc0d3r_r3v}
```

---

Katagiri
