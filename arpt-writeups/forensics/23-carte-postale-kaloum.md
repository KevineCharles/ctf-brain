# La carte postale de Kaloum

- **Catégorie** : Forensics
- **Points** : 100
- **Fichier** : `/home/Katagiri/arpt-ctf-challenge/23/kaloum.png`

## L'énoncé

Une photo de coucher de soleil sur Kaloum (Conakry), présentée comme "pas si innocente". Je devais chercher de la stéganographie ou des métadonnées cachées pour extraire le flag.

## Ce que j'ai fait

### 1. Identification du fichier

```
$ file kaloum.png
kaloum.png: PNG image data, 128 x 128, 8-bit/color RGB, non-interlaced
```

Image étonnamment petite (128x128, 43 Ko) pour une "photo de coucher de soleil" — indice qu'il s'agit probablement d'une image préparée pour porter une stéganographie plutôt qu'une vraie photo.

### 2. Métadonnées (exiftool) — rien d'exploitable

```
$ exiftool kaloum.png
File Type                       : PNG
Bit Depth                       : 8
Color Type                      : RGB
Compression                     : Deflate/Inflate
Filter                          : Adaptive
Interlace                       : Noninterlaced
Image Size                      : 128x128
```

Aucun champ EXIF/texte custom contenant le flag — métadonnées PNG standards uniquement.

### 3. binwalk — pas de fichier embarqué

```
$ binwalk kaloum.png
DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             PNG image, 128 x 128, 8-bit/color RGB, non-interlaced
41            0x29            Zlib compressed data, default compression
```

Rien d'anormal après le flux PNG (pas de fichier concaténé en fin de fichier).

### 4. steghide — non applicable au format PNG

```
$ steghide info kaloum.png
steghide: the file format of the file "kaloum.png" is not supported.
```

steghide ne gère pas le PNG, donc je l'ai écarté ; l'indice "LSB" pointait de toute façon vers les bits de poids faible des pixels.

### 5. zsteg — extraction LSB réussie

```
$ zsteg kaloum.png
b1,r,lsb,xy         .. text: "GN{k4l0um_lsb_st3g0_1s_fun}n}"
```

Le canal LSB du rouge, parcouru en ordre xy, contient directement le flag en clair. Les caractères "n}" après l'accolade fermante sont juste du bruit de fin de flux : zsteg continue de lire les bits restants après le message.


## Flag

```
GN{k4l0um_lsb_st3g0_1s_fun}
```

## Ce que j'en retiens

- Sur un PNG suspect, je lance `zsteg` en premier : il teste toutes les combinaisons (bit-plane, canal, ordre de balayage, LSB/MSB) et sort directement le texte lisible, plus vite qu'un script LSB maison.
- `steghide` ne gère pas le PNG, donc je ne perds plus de temps avec sur ce format ; je préfère `zsteg`, `stegsolve` ou une analyse LSB manuelle en Python/PIL.
- Une image annoncée comme une photo mais réduite à 128x128 m'a tout de suite mis la puce à l'oreille : elle semblait préparée pour porter un payload.

---
*Write-up par Katagiri*
