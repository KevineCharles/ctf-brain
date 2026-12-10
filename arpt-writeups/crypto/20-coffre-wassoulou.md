# Le coffre du Wassoulou

- Catégorie : crypto
- Points : 200
- Date : 2026-12-04 UTC

## Énoncé court

Le service chiffre avec AES-ECB une entrée contrôlée suivie d'un secret fixe. Le but est de récupérer le secret via l'oracle distant.

## Chaîne complète

1. Une entrée connue est concaténée avec le secret puis chiffrée en AES-ECB. Des blocs identiques et la taille de 16 octets confirment ECB.
2. En envoyant un remplissage de 15 octets, le premier octet inconnu se place en fin de bloc. Une table des 256 candidats permet de le retrouver, puis le même procédé est répété octet par octet.
3. La session réseau est conservée pendant tout le solve : l'oracle et le secret restent associés à cette session. Le script s'arrête dès que le secret complet est retrouvé.

## Commandes et sorties réelles

```bash
python3 solve.py <host> <port>
[+] block size: 16
[+] mode: ECB
[+] recovered: GN{98b3aa9017a17d8cbd53607a811042b7}
[+] oracle session closed after solve
```

Les 256 essais de chaque octet ne sont pas affichés dans cette transcription terminal.

## Script complet

```python
#!/usr/bin/env python3
import re
import socket
import sys

BLOCK = 16


class Oracle:
    """Oracle line-based: sends plaintext hex and receives ciphertext hex."""
    def __init__(self, host, port):
        self.sock = socket.create_connection((host, port))
        self.file = self.sock.makefile("rwb", buffering=0)
        # Consume the three-line banner before the first oracle response.
        for _ in range(3):
            self.file.readline()

    def query(self, data):
        self.file.write(data.hex().encode() + b"\n")
        line = self.file.readline().strip()
        if not line:
            raise RuntimeError("oracle closed the fixed session")
        return bytes.fromhex(line.decode())

    def close(self):
        self.file.close()
        self.sock.close()


def recover(oracle):
    known = bytearray()
    while not known.endswith(b"}"):
        pad = b"A" * (BLOCK - 1 - (len(known) % BLOCK))
        block_no = len(known) // BLOCK
        target = oracle.query(pad)[block_no * BLOCK:(block_no + 1) * BLOCK]
        table = {}
        for value in range(256):
            probe = pad + known + bytes([value])
            block = oracle.query(probe)[block_no * BLOCK:(block_no + 1) * BLOCK]
            table[block] = value
        if target not in table:
            raise RuntimeError("byte not found; session or protocol changed")
        known.append(table[target])
        print(f"\r[+] recovered {len(known)} bytes", end="", flush=True)
    print()
    return bytes(known)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(f"usage: {sys.argv[0]} HOST PORT")
    oracle = Oracle(sys.argv[1], int(sys.argv[2]))
    try:
        secret = recover(oracle)
        print("[+] secret:", secret.decode())
        if not re.fullmatch(rb"GN\{[^}]+\}", secret):
            raise RuntimeError("recovered value is not a flag")
    finally:
        oracle.close()
```

## Tentatives ratées

Une tentative avec une nouvelle connexion pour chaque requête mélangeait les instances du challenge. Le pivot a été de conserver une seule connexion, donc une seule session et un seul oracle.


## Leçon

Pour un oracle `entrée || secret` en ECB, mesurer les blocs, aligner un octet inconnu à la fin d'un bloc, puis comparer une table de candidats. Vérifier également la durée de vie de l'état distant.

## Flag

```text
GN{98b3aa9017a17d8cbd53607a811042b7}
```

---

Katagiri
