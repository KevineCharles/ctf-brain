# Corpus CTFtime complet — 39 226 write-ups (2012 → 2026)

Archive locale de **tous** les write-ups de CTFtime.org, pour assimilation et recherche
à la demande pendant les épreuves (ARPT et autres). Aucune republication : usage personnel
en lecture seule.

## Structure

```
~/ctf/ctftime-corpus/
├── index_full.json     # catalogue : 39226 entrées {id,event,task,tags,team,page}
├── tag_index.json      # index par catégorie {web:[{id,event,task,tags}], crypto:[...], ...}
├── bodies/<id>.txt     # corps texte de chaque write-up (téléchargement continu/résumable)
├── bulk_dl.py          # téléchargeur reprenable (skip existing, ~1 req/1.2s)
└── dl.log / bulk_dl.out
```

## État / reprise

- Index complet : **39 226 entrées**, **1 430 events**.
- Corps : téléchargés en continu par `bulk_dl.py` (lancement `setsid nohup python3 bulk_dl.py`). Reprend automatiquement (skip des fichiers déjà présents). Suivre avec `tail -f dl.log` ; compter avec `ls bodies | wc -l`.
- Répartition catégories (tag_index) : web 2 834 · pwn 2 224 · crypto 2 189 · forensics 1 461 · reverse 1 346 · misc 1 129 · osint 484 · stego 437 · network 328 · hardware 79 · blockchain 75 · mobile 31.

## Recettes de recherche (pendant un défi)

Repérer le tag → chercher les write-ups de la catégorie → grep un mot-clé technique.

```
# 1) Combien/téléchargés par catégorie
python3 -c "import json;d=json.load(open('index_full.json'));print(len(d))"

# 2) Lister les tasks d'une catégorie (ex. crypto) et leur event
python3 -c "import json;c=json.load(open('tag_index.json'));[print(x['id'],x['event'],'-',x['task']) for x in c['crypto']]"

# 3) Grep plein-texte sur tout le corpus (une fois les corps téléchargés)
grep -rilE 'coppersmith|small_roots' bodies/ | head
grep -rilE 'ECDSA.*nonce|nonce.*reuse' bodies/ | head
grep -rilE 'seccomp|ret2win|tcache' bodies/ | head
grep -rilE 'zsteg|steghide|stegsnow' bodies/ | head
grep -rilE 'SSTI|jinja2|prototype pollution' bodies/ | head

# 4) Chercher par event précis
python3 -c "import json;d=json.load(open('index_full.json'));[print(x['id'],x['task']) for x in d if 'Nullcon' in x['event']]"

# 5) Ouvrir un write-up par id
less bodies/<id>.txt
```

Astuce : combiner tag_index (filtre catégorie) + grep sur `bodies/` (filtre technique) pour
retrouver les patterns exacts. Ne jamais copier un flag : les valeurs sont propres à l'instance.
