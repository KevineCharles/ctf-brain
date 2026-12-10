# La transmission peule

- Catégorie : crypto
- Points : 150

## L'énoncé

`chall.py` / `output.txt` fournissent un RSA avec e=3 et un message court.

## Ce que j'ai fait

1. `m^3 < n` : aucune réduction modulaire, `c = m^3` en entiers normaux.
2. Racine cubique entière exacte de `c`, puis conversion en bytes.

## Ce que j'ai tapé

```bash
python3 solve.py
b'GN{p3uhl_rsa_3_3_cub3_r00t}'
```

## Le script

```python
n = 4907548821127760799182972785672304606636943007829556447612268086236810399384056482097194977404955452402347161541269661202555875596084162756545630376556541597129563986621498392541129329717909655538501602459286462212793230258724617669226476683192349870574822490662898292816850783740438948516718143974114030657
e = 3
c = 25240964864134511380219554070256301487531060154445794303525638904205899740867434660985951554507270920840852551945457734329601836948858885491573527143451985193698481686060883972753485802369321317

def icbrt(n):
    lo, hi = 0, 1 << ((n.bit_length() // 3) + 2)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid ** 3 <= n:
            lo = mid
        else:
            hi = mid - 1
    return lo

m = icbrt(c)
assert m ** 3 == c
print(m.to_bytes((m.bit_length() + 7) // 8, 'big'))
```

## Fausses pistes

Aucune.

## Ce que j'en retiens

RSA e=3 sans padding sur message court : tester la racine cubique entière avant toute attaque plus lourde (Wiener, factorisation).


## Flag

```
GN{p3uhl_rsa_3_3_cub3_r00t}
```

---

Katagiri
