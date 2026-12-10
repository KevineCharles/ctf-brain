# La tontine de Kankan

- **Catégorie :** Web
- **Points :** 300
- **Difficulté :** ⭐⭐⭐
- **Flag :** `GN{0644cbc7ec5da18c6c37490898579f17}` *(per-instance)*

## Énoncé

Application Flask « Tontine de Kankan » (instance). Une tontine : les membres cotisent, et à
tour de rôle un membre perçoit le pot.

## Vulnérabilité : logique métier — composition de deux règles légitimes

- `POST /cotisation` en mode `deduite` (« cotisation sur part future », art.10) : **n'exige
  que** le statut vérifié. **Aucun débit** du solde, **aucun ajout** au pot — mais **insère
  une ligne** dans la table `cotisations`.
- `POST /tours/demander` → `est_eligible(uid)` compte **TOUTES** les lignes de `cotisations`
  (`COUNT >= 3` et `SUM(montant) >= 15000`), **sans distinguer** POT vs DÉDUITE (TODO
  explicite dans le code).

→ Un membre vérifié fabrique son **éligibilité gratuitement** avec 3 cotisations `deduite`
de 5000 GNF (= 15000) **sans jamais rien verser**, puis demande son tour → `/retrait`
imprime le flag.

## Chaîne d'exploitation

1. **Login** `binta / Binta2026!` (solde 12000 ≥ frais dossier 2000).
2. **Vérification** du statut (solde → 10000).
3. **3× `POST /cotisation`** `mode=deduite montant=5000` (COUNT=3, SUM=15000, rien débité).
4. `POST /tours/demander` → éligible.
5. `POST /retrait` → le trésorier imprime le **vrai flag** (`$FLAG` de l'instance).

```
GN{0644cbc7ec5da18c6c37490898579f17}
```

**Leurres :** `GN{t0nt1n3_c0nform3_r13n_v01r}` (HTML `/`),
`GN{r3cu_r3gl3m3nt_3x3mpl3_l3ur3}` (`/reglement`), `GN{j0urn4l_r3cu_p4ss3_l3ur3}`
(`/journal`). Le vrai flag n'apparaît que dans le reçu de `/retrait` après l'exploit.

## Leçons

1. **Logique métier** : deux règles chacune « correcte » deviennent exploitables **composées** (cotisation déduite non débitée + éligibilité qui compte tout).
2. Chercher les **TODO/commentaires** révélant une vérification incomplète (POT vs DÉDUITE).
3. Le flag business-logic est souvent dans la **réponse finale** (reçu/retrait), pas dans les pages statiques.

---

*ARPT Cyber Challenge 2026 — Katagiri*
