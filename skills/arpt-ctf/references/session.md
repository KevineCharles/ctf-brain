# État de session — ARPT Cyber Challenge

## Plateforme

- Site : `https://ctf.arpt.gov.gn/`
- CTFd avec thème custom `guinea-ctf`, mode équipes.
- Pages utiles : `/challenges`, `/scoreboard`, `/api/v1/challenges`, `/api/v1/challenges/<id>`, `/rules`.
- Organisateur : ARPT Guinée, partenaire technique SyliSec.
- Account : `Katagiri`. Identifiants dans `/home/kevine/ctf/.arpt_creds.json` (mode 600) — ne jamais les afficher ni les stocker ailleurs. Aucun secret dans ce fichier.
- Défi 40 (OSINT « Le Document de Sangarédi », 100 pts) : résolu avec `GN{mamadou_baa_kbx_kamsar}` — piège volontaire : `Bah` dans les métadonnées `/Author`, `Baa` sur la signature OCR de la page de garde.
- Qualifications : ouverture 2026-11-30 00:00 UTC (`start=1795996800`), clôture 2026-12-09 23:59 UTC (`end=1796860740`).
- Avant ouverture, `/challenges` et `/api/v1/challenges` répondent 403 « n'a pas encore commencé ».

## Planning / rappel opérationnel

- Vague 3 prévue le **2026-12-06**.
- Une fois la vague 3 terminée : compléter les write-ups, régénérer le PDF consolidé (`/home/kevine/ARPT-writeups-Katagiri.pdf`), puis mettre à jour aussi sur Git (dépôt write-ups) selon la demande de Kevin.

## Leçons vague 2 (à appliquer impérativement)

- Problème : des sous-agents ont trouvé des flags mais ne les ont pas soumis -> seulement 2 first bloods.
- Règle : dès qu'un flag est obtenu/validé localement, le soumettre immédiatement (`CTF_URL/CTF_USER/CTF_PASS python3 ~/ctf/ctfd_client.py submit <id> '<flag>'`) avant toute rédaction de rapport/write-up.
- Les sous-agents doivent avoir l'instruction explicite de soumettre eux-mêmes; ne jamais attendre Kevin ni un retour conversationnel pour la soumission.
- Après soumission, consigner le résultat (correct/incorrect/already solved/points/first blood si visible) puis seulement ensuite produire le write-up.

## Règlement

Texte intégral (18 articles + code de conduite) : `references/reglement.md`. Points qui changent la manœuvre :

- Équipes de 2 maximum, un seul compte et une seule équipe par personne.
- Composition de l'équipe figée dès la première soumission de flag valide.
- Hints payants, déduction définitive.
- Points 10 à 500 par défi. En cas d'égalité, celui qui a soumis son dernier flag valide en premier est devant.
- Scripts personnels, outils et modèles d'IA sur son propre ordinateur autorisés.
- Interdits : aide humaine extérieure, partage de flags ou solutions entre équipes, publication de solutions pendant la compétition, comptes multiples, brute-force de soumissions, attaque de la plateforme ou d'autres équipes, DoS.
- Flags : ne pas publier avant autorisation du comité.

## Outils locaux

- Client CTFd réutilisable : `~/ctf/ctfd_client.py` — commandes `list`, `show <id>`, `dl <id> --dir <dir>`, `watch`, `submit`.
  - Identifiants passés par variables d'environnement `CTF_URL`, `CTF_USER`, `CTF_PASS`.
  - Utiliser `submit <id> <flag>` directement dès qu'un flag est trouvé (Kevin n'est pas toujours devant l'écran, la vitesse compte pour les first bloods). Annoncer le flag et le résultat de la soumission juste après coup dans la conversation.
