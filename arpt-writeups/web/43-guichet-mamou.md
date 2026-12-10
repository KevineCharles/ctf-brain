# Le guichet de Mamou

- **Catégorie :** Web
- **Points :** 300
- **Difficulté :** ⭐⭐⭐
- **Flag :** `GN{2b00a51d44ad7dff9c9450fde8a5c2a3}` *(per-instance)*

## Énoncé

Application Flask « Guichet de Mamou » (instance, port 5000). La doc publique v1 affirme
que le jeton de session est « intégralement signé, rôle infalsifiable ». **C'est le piège
whitebox.**

## Vulnérabilité : signature de jeton qui ne couvre pas le rôle

Dans `app.py` (`make_token`/`read_token`) :

- charge utile base64 = `uid|exp|role`
- **mais la signature HMAC-SHA256 ne couvre QUE `uid|exp`** (le `role` est hors signature).

On réécrit donc le champ `role` (`citoyen` → `agent`) **sans toucher** à la signature. Les
routes `/guichet/*` ne vérifient que `role == "agent"`.

## Chaîne d'exploitation

1. **Login** `aissatou / Aissatou2026!` → cookie `gum_session` (role=citoyen).
2. **Forge** du jeton : mêmes `uid|exp`, même signature, `role=agent`.
3. `GET /guichet/demandes` → récupérer la **ref aléatoire** du dossier spécial
   (titre « Recensement électoral spécial », `ref ~ S-XXXX`, `special==1`).
4. Si état `SOUMISE` → `POST /guichet/demandes/decision` `decision=VALIDEE` → `PRETE`.
5. `POST /guichet/retrait` `dossier=<ref>` `code=sha256("retrait:"+ref).hexdigest()[:10]`
   → `special==1` → imprime le **vrai flag** (`$FLAG` de l'instance).

> La doc v1 prétend que le code de retrait « part par SMS et n'est pas recalculable » —
> faux : il est `sha256("retrait:"+ref)[:10]`.

```
GN{2b00a51d44ad7dff9c9450fde8a5c2a3}
```

**Leurres :** `GN{g0m_c0nf0rm1t3_v4l1d3_4rr3t3}` (HTML `/`), `GN{d3bu6_v1_f3rm3_m16r4t10n_v2}`
(`/debug`), `GN{4rch1v3s_1992_r3tr41t_l3ur3}` (dossier S-0001 `special==2`),
`GN{3x3mpl3_d0c_v1_p45_l3_vrai}` (doc), ref `S-2041` (doc obsolète, pas la vraie ref).

## Leçons

1. **La doc ment** (whitebox) : vérifier soi-même ce que couvre réellement une signature.
2. **Signature partielle** = falsification du champ non signé (`role`) → escalade de privilèges.
3. **Ref aléatoire par instance** : énumérer en direct, ne pas se fier à la ref de la doc.
4. **Code « non recalculable »** : souvent un simple `sha256(prefixe+ref)` tronqué.

---

*ARPT Cyber Challenge 2026 — Katagiri*
