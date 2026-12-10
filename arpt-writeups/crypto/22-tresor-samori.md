# Le trésor de Samori

- **Catégorie :** Crypto
- **Points :** (Medium)
- **Difficulté :** ⭐⭐
- **Flag :** `GN{s4m0r1_w13n3r_sm4ll_d}`

## Énoncé

RSA « Samori Wiener (d petit) ». On fournit `n, e, c` (fichiers `chall.py`, `output.txt`).

```python
d = getPrime(100)                 # exposant privé PETIT
# ... d < n**0.25 // 3 ...
e = inverse(d, phi)               # e ÉNORME
c = pow(m, e, n)
```

L'exposant public `e` est anormalement grand (proche de `n`) → signe caractéristique d'un
**d petit**.

## Vulnérabilité : attaque de Wiener

Quand `d < n^(1/4)/3`, l'exposant privé se retrouve dans les **réduites de la fraction
continue** de `e/n`. On déroule les convergents `k/d` ; pour chaque `d` candidat, on teste
si `(e·d − 1)` est divisible par `k` et si le `φ` reconstruit donne un `n = p·q` cohérent.

```python
from Crypto.Util.number import long_to_bytes
def cf(e,n):
    q,r=divmod(e,n); yield q
    while r: e,n=n,r; q,r=divmod(e,n); yield q
def convergents(e,n):
    num0,num1,den0,den1=0,1,1,0
    for q in cf(e,n):
        num0,num1=num1,q*num1+num0
        den0,den1=den1,q*den1+den0
        yield num1,den1              # k, d
for k,d in convergents(e,n):
    if k==0: continue
    if (e*d-1)%k: continue
    phi=(e*d-1)//k
    # résoudre x^2 - (n-phi+1)x + n = 0 -> p,q entiers ?
    b=n-phi+1; disc=b*b-4*n
    if disc<0: continue
    s=int(disc**0.5)
    if s*s==disc:
        m=pow(c,d,n); print(long_to_bytes(m)); break
```

Résultat :

```
GN{s4m0r1_w13n3r_sm4ll_d}
```

## Leçons

1. **`e` géant ⇒ `d` petit** : réflexe Wiener.
2. **Condition** : `d < n^¼/3` garantit que `d` apparaît comme dénominateur d'un convergent de `e/n`.
3. **Validation** : vérifier chaque candidat en résolvant l'équation quadratique `p,q` (discriminant carré parfait).

---

*ARPT Cyber Challenge 2026 — Katagiri*
