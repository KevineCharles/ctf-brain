# Fantôme dans le PE

- **Catégorie :** Reverse
- **Points :** (Medium)
- **Difficulté :** ⭐⭐
- **Flag :** `GN{3l107_4nd3rs0n_1s_gh0s7}`

## Énoncé

Binaire Windows `ghost.exe` (PE32+). « Le fantôme ne laisse jamais de traces… »

## Analyse : ressource embarquée dans le PE

Le binaire importe `FindResourceA` / `LoadResource` → il **charge une ressource embarquée**
(section `.rsrc`). On extrait cette ressource : une **image JPEG**.

```
$ file embedded.jpg
JPEG ... Exif ... description="Le fantome ne laisse jamais de traces..." 480x360
```

Le flag est caché dans/avec l'image extraite (métadonnées EXIF / contenu stéganographié).
L'indice EXIF et le thème « Elliot Anderson » (Mr. Robot) confirment la piste.

## Résolution

1. Parcourir les ressources du PE (`.rsrc`) et **dumper** la ressource bitmap/JPEG
   (via `FindResourceA`/`LoadResource`, ou extraction directe de `.rsrc`).
2. Analyser l'image extraite (EXIF, octets de fin, LSB) → flag.

```
GN{3l107_4nd3rs0n_1s_gh0s7}
```

## Leçons

1. **`FindResourceA`/`LoadResource`** = indice fort : la donnée utile est dans `.rsrc`.
2. Toujours extraire et **analyser la ressource** (EXIF, trailing data, stégano) plutôt que de chercher le flag en clair dans le code.

---

*ARPT Cyber Challenge 2026 — Katagiri*