- Watcher d'ouverture : `~/ctf/arpt_watch.py` — attend T-0 puis log chaque nouveau challenge dans `/tmp/opencode/arpt_watch.log` (ID, catégorie, nom, points, fichiers, connection_info). Pas de soumission.
- Write-ups HackerLab Benin clonés : `/tmp/opencode/hackerlab-benin-wu/` (37 fichiers `.md`).
- Corpus HTB momenbasel intégral : `/tmp/opencode/momenbasel-corpus/pages/` (1319 pages nettoyées) + index/patterns dans `references/momenbasel-full-corpus.md`.
- Corpus CyLab Academy : `/tmp/opencode/cylab-academy-writeups/` (521 write-ups) + index/patterns dans `references/cylab-academy-writeups.md`.
- Complément `ljagiello/ctf-skills` (MIT) : patterns distillés dans `references/ctf-skills-additions.md`, clone source `/tmp/opencode/ctf-skills/` (temporaire, non persistant).
- Vague d'assimilation déc. 2026 : **+442 write-ups** distillés dans `references/new-wave/` (4 fichiers : `ecowas-2026-fr-blogs.md` priorité Afrique de l'Ouest, `wave-a-romA-umair.md`, `wave-b-dhruv-n4p1x-cristhian.md`, `wave-c-hax1ng-qwb.md`). Clones sources dans `/tmp/opencode/assim/` (temporaire) : Roma476, umair-aziz025, DHRUV-MULANI (kpmg + zero-trace), hax1ng (r3ctf + thryve), N4P1x, cristhian-bot0, qwb2026s10 (强网杯, sparse).
- **Corpus CTFtime COMPLET** : `~/ctf/ctftime-corpus/` — **39 226 write-ups** (2012→2026, 1 430 events). `index_full.json` (catalogue), `tag_index.json` (par catégorie : web 2834, pwn 2224, crypto 2189, forensics 1461, reverse 1346, misc 1129, osint 484, stego 437…), `bodies/<id>.txt` (corps en téléchargement continu par `bulk_dl.py`, `setsid nohup`, reprenable, skip existing ; suivre `tail -f ~/ctf/ctftime-corpus/dl.log`). Guide + recettes grep : `references/new-wave/ctftime-corpus-guide.md`. Total corpus indexé cumulé ≈ **42 100 write-ups**.
- Live `noted` (`http://chatelaine.cylabacademy.net:40015/`) : instance injoignable depuis le 27/11 soir (`Connection refused`, proxy `http://40015.chatelaine.cylabacademy.net` = `502`) ; surface + plan d'exploit notés dans `references/playbook.md`.
- Write-up EcowasCTF 2026 : `https://medium.com/@franckbello0/ecowasctf-2026-write-up-defi-du-04-04-2026-e1ad5fe7d9ec`
- Librairies Python vérifiées : `Crypto` (pycryptodome), `pymodbus`, `jwt`, `pyscca`, `PIL`, `requests`, `sympy`.
- À installer si besoin : `pdf417decoder`, `regipy`, `cloudscraper`, `pwntools`.
- Binaires présents : `stegsnow`, `openssl`, `zbarimg`, `tshark`, `ffuf`, `sqlmap`, `john`, `hashcat`, `impacket-getTGT`.

## Write-ups

- Dépôt GitHub **privé** : `KevineCharles/arpt-cyber-challenge-2026-writeups` — `https://github.com/KevineCharles/arpt-cyber-challenge-2026-writeups`
- Clone local : `~/ctf/arpt-writeups/`
- `gh` authentifié sur le compte `KevineCharles` (scopes repo, workflow).
- Un mini-agent par challenge résolu produit le write-up et le pousse dans ce dépôt, en suivant `references/writeup-template.md` (format imposé + prompt du mini-agent).
- Ne jamais rendre le dépôt public avant la clôture des qualifications (art. 14 du règlement).

## Déroulé à l'ouverture

0. Soumettre tout de suite le flag de bienvenue `GN{je_respecte_le_fair_play}` (présent en clair dans `/rules`) en priorité absolue dès l'ouverture.
1. `CTF_URL=... CTF_USER=... CTF_PASS=... python3 ~/ctf/ctfd_client.py list --all` (ne pas regarder les compteurs pour le tri, juste récupérer la liste).
2. `show <id>` pour les énoncés, `dl <id> --dir /tmp/opencode/arpt/<id>` pour les fichiers.
3. Résoudre en continu, catégorie par catégorie, en appliquant `playbook.md`.
4. Soumettre les flags directement au fur et à mesure. Vérifier le classement / first blood seulement à la fin.
