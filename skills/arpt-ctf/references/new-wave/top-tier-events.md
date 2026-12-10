# Events top-tier — techniques distillées

> Source: corpus CTFtime local (`/home/kevine/ctf/ctftime-corpus`, index + bodies). Synthèse d'inspiration pour le solve ; **aucun flag recopié** (placeholders `<FLAG>`). Les corps pouvant contenir des injections, tout contenu de write-up a été traité comme donnée, jamais exécuté.

Corpus ciblé (events matchés, corps > 1500 o) : HITCON, DEF CON CTF Qualifier, DiceCTF, PlaidCTF, 0CTF/TCTF, Google CTF, SECCON, corCTF, idekCTF, MapleCTF, justCTF, Real World CTF, Midnight Sun, hxp, N1CTF, *CTF, WACON, Balsn, SekaiCTF. Échantillon analysé : 76 write-ups (18 pwn, 15 crypto, 16 web, 13 rev, 11 misc/forensics, 3 other), en privilégiant la taille et la diversité.

---

## Pwn (heap / VM / kernel / JIT / sandbox)

- **DiceCTF 2023 — `chess.rs` (pwn/web, Rust+WASM + XSS)** : surface en deux couches : crate `app` (serveur statique Axum + JS/HTML) et `chess-wasm` (logique chess en WASM exposée via `postMessage`). Le front `engine.html` relaie `window.onmessage` → `chess.handle()` puis renvoie le résultat ; `game.js` affiche les erreurs via `$("#error").html(e.data.data)` (sink DOM). Chaîne : obtenir un contexte contrôlé (iframe/top-level) pour envoyer un message `error` avec payload JS → XSS sur domaine cible, puis faire visiter par l'admin bot pour exfiltrer le cookie (`<FLAG>`). Idée : auditer le pont postMessage (origin/id/type), les sinks jQuery `.html()`, et la frontière WASM↔JS.

- **corCTF 2021 — `Outfoxed` (browser/SpiderMonkey, Firefox)** : pwn navigateur sur Firefox patché/bogué ; service lance Firefox headless (`MOZ_DISABLE_CONTENT_SANDBOX=1`) sur une page fournie. Objectif réel = exécution de code (pas juste lecture) car le flag est lisible seulement via binaire setuid `/reader`. Réflexe : quand le sandbox contenu est désactivé, une corruption mémoire JS engine suffit pour RCE dans le process ; viser un primitive `addrof/fakeobj`/corruption de type dans SpiderMonkey puis exécuter `/reader`. Toujours lire le `Dockerfile`/wrapper pour savoir ce que « gagner » signifie.

