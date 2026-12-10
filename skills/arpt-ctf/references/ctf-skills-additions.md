# Apport `ctf-skills` — patterns complémentaires (28/11/2026)

Source : `github.com/ljagiello/ctf-skills` (MIT, © 2026 Lukasz Jagiello), patterns reformulés à partir de ses fiches Web/Pwn/Crypto/Reverse/Forensics/Misc/OSINT/IA. Complète `playbook.md` (2499 write-ups indexés), ne le remplace pas. Aucun flag, mot de passe, token ni secret n'est conservé. Pas de recherche d'aide humaine externe : ne s'utilise que sur les corpus locaux et l'instance live, conformément au règlement ARPT.

## Pwn

- Canary sur serveur `fork()` : bruteforce octet par octet, un mauvais octet ne tue que l'enfant ; ou écraser seulement le `\x00` du canary puis leak via `puts`.
- `strncmp(attendu, fourni, n)` avec `n` contrôlé : `n=0` → comparateur toujours vrai, MAC/token accepté.
- Borne sur l'index mais pas sur `index * stride` (`if (v <= 0xfc) write(&a[12*v], 12)`) → OOB ; garde `<= N` signée → index négatif vers GOT.
- PIE sans leak : deux fonctions dans la même page 4 Ko → overwrite du seul octet de poids faible du pointeur.
- `ret2dlresolve` : forger `Elf64_Sym` + `Elf64_Rela` pour résoudre `system` sans leak libc ; sous Full RELRO, patcher `.rela.plt`/`.dynsym` quand l'adresse GOT contient un bad byte.
- SROP quand l'entrée doit rester UTF-8 valide ou les gadgets ont des octets > `0x7f` : un cadre `sigreturn` pose tous les registres avec 2 gadgets.
- Seccomp : alias x32 `0x40000000 | nr`, syscall `openat2` (437), opcode BPF `0x1d` (JEQ sur registre X) mal désassemblé par `seccomp-tools` → filtre moins strict qu'affiché.
- FSOP/_IO_FILE sous PIE + Full RELRO : fake chunk dans stdout (octet `0x7f`), bypass vtable glibc ≥ 2.24 par `valid_vtable-0x18` → `system` ; null byte sur `_IO_buf_base` pour rediriger stdin dans la FILE.
- Après AAW kernel : écrire `modprobe_path` puis exécuter un binaire de format inconnu, ou `core_pattern` en pipe `|...` puis crasher un process.
- Races kernel : `userfaultfd` bloque le noyau sur un page fault le temps de modifier l'état ; allonger la fenêtre avec `MADV_DONTNEED` + `mprotect`, cross-cache par alloc sur CPU0 / free sur CPU1.
- Sandbox : FIFO `mkfifo` (`st_size=0` court-circuite le contrôle de taille mais la lecture reste arbitrary) ; échec silencieux de `process_vm_readv` sur page `PROT_READ` → `realpath()` non appelé, validation de chemin contournée.

## Reverse

