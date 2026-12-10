# Les partitions de Kora

- Catégorie : misc
- Points : 150

## L'énoncé

`kora-git.bundle` contient l'historique complet d'un dépôt Flask ; un secret a été « supprimé » dans un commit ultérieur.

## Ce que j'ai fait

1. Cloner le bundle, lister `git log --all --oneline` : un commit « Security: remove hardcoded secret from config » retire une ligne.
2. `git log --all -p` montre le diff et la ligne supprimée, flag en clair.

## Ce que j'ai tapé

```bash
git clone kora-git.bundle kora-repo
cd kora-repo
git log --all --oneline
8f89706 Add Flask app skeleton
9b61418 Security: remove hardcoded secret from config
09e14fc Initial commit — setup configuration

git log --all -p | grep "GN{"
-SECRET_KEY   = "GN{k0r4_g1t_h1st0ry_s3cr3t_l34k}"
```

## Le script

```bash
#!/usr/bin/env bash
set -e
BUNDLE="$1"
WORKDIR=$(mktemp -d)
git clone "$BUNDLE" "$WORKDIR/kora-repo"
cd "$WORKDIR/kora-repo"
git log --all -p | grep -oE 'GN\{[^}]*\}' | sort -u
```

## Fausses pistes

Aucune.

## Ce que j'en retiens

Un secret supprimé par un nouveau commit reste dans l'historique Git tant qu'il n'y a pas eu de réécriture : vérifier `git log --all -p` en premier.


## Flag

```
GN{k0r4_g1t_h1st0ry_s3cr3t_l34k}
```

---

Katagiri