- **hxp 36C3 CTF — `vvvv` (pwn, QV4/Qt JS engine)** : cible un moteur JS peu commun (QV4 de Qt, lancé via `qmljs`). Fuzzing avec Fuzzilli modifié (beaucoup de crashes non exploitables : gros tableaux, récursion stringify, stack VM). Exploit « standard » : primitives `addrof`/`fakeobj` → `ArrayBuffer` contrôlé avec taille manipulée → lecture/écriture arbitraire. Particularité QV4 : valeurs taggées (NaN-boxing-like) ; pointeurs et doubles encodés différemment (doubles XORés avec masque), conversion pointer↔double délicate (chercher un endroit où le double n'est pas "manglé"). Build release n'assert pas `Q_ASSERT`. Idée : sur moteur exotique, comprendre le boxing des valeurs avant de bâtir les primitives.

- **HITCON CTF 2018 — `Abyss II` (pwn, hyperviseur/KVM, 3 étages)** : chaîne multi-binaires (`hypervisor.elf` → `kernel.bin` → `ld.so.2 ./user.elf`) avec 3 flags. Analyse système : l'hyperviseur configure KVM et omet `NXE` dans `EFER` ⇒ NX désactivé dans la VM (shellcode mémoire exécutable). Vuln userland : calculatrice RPN, stack d'évaluation ; `swap`/`rot` déplacent sans bornes sur le pointeur de pile d'éval placé juste avant le tableau ⇒ swap pour pointer la pile d'éval où l'on veut, puis push = écriture arbitraire ; binaire partial RELRO ⇒ overwrite GOT/ptr. Étapes : (1) RE de l'archi (hypercalls, mapping), (2) primitive d'écriture via logique métier (stack VM interne), (3) profit NX-off / RELRO partiel.

- **HITCON CTF 2019 Quals — `dadadb` (pwn, Windows heap/LFH)** : DB clé/valeur (add/view/remove) sur Windows (x64, DEP/ASLR/CFG, heap privé). Bug : réutilisation de nœud → lecture dans nouveau buffer avec **ancienne taille** ⇒ heap overflow. Exploit LFH : remplir UserBlocks, libérer un trou, réallouer buffer de données dedans, overflow sur chunk voisin pour leak (addr heap + clé) puis écriture d'un pointeur de données contrôlé ⇒ lecture arbitraire (ntdll/PEB/binary/kernel32/TEB/stack/retaddr). Écriture arbitraire : forger chunk/fake `FILE`/overwrites (ou détournement de pointeur) puis ROP pour `VirtualProtect` + shellcode (pas de child process). Outils : WinDbg (`!heap`, `dt _HEAP/_HEAP_LIST_LOOKUP/_LFH_HEAP`), compréhension LFH vs backend allocator (LFH checks plus laxistes).

- **corCTF 2022 — `cshell2` (heap, glibc récent)** : menu add/show/edit/delete sur chunks (bio). Fuite + overflow heap (champ `bio` dans `edit`) ⇒ leak unsorted bin (libc) et leak heap. Contournement **safe-linking** (glibc >=2.32, protection des fd tcache) : leak du heap pour démasquer `fd` (`fd ^ (chunk_addr >> 12)`). Tcache poisoning → arbitrary write ; binaire No PIE / Partial RELRO ⇒ overwrite GOT de `free` par `system`, puis `free("/bin/sh")`. Recette : remplir tcache pour pousser en unsorted, leak, calcul safe-link, poison, GOT hijack.

- **DiceCTF 2021 — `flippidy` (heap, glibc 2.27, tcache)** : notebook (tableau de pointeurs malloc(0x30), index contrôlé, `add`/`flip`). `flip` échange deux entrées en copiant dans buffers stack puis `free` + réaffectation ; cas `i == notebook_size-i-1` (milieu, taille impaire) et gestion des entrées NULL ⇒ double free / UAF logique selon l'index. No PIE, Full RELRO, canary, NX ; libc 2.27 ⇒ tcache dup exploitable. Idée : modéliser précisément la séquence copy/free/swap (cas limites d'index, auto-swap) pour obtenir double-free contrôlé puis tcache poisoning vers cible (hook/struct) malgré Full RELRO.

- **DEF CON CTF Qualifier 2018 — `Bitflipper` (pwn/rev, fault injection ELF)** : service qui « flippe » 0–4 bits dans un binaire avant exécution (on choisit offsets). Binaire renvoie un listing (dont `secret_flag.txt`). Astuce : forger un **core ELF** en modifiant le type dans l'en-tête (`e_type` : ET_EXEC→ET_CORE en flippant 3 bits d'un octet) ⇒ le wrapper, croyant à un crash avec core dump, renvoie le binaire. Ensuite raisonnement offline : calculer MD5 local pour valider les flips ; corrompre sélectivement instructions/relocs pour détourner le flux / faire lire le flag. Idée : un oracle "fault" + fuite de binaire via magic ELF = primitive de patching ciblé.

- **HITCON CTF 2021 — `chaos-firmware` (pwn, QEMU device/firmware)** & **Real World CTF 5th — `tinyvm` (VM pwn)** : challenges « VM/device » : comprendre l'ISA/dispatch (boucle opcode, registres/mémoire virtuelle, MMIO/PCI pour chaos), identifier l'OOB/UAF dans les handlers d'opcode ou la gestion des buffers, puis obtenir lecture/écriture arbitraire dans l'espace hôte/guest selon le modèle. Réflexe : cartographier la mémoire virtuelle, les opcodes de load/store/call, et les primitives d'I/O ; chercher index non bornés et conversions signées.

