# Guide corpus CTFtime — 39 226 write-ups (2012 → 2026)

Archive locale **complète** de CTFtime.org pour consultation/grep à la demande (usage personnel,
aucune republication). Emplacement : `~/ctf/ctftime-corpus/` (voir son `README.md`).

## Ce qui est disponible

- `index_full.json` : catalogue des **39 226 write-ups**, **1 430 events**. Champs `{id,event,task,tags,team,page}`.
- `tag_index.json` : index par catégorie normalisée :
  - web **2 834** · pwn **2 224** · crypto **2 189** · forensics **1 461** · reverse **1 346** · misc **1 129** · osint **484** · stego **437** · network **328** · hardware **79** · blockchain **75** · mobile **31**.
- `bodies/<id>.txt` : corps texte de chaque write-up, téléchargé en continu par `bulk_dl.py`
  (reprenable, skip existing, ~1 req/1.2 s). Suivre : `tail -f ~/ctf/ctftime-corpus/dl.log`.

## Répartition chronologique (année dans le nom d'event)

2012:174 · 2013:700 · 2014:412 · 2015:911 · 2016:2797 · 2017:2606 · 2018:3940 · 2019:3840 ·
2020:5466 · 2021:4750 · 2022:2402 · 2023:1892 · 2024:1176 · 2025:594 · 2026:472 · (sans année) :7094.

## Comment s'en servir en épreuve

1. **Identifier le tag** du défi (web, crypto, pwn, reverse…).
2. Filtrer la catégorie : `python3 -c "import json;c=json.load(open('~/ctf/ctftime-corpus/tag_index.json'));[print(x['id'],x['event'],'-',x['task']) for x in c['crypto']]"`.
3. **Grep la technique** sur tout le corpus : `grep -rilE '<motif>' ~/ctf/ctftime-corpus/bodies/`.
4. Ouvrir : `less ~/ctf/ctftime-corpus/bodies/<id>.txt`.
5. Pour un event connu : filtrer `index_full.json` sur le nom d'event.

Motifs de grep utiles par catégorie : voir `~/ctf/ctftime-corpus/README.md` (coppersmith, ECDSA nonce,
seccomp/ret2win/tcache, zsteg/steghide/stegsnow, SSTI/jinja2/prototype pollution…).

## Événements les mieux couverts (top volumes)

Nullcon Goa HackIM 2026 (117), RIFFHACK Black Market Break-In (36), CTF@CIT 2026 (32), KubSTU CTF (29),
L3akCTF 2026 (28), NahamCon CTF 2025 (27), LYKNCTF (26), HASBLCTF26 (25), SamaraCTF 2026 (23),
OmniCTF 2026 Quals (21), BroncoCTF 2026 (20), PINK+ CTF 2026 (17), TRX CTF 2026 (16), UIUCTF 2026 (14),
Anti-Slop CTF 2026 (14), SekaiCTF 2026 (11), LakeCTF Quals 25-26 (11).

## Rappel

Le corpus est un **gisement de patterns**, pas une source de flags. Dériver chaque réponse de
l'instance live ; ne jamais copier un flag d'un write-up.