- Avant d'inverser : distinguer `transform(flag) == cible` (inverser) de `transform(cible) == flag` (appliquer) ; BP sur le **dernier** `strcmp` et dumper RDI/RSI.
- JNI : ne pas décompiler le `.so` natif — `dlopen` sur l'hôte et appeler directement `Java_<pkg>_<Classe>_<methode>`, ou charger la lib depuis un projet Android au même nom de package.
- APK : clé AES = `SHA-256` du certificat de signature (`META-INF/CERT.RSA`), tronquée à 16 octets — tout est déjà dans l'APK.
- MBA : repérer `(x^y)+2*(x&y)` et variantes, simplifier via `msynth` (`Simplifier`/`Synthesizer`), puis vérification différentielle obligatoire sur N entrées aléatoires avant d'accepter.
- Oracles byte-par-byte sans comprendre l'algo : LD_PRELOAD sur `time()` (PRNG figé), LD_PRELOAD `memcmp` renvoyant le nombre d'octets égaux, Intel Pin `inscount0` (plus d'instructions = préfixe correct).
- VM/émulation : tracer `(opcode, pile)` au dispatch et comparer deux traces d'entrées quasi identiques au lieu de réécrire l'interpréteur ; rejouer avec snapshots Unicorn `context_save/context_restore` (10-100× plus rapide qu'un `Uc` neuf par candidat).

## Web

- Exfil CSS sans JS sous CSP stricte : police custom dont chaque glyphe a une largeur unique + container queries (`@container (min-width:…)`) qui déclenchent des requêtes background-image, caractère par caractère.
- CDN de framework déclaratif autorisé par la CSP (hyperscript `_=`, Alpine `x-data/x-init`, htmx `hx-get`) → exécution après sanitizer, sans inline script ni event handler.
- Oracle PBKDF2 `startsWith` : mismatch rapide, préfixe correct = KDF complet → timing mesurable, exfiltrable via `postMessage` depuis un popup.
- OAuth : confusion d'identité par canonisation de l'email (`+debug`, casse, alias) quand le compte est identifié par le texte de l'email.
- MongoDB : breakout de regex `a^/)||(...)&&(/a^` et oracle binaire `$where` via `charCodeAt`.
- Apache : `ErrorDocument 404 "%{file:/...}"` lit un fichier même quand le moteur PHP est désactivé.
- SSRF → CRLF via wget < 1.17.1 vers SMTP interne ; piège classique : le port doit être en fin d'URL (`:25/`).
- Next.js RSC : headers `Next-Action` / `text/x-component`, désérialisation Flight (CVE-2025-55182), exfil par `NEXT_REDIRECT` / `x-action-redirect`.
- URL navigateur : normalisation IDNA/NFKC (`ſ`, `K`, pleine largeur) pour contourner un filtre de domaine qui travaille sur une autre couche.

## Crypto

- Sponge custom : si `rate < state`, MITM sur l'état partiel (`2^48 → 2^24 + 2^24`) au lieu d'attaquer la fonction pleine.
- CBC sans longueur intégrée : forger le hash du premier bloc via l'IV puis tronquer les blocs finaux ; ou promouvoir `ct[:16]` en IV (`iv=ct[0:16], ct=ct[16:]`) pour supprimer un bloc de header (nonce strip).
- Distinguisher CBC par `UnicodeDecodeError` plutôt que par padding invalide (même oracle, autre erreur).
- Galois LFSR : retrouver longueur/tap/seed par autocorrélation et header connu, `tap = (state >> 1) XOR next`.
- RC4 : biais du 2ᵉ octet (`0x00` avec probabilité `1/128`) comme distinguisher statistique.
- Flux Fibonacci à seed contrôlable : `seed_offset` transforme le service en oracle de déchiffrement.
- OTP déterministe derrière load balancer : identifier le backend pour réutiliser le même keystream.
- XOR + rotations par puissances de 2 : isoler bits pairs/impairs, brute force sur 4 états.

## Forensics / stego

- JPEG : tables DQT non référencées (IDs 2, 3) = LSB caché invisible au rendu ; ratio F5 pour détecter F5.
- PNG : entrées PLTE non référencées ; GIF : palettes concaténées — canaux metadata de palette, pas les pixels.
- PDF : vérifier après `%%EOF`, séparateurs invisibles, URI échappée, plan de bits 5, QR vectoriel, `mutool` en complément de `pdftotext`.
- PCAP covert channels : 6 bits de flags TCP → alphabet base64, dernier octet du qname DNS, octet trailing DNS, seam Brotli.
- DNS serveur : ECS spoof (`dig +subnet=10.13.37.1/24`), NSEC walking, `IXFR=0`, round-robin A — avant de conclure à une impasse.
- HID souris/stylet : accumuler dx/dy, séparer les modes, filtrer les pen-lifts avant de renderer le dessin.

## OSINT / IA / jails

- Ne pas croire le numéro de port : faux banner → `nmap -sV` + `nc` pour identifier le vrai service.
- `.DS_Store` exposé → énumération des fichiers oubliés (panels, backups).
- LLM : token smuggling + context stuffing / lost-in-the-middle (les garde-fous lisent un autre contexte que le modèle).
- Modèles fournis : négation de poids, delta LoRA à visualiser/merge par rapport au base model.
- Jails Python : audit-hook = monitoring, pas sandbox — trampolines par mutation de closure, `__repr__`, signal.
- NFKC Python : distinguer folding au parse et `getattr` à l'exécution (identifiants vs runtime).
- Jeux/VM : cookie checkpoint = save-state, restaurer un cookie Flask signé pour brute-forcer sans reset de session.
- Oracle Levenshtein : longueur, comptage puis binary search sur la distance éditée.

## Templates réutilisables (dans le dépôt source, à adapter, jamais de secret embarqué)

- `ctf-pwn/scripts/fmtstr_payload_suite.py` — offset FSB via `FmtStr` + variantes leak/GOT/short/byte/split 64-bit.
- `ctf-pwn/scripts/ret2libc_two_stage.py` — leak `puts@GOT` → base libc → ret2 `system` avec variantes d'alignement.
- `ctf-pwn/scripts/seccomp_orw_generator.py` — shellcodes ORW (plain, fd réutilisé, x32, mmap).
- `ctf-pwn/scripts/shellcraft_asm.py` — `sh`/`cat`/`execve`/`dupsh` avec encodage anti-badchars.
- `ctf-pwn/scripts/srop_execve.py` — frames `SigreturnFrame` execve et variantes de registres.
- `ctf-web/scripts/async_fuzz.py` — fuzzer HTTP concurrent type Burp Intruder (`FUZZ`, transformations encode/hash/case/…).