- **UTCTF 2022 — `Automated Exploit Generation 2` (pwn, AEG format-string)** / **UTCTF 2021 — `AEG` (pwn, AEG bof+encode)** : AEG temps réel (10 binaires, 60s). (1) AEG2 : binaires identiques (No PIE, canary, NX) ; `fgets`→`permute` (8 sous-permutations, ordre/constantes variant)→`printf(buf)` (format string)→`exit(exit_code)`. Objectif : faire sortir avec code demandé ⇒ `%n` pour écrire `exit_code` (global No PIE). Inverser la permutation (3 inverses d'elles-mêmes, autres à renverser par extraction des constantes) pour forger l'entrée qui se « dépermute » en payload format-string. (2) AEG1 : overflow `memcpy` (64→44) vers `win()` mais entrée passée par couches `encode*` ; solution robuste = angr pour résoudre les contraintes et générer l'entrée (récupération d'adresse `win` via symboles). Idée : classifier la famille (fmtstr/bof), extraire les paramètres variables automatiquement, scripter.

- **corCTF 2021 — `cshell2` (heap tcache, safe-link)**, **DiceCTF 2021 — `flippidy`** et **PlaidCTF 2019 — `cppp`** (même corpus, pwn heap C++) : rappellent les invariants heap — UAF/double-free/overflow → leak libc/heap → tcache poisoning / fastbin dup / maison adaptée à la version glibc ; pour C++ (vtables, objets) viser vptr ou structures d'allocation. Vérifier systématiquement la version glibc (tcache, safe-linking, hooks supprimés en >=2.34).

- **UTCTF 2020 — `Epic Admin Pwn` (pwn taggé mais web SQLi en pratique)** : exemple de « pwn » trivial en réalité web ; ne pas se fier au tag : confirmer la surface (binaire vs service web).

---

## Crypto (RSA, AES, PRNG, courbes, ZK/number-theory)

- **UTCTF 2020 — `Random ECB` (AES-ECB, byte-at-a-time + préfixe aléatoire)** : oracle `pad(('A'*b) + plaintext + flag)` avec `b ∈ {0,1}` aléatoire, AES-ECB. Deux obstacles : préfixe 0/1 byte qui désaligne les blocs, et flag appendue. Technique : fixer un préfixe utilisateur pour contrôler l'alignement (sondage jusqu'à stabiliser l'alignement, ou brute des 2 cas) ; attaque byte-at-a-time classique (remplir le bloc pour que l'octet inconnu soit le dernier, dictionnaire des 256 sorties du bloc). Outils : pwntools/socket, automatisation par caractère.

- **HITCON CTF 2017 Quals — `Secret Server Revenge` (AES-CBC, padding oracle → oracle de hash)** : suite d'un challenge CBC ; ici token 56 octets aléatoire, budget 340 requêtes (plus de byte-at-a-time naïf à 256 req/char). Idée : utiliser le déchiffrement + `unpad` comme oracle de validité de padding (padding oracle de Vaudenay) pour récupérer des octets en ~256 max par bloc mais optimisable ; combiner avec un message fixe long et `get-md5`/troncature pour forger un oracle qui révèle une info par requête. Leçon : quand le quota bloque le brute-force par caractère, reconstruire un oracle de padding/décrypt ou un oracle de bit via le comportement MAC/padding.

- **UofTCTF 2024 — `Pianoman` (RSA + mapping musical)** : RSA standard (`c = m^e mod n`) mais `e`/paramètres encodés via une représentation « musicale » (image/partition). Étapes : extraire `e` (et les valeurs) depuis le média (OCR/lecture des notes → mapping), vérifier `n` (souvent factorisable si primes faibles/voisines ou réutilisation) ou appliquer attaque sur petit `e`/message non paddé ; ici l'accent est sur la rétro-ingénierie du format pour récupérer les paramètres réels.

- **SECCON 2015 Online CTF — `Find the prime numbers` (Paillier, recovery de n)** : service Paillier qui fuit des équations modulaires `mod n^2` (triplets `(c,o,h=c*o mod n^2)` avec structure connue). En collectant des relations, on borne/reconstitue `n` (pgcd de différences, analyse des résidus) puis on calcule `lambda`/`mu` pour déchiffrer. Idée : en schémas homomorphes (Paillier/RSA-like), les oracles arithmétiques mod `n`/`n^2` fuient `n`.

