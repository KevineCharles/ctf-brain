# L'Email du Haut-Commissaire

- Catégorie : osint
- Points : 100

## L'énoncé

Fraude au virement (BEC) : `urgent_virement.eml` avec ses en-têtes et `justificatif.jpg`, une facture photographiée.

## Ce que j'ai fait

1. Le `From:` est usurpé ; `Return-Path` et `Sender` donnent l'expéditeur réel, et `dkim/spf/dmarc=fail` confirment le spoofing.
2. Sur `justificatif.jpg`, le logo « Café Joy » du gobelet recoupe le préfixe de l'adresse Gmail réelle (redactée) ; le panneau flouté « `...EJA — Allen Av.` » donne Ikeja (Lagos).
3. Flag au format `GN{prenom_nom_district_etablissement}`.

## Ce que j'ai tapé

```bash
grep -Ei '^(From|Return-Path|Sender|Authentication-Results):' urgent_virement.eml
From: "Mamadi Touré - Haut-Commissariat aux Grands Travaux" <redacted>
Return-Path: <redacted>
Sender: "Kofi Asante" <redacted>
Authentication-Results: ...; dkim=fail; spf=fail; dmarc=fail
```

Sur `justificatif.jpg`, le gobelet « Café Joy » et le panneau « ...EJA — Allen Av. » pointent vers Ikeja, Allen Avenue, Lagos.

## Le script

```python
import email

with open("urgent_virement.eml", "rb") as f:
    msg = email.message_from_binary_file(f)

print(f"From (affiché, usurpé)  : {msg.get('From', '')}")
print(f"Return-Path (réel)      : {msg.get('Return-Path', '')}")
print(f"Sender (réel)           : {msg.get('Sender', '')}")
print(f"Authentication-Results  : {msg.get('Authentication-Results', '')}")

# Identité réelle : Kofi Asante <redacted> ; gobelet : "Café Joy" ; district : Ikeja (Lagos)
print("Flag : GN{kofi_asante_ikeja_cafejoy}")
```

## Fausses pistes

Aucune.

## Ce que j'en retiens

Pour ce scénario BEC, j'ai vérifié `Return-Path`, `Sender` et `Authentication-Results` plutôt que le `From:` ; sur l'image, les détails apparemment décoratifs (logo, panneau flouté) étaient les vrais indices.


## Flag

```
GN{kofi_asante_ikeja_cafejoy}
```

---

Katagiri
