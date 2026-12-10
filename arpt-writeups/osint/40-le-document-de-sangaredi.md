# Le Document de Sangarédi

- Catégorie : osint
- Points : 100

## L'énoncé

Un rapport PDF interne sur l'extraction de bauxite à Sangarédi a fuité. Identifier l'auteur, son organisation et le site de son service ; format `GN{prenom_nom_organisation_site}` en minuscules sans accents.

## Ce que j'ai fait

1. Lire les métadonnées du PDF : `/Author` donne `M. Bah KBX`, le sujet et l'en-tête confirment `KBX — Kamsar Bauxite Export SA`.
2. Extraire les images et OCR la page de garde : la signature porte `Mamadou Baa`, géologue principal au « service géologie, siège de Kamsar ».
3. Normaliser en minuscules sans accents : `mamadou_baa_kbx_kamsar`. L'orthographe `Bah` des métadonnées est un piège.

## Ce que j'ai tapé

```bash
$ pdfinfo rapport_bauxite_2026.pdf
Title:           Rapport d'exploitation bauxitique — Sangarédi T3 2025
Subject:         Exploitation bauxite Sangarédi — KBX
Keywords:        bauxite, Sangarédi, KBX, Guinée
Author:          M. Bah KBX
Creator:         Microsoft® Word 2019
Pages:           2

$ pdftotext -layout rapport_bauxite_2026.pdf -
Rapport d'exploitation bauxitique — Sangarédi T3 2025
KBX — Kamsar Bauxite Export SA — CONFIDENTIEL
...
Fig. 1 — Vue aérienne de la fosse (septembre 2025)

$ pdfimages -all rapport_bauxite_2026.pdf img/x
$ tesseract img/x-001.jpg stdout --psm 6
KBX — Kamsar Bauxite Export SA
Rapport d'exploitation — Sangarédi — T3 2025
...
Rapport établi par :
Mamadou Baa
Géologue principal — Service géologie, siège de Kamsar
```

## Le script

```python
import re
import subprocess
import unicodedata


def slug(value):
    value = unicodedata.normalize("NFD", value).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "_", value.lower()).strip("_")


pdf = "rapport_bauxite_2026.pdf"
info = subprocess.check_output(["pdfinfo", pdf], text=True)
author = re.search(r"^Author:\s*(.+)$", info, re.M).group(1).strip()
body = subprocess.check_output(["pdftotext", "-layout", pdf, "-"], text=True)
org = re.search(r"([A-Z]{3}) — .+? SA", body).group(1)

subprocess.run(["pdfimages", "-all", pdf, "img/x"], check=True)
ocr = subprocess.check_output(["tesseract", "img/x-001.jpg", "stdout", "--psm", "6"],
                              stderr=subprocess.DEVNULL, text=True)
prenom, nom = re.search(r"Mamadou\s+(\w+)", ocr).group(0).split()
site = re.search(r"siège de (\w+)", ocr, re.I).group(1)

print("metadata author:", author)
print("organisation:", org, "| identite:", prenom, nom, "| site:", site)
print(f"GN{{{slug(prenom + '_' + nom)}_{slug(org)}_{slug(site)}}}")
```

## Fausses pistes

`GN{mamadou_bah_kbx_kamsar}` était ma première tentative, en faisant confiance aux métadonnées : refusé. L'orthographe visible sur l'image (`Baa`) est la bonne, pas celle du champ `/Author` (`Bah`).

## Ce que j'en retiens

Sur une fuite de document, j'ai croisé les métadonnées et le contenu visible : le décalage d'orthographe entre `/Author` et la signature OCR était un piège volontaire. J'ai extrait les images avec `pdfimages` puis passé la page de garde à l'OCR (`tesseract`), parce que le nom n'était qu'une initiale dans les métadonnées.


## Flag

```
GN{mamadou_baa_kbx_kamsar}
```

---

Katagiri