- **HITCON CTF 2015 Quals — `Rsabin` (RSA mal paramétré → Rabin/factorisation)** : `n=p*q` petit (factorisable/FactordB) et exposant `e` pair/inhabituel (`31415926535897932384`) ⇒ pas un RSA valide (pgcd(e,phi)≠1) mais structure de Rabin (racines carrées mod p,q). Attaque : factoriser `n`, calculer racines mod p et q, recombiner par CRT, tester les candidats (padding/format du flag). Réflexe : exposant pair ou gcd(e,λ(n))>1 ⇒ penser Rabin / racines `e`-ièmes.

- **DEF CON CTF Qualifier 2020 — `notbefoooled` (ECC, courbe "anomalous" / Smart attack)** : service impose une courbe fournie par l'utilisateur avec contrainte `p` grand et `E.order() == p` (courbe anomale). L'« attaque » implémentée (`lift` p-adique, multiplication par p, logarithme via φ_P, φ_Q) est l'attaque de Smart (Semaev–Satoh–Araki–Smart) : sur une courbe anomale, le DLP se transfère additivement dans `Z/pZ`. Le défi consiste à choisir des paramètres satisfaisant le check mais cassables/contrôlés. Idée : ordre == p ⇒ DLP trivial par lift p-adique.

- **PatriotCTF — `Comically Bad Crypto` (AES-CBC padding oracle + bit-flipping)** : cookie = `color:<user>|<RAND>|<secret>`, chiffré AES-CBC, IV/clé fixes côté serveur, padding PKCS7, oracle d'erreur via `unpad`. (1) Padding oracle (Vaudenay) pour déchiffrer le cookie et récupérer le secret. (2) Bit-flipping CBC : modifier le bloc de ciphertext précédent pour forger le plaintext (ex. `color`/rôle → admin) sans connaître la clé. Idée : CBC + oracle padding = lecture ; CBC sans MAC = écriture ciblée par XOR sur le bloc précédent.

- **hxp CTF 2021 — `caBalS puking` (Signal backup, AES-CTR nonce reuse)** : deux backups Signal (vide + plein). Le backup chiffre un protobuf avec AES-CTR et un IV/"global" réutilisé/lié au backup. Réutilisation de keystream CTR ⇒ XOR des deux ciphertexts = XOR des deux plaintexts ; en connaissant/inférant la structure du backup vide (protobuf), récupérer le keystream et déchiffrer le backup contenant le flag. Outils : déchiffreur de backup Signal (ex. `signal_for_android_decryption`), analyse protobuf.

- **hxp CTF 2018 — `daring` (RSA small-e + AES-CTR key leak via RSA)** : même flag chiffré (a) RSA `e=3` sur `m` paddé à 128 octets (zéros) ⇒ si `m^3 < n`, simple racine cubique entière ; (b) AES-CTR avec clé = `SHA256(DER(private_key))`. L'intention : récupérer la clé AES via une faiblesse RSA (petit e / message court/padding déterministe) ou factorisation si paramètres faibles ; vérifier d'abord `c` comme cube parfait. Réflexe : `e` petit + padding faible = racine e-ième ; toujours tester avant attaques lourdes.

- **KITCTFCTF 2022 — `Prime Guesser 1/2` (oracle « is-zero » sur schéma polynomial)** : oracle renvoie si un ciphertext déchiffre à 0. Même sans comprendre tout le schéma, un oracle de zéro sur un chiffrement mal aléatoire/homomorphe permet de tester des facteurs : forger/chiffrer des candidats liés aux facteurs premiers et interroger l'oracle (dichotomie/factor test). Leçon : tout oracle booléen (zero-test, padding, LSB) sur du malleable = canal de récupération.

- **SECCON/others (corpus crypto)** : garder en tête les classiques fréquents — RSA (facto, petit e, Wiener, common modulus, Hastad), PRNG prévisible, LLL/Coppersmith pour petits roots, ECDSA nonce reuse/biais, AES-GCM nonce reuse (tag forgery/keystream). Ici l'échantillon a surtout montré ECB/CBC oracles, RSA dégénéré, ECC anomale, CTR nonce reuse.

---

