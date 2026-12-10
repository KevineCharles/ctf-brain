# Le Site Fantôme

- Catégorie : osint
- Points : 150

## L'énoncé

Copie d'une ancienne version du site ARPT (`arpt-gn-officiel.com`) : retrouver le numéro de contact officiel et l'émission de l'actualité floutée. Format `GN{numero-nom-de-l-emission}`.

## Ce que j'ai fait

1. La capture `faux_site_arpt.png` montre le numéro du fraudeur flouté et le 3e titre « RÉCENTS » entièrement flouté.
2. L'archive Wayback `archive_20141113.html` contient la même liste d'actualités : le 3e item est « Débat - 1H pour convaincre à la RTG ».
3. `contact_widget_zoom.png` donne le numéro officiel net : `657 66 66 31` → `657666631` ; assembler avec `1h-pour-convaincre`.

## Ce que j'ai tapé

```bash
python3 - <<'EOF'
import re
html = open('archive_20141113.html', encoding='utf-8', errors='ignore').read()
for it in re.findall(r'<h3>.*?</h3>', html, re.S):
    print(it)
EOF
<h3>... Débat - 1H pour convaincre à la RTG ...</h3>

```

## Le script

```python
numero_officiel = "657666631"            # lu sur contact_widget_zoom.png
emission_floutee = "1h-pour-convaincre"  # 3e item "récents" de archive_20141113.html

flag = f"GN{{{numero_officiel}-{emission_floutee}}}"
print(flag)
```

## Fausses pistes

Aucune : le premier flag était le bon.

## Ce que j'en retiens

Quand un faux site copie un ancien site officiel, chercher le snapshot Wayback de la même époque : il révèle les informations modifiées ou floutées, item par item.


## Flag

```
GN{657666631-1h-pour-convaincre}
```

---

Katagiri
