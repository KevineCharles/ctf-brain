# La photo de Nzérékoré

- Catégorie : osint
- Points : 250
- Date : 2026-12-04 UTC

## Énoncé court

À partir de `challenge.txt`, il faut identifier la localité à partir des indices de la photo et convertir les coordonnées GPS DMS en degrés décimaux pour construire le flag.

## Chaîne complète

1. Les indices textuels (« Guinée forestière », l'enseigne « Préfec... » et la pancarte « Nzérékoré 2 km ») localisent le lieu à Nzérékoré, préfecture de Nzérékoré.
2. Les coordonnées sont converties : `7 deg 45' 14.40" N` donne `7.7540N`, et `8 deg 49' 30.00" W` donne `8.8250W`.
3. Le nom sans accents `nzerekore` est normalisé en leetspeak (`e` -> `3`, `o` -> `0`) : `nz3r3k0r3`. Assemblé avec les coordonnées, il donne le flag.

## Commandes et sorties réelles

```bash
python3 -c 'lat = 7 + 45 / 60 + 14.40 / 3600; lon = 8 + 49 / 60 + 30.00 / 3600; city = "nzerekore"; leet = city.translate(str.maketrans({"e": "3", "o": "0"})); print("latitude={:.4f}N".format(lat)); print("longitude={:.4f}W".format(lon)); print("ville_normalisee=" + city); print("nom_leetspeak=" + leet); print("flag=GN{{{}_{}n_{}w}}".format(leet, format(lat, ".4f"), format(lon, ".4f")))'
latitude=7.7540N
longitude=8.8250W
ville_normalisee=nzerekore
nom_leetspeak=nz3r3k0r3
flag=GN{nz3r3k0r3_7.7540n_8.8250w}
```

## Script complet

```python
#!/usr/bin/env python3

latitude = 7 + 45 / 60 + 14.40 / 3600
longitude = 8 + 49 / 60 + 30.00 / 3600
ville = "nzerekore"
ville_leetspeak = ville.translate(str.maketrans({"e": "3", "o": "0"}))

print(f"latitude={latitude:.4f}N")
print(f"longitude={longitude:.4f}W")
print(f"ville_normalisee={ville}")
print(f"nom_leetspeak={ville_leetspeak}")
print(f"flag=GN{{{ville_leetspeak}_{latitude:.4f}n_{longitude:.4f}w}}")
```

## Tentatives ratées

Le premier essai avec le nom simplement désaccentué (`nzerekore`) a été refusé. Le format attendu applique aussi le leetspeak au nom de la ville : `e` devient `3` et `o` devient `0`.


## Leçon

Pour un indice GPS en DMS, calculer `degrés + minutes / 60 + secondes / 3600`, conserver l'orientation dans le format du flag, puis normaliser séparément le nom de la ville avant d'appliquer le leetspeak demandé.

## Flag

```
GN{nz3r3k0r3_7.7540n_8.8250w}
```

---

Katagiri
