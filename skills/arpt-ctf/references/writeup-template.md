# Template write-up ARPT — format imposé

À utiliser par le mini-agent lancé après **chaque** challenge résolu. Un seul chemin de résolution, reproductible, sans secret. Rangement : `~/ctf/arpt-writeups/<categorie>/<id>-<slug>.md` dans le dépôt **privé** `Meliodas/arpt-cyber-challenge-2026-writeups`.

## Structure

```markdown
# <Titre du challenge>

- Catégorie : <web|crypto|forensics|pwn|reverse|osint|misc|ai-ml|...>
- Points : <valeur affichée par CTFd>
- Date : <YYYY-MM-DD UTC>

## Énoncé court

<1-2 phrases : ce que demande le défi et ce qui est fourni.>

## Chaîne complète

1. <Observation clé et action.>
2. <Pivot / primitive obtenue.>
3. <Dernière étape jusqu'au flag.>

## Commandes et sorties réelles

```bash
<commandes réellement exécutées, sorties tronquées si longues>
```

## Script complet

```python
<un seul script autonome : données fournies -> flag final>
```

## Tentatives ratées

<Uniquement si elles expliquent un pivot. Sinon : « aucune ».>

## Leçon

<Pattern réutilisable à reporter dans le playbook.>

## Flag

```
<valeur issue de l'instance live, jamais copiée d'un write-up>
```

---

Meliodas
```

## Règles de rédaction

- 1 à 3 étapes maximum ; un seul script complet du début à la fin, pas de fragments à recalculer soi-même.
- Commandes et sorties réelles de la session, pas de copie d'un write-up tiers.
- Aucun cookie, token, mot de passe, clé privée, IP interne ou identifiant de session — remplacer par `<redacted>`.
- Le flag est écrit en clair dans le write-up privé, mais jamais publié avant autorisation du comité (art. 14).
- Après écriture : `git add`, `git commit`, `git push` dans le dépôt privé, puis extraire la leçon vers `references/playbook.md`.

## Prompt du mini-agent

> Rédige le write-up du challenge CTFd <id> / <nom> en suivant `references/writeup-template.md`. Utilise uniquement les commandes, sorties et fichiers de la session en cours. Ne pas interrompre la résolution des autres challenges. Aucun secret ni identifiant. Écris dans `~/ctf/arpt-writeups/<categorie>/<id>-<slug>.md`, puis commit et push dans le dépôt privé. Termine par la leçon à ajouter au playbook et la signature `Meliodas`.
