# Le SMSC bavard

- **Catégorie :** Misc
- **Points :** (Medium)
- **Difficulté :** ⭐⭐
- **Flag :** `GN{5yl1S3c_t34m_4rpt_f1r5t}`

## Énoncé

Un dump de centre de messages (`smsc_dump.log`) contient des **PDU SMS** bruts
(`id=.. dst=.. pdu=<hex>`). Il faut décoder les messages pour retrouver le flag.

## Résolution : décodage PDU GSM-7 + réassemblage multipart

Les PDU utilisent l'alphabet **GSM 7 bits** (packed). Certains messages sont **concaténés**
(UDH, même `ref`, plusieurs `part`). On déballe les septets, on applique la table GSM-7
(+ extension), et on **réassemble les parties dans l'ordre**.

```python
# dé-pack 7 bits -> septets, table GSM7, gestion de l'escape 0x1b (extension),
# puis concaténation des parts d'un même ref (UDH)
```

Messages décodés :

```
"Rappel : l'ancien code GN{4nc13n_c0d3_r3v0qu3} est refuse par le tableau des scores..."   <- LEURRE
"Nouveau code d'equipe : GN{5yl1S3c_t34m_4rp" + "t34m_4rpt_f1r5t}"                           <- VRAI (multipart)
"...SMS de service diffuse sur le port 0x0B84 (application de gestion)."
```

Le vrai flag est le **nouveau code d'équipe**, diffusé en **SMS multipart** sur le port
`0x0B84`, reconstitué en concaténant les deux parts :

```
GN{5yl1S3c_t34m_4rpt_f1r5t}
```

**Leurre :** `GN{4nc13n_c0d3_r3v0qu3}` (« ancien code révoqué, refusé par le scoreboard »).

## Leçons

1. **PDU SMS = GSM-7 packed** : déballer les septets avant d'appliquer la table de caractères.
2. **SMS concaténés (UDH)** : réassembler les `part` d'un même `ref` — le flag est à cheval sur deux parts.
3. Distinguer le message « ancien code révoqué » (leurre) du « nouveau code d'équipe » (vrai).

---

*ARPT Cyber Challenge 2026 — Katagiri*
