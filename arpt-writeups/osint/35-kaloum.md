# Kaloum

- Catégorie : osint
- Points : 100

## L'énoncé

Photo `reportage_conakry.jpg` envoyée par un maître-chanteur : retrouver l'établissement et la rue exacts, format `GN{etablissement_rue}`.

## Ce que j'ai fait

1. J'ai fait une recherche d'image inversée sur `reportage_conakry.jpg`.
2. Je suis tombé sur la même image : c'était le rooftop « La Croisière », à Dixinn Port.
3. Je suis allé sur Google Maps, j'ai retrouvé la capture dans les photos du lieu, et l'adresse affichée était Avenue Henriette Conté.

## Fausses pistes

- Le GPS EXIF tombe à Dixinn Centre 2, mais aucun établissement ne correspondait vraiment : c'était un leurre.
- `GN{la_croisiere_corniche_nord}` : « Corniche Nord » est une adresse marketing, pas un nom de rue.
- `GN{noom_hotel_avenue_de_la_republique}` et `GN{hotel_kaloum_avenue_de_la_republique}` : mauvais établissements (piège des parasols rouges similaires).

## Ce que j'en retiens

La recherche d'image inversée a été plus efficace que l'EXIF ici : la photo existait déjà en ligne. Google Maps et les photos du lieu ont confirmé le rooftop et donné la rue.


## Flag

```
GN{la_croisiere_avenue_henriette_conte}
```

---

Katagiri