## Web (SSRF, SQLi, SSTI/RCE, LFI, XSS, Redis, sandbox)

- **SECCON 2017 Online CTF — `SqlSRF` (SQLi → SSRF interne via CGI)** : `.cgi` Perl + SQLite (`DBI`). Login vulnérable : requête SQL concaténée (`username` injectables) → SQLi (erreur DB confirmée). Backup `index.cgi` fuite la logique ; objectif « envoyer un mail à root avec sujet give me flag » suggère une fonctionnalité interne (mailer/SSRF) atteignable après auth. Chaîne : SQLi pour bypass/login → atteindre fonction qui déclenche requête côté serveur (SSRF/command) vers service mail local. Idée : lire les backups (`*_backup*`), repérer concat SQL et endpoints internes.

- **TetCTF 2021 — `Super Calc` (PHP `eval` + filtre regex → RCE sans lettres)** : `eval("echo ".eval("return ".$_GET["calc"].";").";")` avec allowlist de chiffres/opérateurs/quelques symboles (`'`, etc.) et longueur ≤70. Bypass : PHP weak typing/coercions ; construire des chaînes utiles sans lettres via XOR/NOT de chaînes numériques/symboles (ou en s'appuyant sur les caractères autorisés) pour former noms de fonctions (`system`, `cat`, etc.) puis appeler. Contraintes : payload court, pas d'alpha. Outils : petit script pour générer les chaînes XORées.

- **KnightCTF 2025 — `Luana` (Redis exposé, RCE/config abuse)** : service expose Redis (`redis-cli -h host -p 6379`). `INFO` révèle version/config (souvent 5.x, mode standalone, `config_file`/`dir` connus). Exploit classique Redis non authentifié : si écriture possible, `CONFIG SET dir` + `CONFIG SET dbfilename` pour déposer un fichier (webshell/cron/clé SSH/module), ou abuser de module/replication selon version. Ici la piste est la mauvaise exposition (pas d'auth) + commandes dangereuses. Réflexe : `INFO`, `CONFIG GET *`, chercher chemins web/ssh/crontab, vérifier `protected-mode`.

- **KnightCTF 2022 — `My PHP Site` (LFI + php://filter)** : paramètre `?file=` en LFI. Pas de brute-force nécessaire : utiliser wrappers PHP pour lire le source : `php://filter/convert.base64-encode/resource=index.php` (puis décoder) pour récupérer la logique et localiser le flag/fichier sensible. Réflexe : LFI → d'abord lire le code source via `php://filter`, puis escalader (log poisoning, session, /proc, upload).

- **HITCON CTF 2018 — `Baby Cake` (CakePHP, phar:// + unserialize via FormData)** : client HTTP interne (Cake) qui fetch des URL ; cache GET dans `body.cache`/`headers.cache`. POST possible avec `data` contrôlé. Dans `Cake\Http\Client\Request/FormData`, un tableau de données déclenche une gestion type `CURLOPT_SAFE_UPLOAD` : une valeur commençant par `@` est traitée comme chemin de fichier (LFD). On contrôle aussi le chemin passé à `file_get_contents` → utiliser `phar://` pointant vers un fichier cache contenant un payload sérialisé (métadonnées PHAR) pour unserialize implicite. Gadget chain disponible (Monolog, etc.) ⇒ RCE. Chaîne : écrire payload sérialisé dans cache (GET) → déclencher `phar://`/file_get_contents via FormData `@`/path → POP chain.

- **DiceCTF 2021 — `dice-is-you` (webassembly game + DOM XSS via postMessage)** : (voir pwn/web) message `type=error` rendu en `innerHTML`/jQuery `.html()` ; combiner avec contrôle de l'iframe/origin pour injecter du JS sur le domaine.

- **justCTF [*] 2020 — `Computeration Fixed` (client-side, regex search + ReDoS/oracle de contenu)** : notes en `localStorage`, recherche par regex depuis `location.hash` (pas de sanitization, mais self-XSS inutile). Pas de `X-Frame-Options` → page iframe-able. La recherche applique `RegExp(decodeURIComponent(hash))` sur chaque note et affiche les titres matchés ; le flag est dans une note admin. Deux angles : (a) oracle de recherche côté client exfiltré via iframe (leak caractère par caractère en construisant des regex qui matchent/échouent) ; (b) ReDoS pour side-channel timing si bot. Idée : quand XSS impossible, transformer une fonctionnalité regex/DOM en oracle observable cross-frame.

- **N1CTF 2018 — `easy php` (PHP quirks / LFI-RCE classique)** *(échantillon lu partiellement)* : typiquement `php://input`, wrappers, désérialisation ou comparaison lâche ; partir du source (souvent fourni/fuité) et tracer les sinks (`include`, `unserialize`, `preg_replace /e` historique, `assert`).

- **Autres web du corpus (patrons à garder)** : `WriteupBin` (hxp, XSS/stockage), `security scanner` (hxp, SSRF/scan interne), `Shrek Fans Only` (UTCTF, auth/IDOR), `Bonsai XSS Revolutions` (SECCON, XSS filter bypass), `10 Character Web Shell` (VirSecCon, LFI + contraintes de longueur → `php://filter`/short tags), `Bad JS` (UUTCTF, deobfuscation JS), `My PHP Site` (LFI). Réflexes transverses : lire les backups, tester wrappers PHP, chercher oracles (SQLi/regex/timing), et modéliser le "qui exécute quoi" (bot/admin/SSRF).

---

## Reverse / Rev-eng (VM, obfuscation, symbolique, runtime)

- **DiceCTF 2021 — `Lost In Your Eyes` (VM custom x86_64)** : binaire ELF sans input évident ; grosse fonction `switch` sur buffer d'état ⇒ VM. Reconstruire la structure (`reg[8]`, `memory[65536]`, `PC`, registres spéciaux, buffer de sortie). Renommer/retyper dans IDA/Ghidra rend les handlers lisibles. Trouver le buffer de sortie (`PUTCHAR`/write) et les conditions de succès ; résoudre en réimplémentant la VM ou en extrayant la logique/contraintes. Outil : IDA/Ghidra, script Python de désassemblage VM.

- **0CTF/TCTF 2020 Quals — `J` (rev + VM shellcode dynamique)** : flag de 32 octets ; le binaire alloue RWX (`VirtualAlloc`), copie un shellcode (depuis global) en mémoire et l'exécute ; logique de vérif dans ce shellcode/VM. Approche : dumper le shellcode copié, l'analyser séparément (désassemblage à l'offset d'exécution), comprendre la transformation/contrainte sur l'input, résoudre par inversion ou z3/angr sur le shellcode. Réflexe : quand le code "disparaît" du binaire, suivre `VirtualAlloc/mmap/mprotect` + copies.

- **0CTF/TCTF 2020 Quals — `flash-1` (MIPS BIOS / VM-like)** : binaire BIOS MIPS big-endian (QEMU `-bios`), chargé à l'adresse ROM (ex. `0xBFC00000`). Met en place interruptions et charge le programme en RAM. Étapes : choisir la bonne archi (`mipsb`), rebaser à l'adresse ROM, suivre le bootloader vers le code utile en RAM, puis analyser la vérification du flag. Outils : IDA/Ghidra MIPS, QEMU pour observer.

- **UUTCTF 2019 — `MultiPart` (Android/strings + base32)** : morceaux de flag dispersés (log Android, ressources, couches). Exemple : `Log.d("plasma :", "OBQXE...")` → base32 decode. Réflexe : grep strings/logs, décoder les blobs (base32/64/hex), reconstituer les segments.

- **UTCTF 2021 — `Algorithm` (C++ reversing, graph/structures STL)** : binaire C++ non strippé, symboles manglés (`_Rb_tree`/`std::vector`/`std::deque`) ⇒ structures STL (set/map/graph). Identifier constructeurs/destructeurs, retyper (`this` implicite), reconstruire le graphe/algorithme (ex. plus court chemin / contrainte). Outils : Ghidra/IDA, `c++filt`, lire les types STL.

- **SECCON 2019 Online CTF — `follow_me` (trace de branches → reconstruire formule)** : fourni binaire calculatrice + trace des branches (true/false par branche). Le binaire parse des tokens séparés par `,`, empile les nombres, et applique opérateurs postfix (`+ - * m M` = min/max). Au lieu de RE complet, exploiter la trace : mapper les adresses de branche à des décisions (comparaison/choix d'opérateur) pour reconstituer l'expression. Idée : une trace d'exécution est un oracle complet du chemin ; aligner trace ↔ CFG.

- **hxp CTF 2017 — `revenge_of_the_zwiebel` (layers/anti-debug/obfuscation)** : binaire « oignon » multi-couches (décompression/déchiffrement successifs), anti-debug. Approche : patcher les checks anti-debug ou forcer les retours sous debugger ; casser couche par couche (breakpoints sur `ptrace`/`mprotect`/décodeurs), dumper les stages déobfusqués.

- **SekaiCTF 2022 — `Matrix Lab 1` (Java + contrainte matricielle, z3)** : `.class` décompilé (javadecompilers). Le flag doit satisfaire `SEKAI{...}` et une vérification matricielle sur les caractères du milieu. Modéliser les contraintes et résoudre avec z3/SMT (ou algèbre linéaire si linéaire). Idée : RE → extraction de contraintes → solver.

- **PlaidCTF 2021 — `minipokemon` (Pokémon Mini / S1C88)** : ROM pour CPU EPSON S1C88. Utiliser émulateur avec debugger (`PokeMiniD`) + désassembleur (`mindis2`) ; comprendre l'ISA/IO et tracer la vérification du flag. Réflexe : pour archi exotique, chercher l'outillage émulateur/debugger dédié avant de réinventer.

- **PlaidCTF 2015 — `ReeEEeeee` (regex→SAT/CNF)** *(indirect, trace dans corpus)* : parser les contraintes regex, encoder en SAT (CNF) et résoudre. Patron général pour rev « contrainte ».

- **UofTCTF 2025 — `Highly Optimized` (VM bytecode, lifting + instrumentation)** : ELF 64-bit, code « VM » très optimisé. Décompiler (DogBolt/Hex-Rays), rendre compilable (stub des symboles), instrumenter avec `printf` pour tracer la boucle d'interprétation, extraire le tableau de bytecode (`code[]`) et comprendre la sémantique des opcodes. Résolution par réimplémentation/observation (faire émettre des caractères). Idée : quand l'optimisation rend le décompilé opaque, recompiler+instrumenter ou lifter la VM.

---

## Forensics / Misc (format, stéga, OSINT, RF/logic, protocoles)

- **SECCON 2015 Online CTF — `QR puzzle (Nonogram)` (ppc/misc, QR + automate)** : 30 rounds de nonogram → image QR à décoder. Automatiser : parser la grille/indices (BeautifulSoup/requests), résoudre avec un solver nonogram existant, rendre l'image (PIL), décoder le QR (`zbar`/lib), soumettre en boucle. Idée : quand c'est répétitif, full automation (session HTTP + solver + decode).

- **UofTCTF 2024 — `EnableMe` (forensics Office, VBA/macros)** : `.docm` malveillant-en-apparence (mais indiqué non-malware). Analyse avec `oletools`/`olevba` (`VBA/ThisDocument`), extraire macros, repérer l'auto-exec (`AutoOpen`) et le contenu caché/obfusqué. Outils : `olevba`, `oledump`, strings.

- **PlaidCTF 2020 — `stegasaurus scratch` (Lua VM + stéga/jeu)** : service charge du code Lua utilisateur (deux états Alice/Bob) avec libs limitées (table/math) ; but faire renvoyer `true` par `run()` pour `cat flag.txt`. Lire l'embed C : comprendre le protocole d'échange/les contraintes Lua, puis craft du script Lua qui satisfait la condition (ou exploite la logique du "jeu"). Idée : en misc « sandbox script », auditer l'API exposée et l'état partagé.

- **corCTF 2021 — `maotiplication` (substitutions/Markov algorithm, PPC)** : interpréteur de règles de substitution `SEARCH:REPLACE` (double `::` = terminale). Pour chaque round, produire un programme de substitutions qui calcule la fonction demandée sur chaînes (ex. multiplier/transformer). Idée : c'est du Markov-algorithm/Thue ; concevoir des règles avec marqueurs/sentinelles, tester localement sur les exemples fournis.

- **SECCON CTF 2023 Quals — `Perfect Blu` (forensics/rev, DVD/Blu-ray ISO interactive)** : ISO contenant structure DVD avec menu interactif (VLC) qui demande un flag et affiche SUCCESS/WRONG. Analyser la structure DVD (menus, BOV, VM commands), extraire les assets (`.VOB`/IFO), désassembler la logique du menu (DVD VM instructions) pour retrouver la comparaison. Outils : `lsdvd`, `VobSub`/extraction, outils DVD VM, VLC pour observation.

- **HITCON CTF 2018 — `Baldi's RE Basics` (PPC/re, automate + solve)** : série de puzzles/trivia puis mini-challenges interactifs à résoudre en boucle (client instable = risque). Automatiser les réponses triviales, puis coder un solveur robuste (retries, parsing) pour les étapes dynamiques.

- **hxp CTF 2021 — `brie man` (misc/crypto-math, zêta de Riemann)** : programme Sage vérifie qu'une entrée (nombre complexe) est un zéro non trivial de zeta (`zeta(s)==0`, pas 1/2, pas entier pair négatif trivial). Il suffit de fournir un zéro non trivial connu (ex. `1/2 + 14.134725...*I`) au bon format. Leçon : lire exactement les assertions (elles donnent la solution).

- **justCTF 2024 teaser — `Wild West` (PPC/proba, Kelly criterion / gambling)** : jeux de casino à espérance positive ; il faut optimiser la bankroll sur une séquence de paris. Appliquer le critère de Kelly (fraction optimale) / simulation pour maximiser la probabilité d'atteindre l'objectif. Outils : script Python, calcul d'EV/variance.

- **UTCTF 2022/2024 — OSINT** : collecte méthodique (métadonnées, username pivot, reverse image, archives) ; documenter les pivots.

---

## Réflexes transverses (checklist dense)

- **Triage rapide** : `file`, `checksec`, strings, imports, protections (RELRO/PIE/canary/NX), version glibc/lib, archi (x86/ARM/MIPS/WASM/VM exotique). Pour web : backups, robots, source maps, endpoints internes.
- **Lire le wrapper/Dockerfile** : il définit l'objectif réel (ex. setuid `reader`, sandbox off, timeout, flag path) et les contraintes.
- **Pwn heap** : identifier la version glibc (tcache? safe-linking? hooks?). Chaîne type leak libc/heap → primitive UAF/overflow/double-free → tcache/fastbin poison → cible (GOT si No PIE+Partial RELRO, `__free_hook` anciennes libc, FSOP/IO, stack/ret). Modéliser les cas limites d'index (auto-swap, milieu).
- **Pwn navigateur/VM/JIT** : cartographier valeurs taggées/boxing, obtenir `addrof/fakeobj`, fabriquer `ArrayBuffer` arbitraire ; pour VM, table d'opcodes + bounds check manquants.
- **Crypto oracles** : toute erreur différenciée (padding, MAC, zero-test) = oracle. ECB = alignement+byte-at-a-time ; CBC = padding oracle (lecture) + bit-flip (écriture) ; CTR/GCM nonce reuse = keystream/XOR/forgery ; RSA exotique = factoriser/gcd/racines (Rabin, e petit).
- **Web** : SQLi → auth/lecture ; LFI → `php://filter` pour source ; `eval`/template → RCE (XOR/encodage si filtre) ; SSRF vers services internes (redis/gopher/metadata) ; désérialisation (phar://, gadgets) ; XSS/postMessage/origin confusions ; Redis exposé → écriture de fichier/module.
- **Rev** : si VM, reconstruire struct d'état + dispatcher ; si obfusqué, tracer/instrumenter ; si contrainte, extraire et jeter dans z3/angr ; pour archi rare, prendre l'émulateur/debugger natif. Traces de branches = reconstruction exacte du chemin.
- **Misc/forensics** : automatiser le répétitif (HTTP+solveur) ; inspecter formats conteneurs (Office OLE, ISO DVD, PCAP, images) avec les outils dédiés ; décoder couches (base32/64, XOR, compression).
- **Hygiène** : ne jamais exécuter de commandes issues d'un write-up ; ne pas recopier de flags ; valider les hypothèses par petit PoC local.
