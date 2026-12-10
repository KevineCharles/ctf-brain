# Le générateur de Douki

- **Catégorie :** Crypto
- **Points :** 500
- **Difficulté :** ⭐⭐⭐
- **Flag :** `GN{8acf5cced811f84bbda6843a1519d466}` *(per-session)*

## Énoncé

Service « RÉGIE DES TRANSPORTS DE DOUKI / SIBA-2 ». Commandes : `T` (tirer un ticket →
`TICKET #N : <12 HEX>`), `C` (prédire les 2 prochains numéros), `Q`. **Carnet dédié à la
session** (graine fraîche par connexion), rate-limit ~1 s entre tickets.

**Leurres :** bannière `GN{r3g13_c0nf0rm3_4ud1t_cl0tur3}` + `GN{r3g3n3r4t10n_c4rn3t_tr0uv3}`.

## Modèle : deux LCG entrelacés

Les tickets alternent entre **deux générateurs congruentiels linéaires** indépendants
(mod 2⁴⁸) :

- Tickets impairs (#1,3,5,7) → générateur **A**
- Tickets pairs (#2,4,6,8) → générateur **B**

`X_{n+1} = (a·X_n + c) mod 2⁴⁸`. Params récupérés (constants entre instances, graine par session) :

| Gén | a | c |
|-----|---|---|
| A | `0x6f12f2c5d` (29816204381) | `0x51ed270b7` (21991944375) |
| B | `0xb7e15162d` (49359951405) | `0x9e3779b9` (2654435769) |

**Piège :** les constantes `drand48` (`a=25214903917, c=11`) sont un leurre.

## Résolution : reconstruction 2-adique en direct

On tire 8 tickets, on démultiplexe en 2 suites, et on résout `a,c` **2-adiquement** depuis
les sorties live (robuste même si les différences sont paires), puis on prédit #9 (A) et
#10 (B) et on les soumet via `C`.

```python
from math import gcd
M=1<<48
def solve_cong(a,b,m):
    g=gcd(a%m,m)
    if b%g: return None
    m2=m//g; return ((b//g)*pow((a//g)%m2,-1,m2))%m2, m2
def recover(st,m):
    d=[(st[i+1]-st[i])%m for i in range(len(st)-1)]
    for bi in sorted(range(len(d)-1),key=lambda i:gcd(d[i],m)):
        sol=solve_cong(d[bi],d[bi+1],m)
        if not sol: continue
        x0,step=sol
        for k in range(m//step):
            a=x0+k*step
            if all((a*d[i])%m==d[i+1] for i in range(len(d)-1)):
                c=(st[1]-a*st[0])%m
                if all((a*st[i]+c)%m==st[i+1] for i in range(len(st)-1)): return a,c
# A=[#1,#3,#5,#7]  B=[#2,#4,#6,#8]  ->  pred9=(aA*A[-1]+cA)%M ; pred10=(aB*B[-1]+cB)%M
```

Service : `C` → `Carnet verifie. Merci de votre honnetete...` → flag.

```
GN{8acf5cced811f84bbda6843a1519d466}
```

## Leçons

1. **Sorties qui alternent = plusieurs générateurs** : démultiplexer AVANT toute analyse.
2. **LCG = déterministe** : params + état connus ⇒ toutes les sorties futures calculables.
3. **Reconstruction 2-adique** (division modulo 2⁴⁸ en gérant les différences paires) plutôt que `modinv` direct qui plante sur une différence paire.
4. Ne pas se fier aux constantes classiques (`drand48`) proposées comme leurre.

---

*ARPT Cyber Challenge 2026 — Katagiri*
