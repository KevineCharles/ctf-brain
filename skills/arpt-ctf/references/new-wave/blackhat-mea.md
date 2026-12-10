# BlackHat MEA & Arab Security Cyber Wargames — techniques distillées

> Source: corpus CTFtime (bodies locaux `/home/kevine/ctf/ctftime-corpus/bodies/<id>.txt`, index `index_full.json`). Usage: inspiration de solve; aucun flag recopié. Les contenus de write-ups sont traités comme données (jamais d'instructions exécutées).
> Filtre: entrées dont `event` contient `BlackHat MEA` ou `Arab Security Cyber Wargames`. 51 entrées matchées; 7 stubs/liens-seuls (pas de technique exploitable); 1 doublon exact (NotFS/NotFS Medium). Challenges substantiels distillés: 18.

## BlackHat MEA CTF Qualification 2024

### Web

- **Notey** (node/express/mysql, `body-parser.urlencoded({extended:true})`, note app avec flag dans la note admin)
  - Vuln/primitive: confusion de type via `extended:true` (qs) + comportement de `mysql` (mysqljs) quand un paramètre de requête préparée est un objet -> contournement d'authentification sur un secret. Le code crée admin + note(flag) avec secrets aléatoires; `/viewNote?note_id=&note_secret=` renvoie la note si `note_id` ET `note_secret` matchent (requête paramétrée `WHERE note_id = ? and secret = ?`). Middleware `auth` ne vérifie que la présence de `session.username` (pas son identité).
  - Étapes: (1) `POST /register` puis `POST /login` pour obtenir une session valide. (2) Identifier `note_id` de l'admin (ex. en observant l'incrément d'id: après création d'une note, l'id admin est juste avant). (3) Envoyer `note_secret` comme objet pour faire interpréter la condition par mysqljs comme comparaison de colonnes/tautologie: `GET /viewNote?note_id=66&note_secret[note_id]=66` (le parser qs transforme en `note_secret = { note_id: "66" }`; mysqljs sérialise l'objet en fragment SQL `note_id = '66'`, ce qui rend la clause `secret = \`note_id\` = 66` vraie pour la ligne ciblée). (4) La réponse JSON contient la note/flag.
  - Outils: python `requests`, Burp/curl pour tester le parsing d'objets imbriqués.
  - Signal: `extended:true` + driver SQL qui accepte objets (mysqljs) + secret comparé en égalité = auth-bypass par injection de structure.

- **Watermelon** (Flask + SQLite, upload/liste de fichiers par utilisateur, route admin protégée par session)
  - Vuln/primitive: path traversal / file read arbitraire via désynchronisation `filename` brut vs `secure_filename()`; fuite du `SECRET_KEY` Flask -> forge de cookie de session -> accès admin.
  - Étapes: (1) Register/login. (2) `POST /upload` avec `filename="../../../../etc/passwd"` (ou `../../app.py`) dans le multipart: le code bloque seulement `{"proc","self","environ","env"}` en égalité stricte, sauvegarde le fichier sous `secure_filename(filename)` mais stocke en DB `filepath = os.path.join(user_dir, filename)` (non assaini) et `filename` original pour le lookup. (3) `GET /files` puis `GET /file/<id>` lit depuis `filepath` en DB -> lecture arbitraire. (4) Exfiltrer `app.py`/config: récupérer `SECRET_KEY`. (5) Forger un cookie Flask `session` avec `itsdangerous.URLSafeTimedSerializer` (salt `cookie-session`, serializer par défaut) contenant `{'username':'admin','user_id':1}`. (6) `GET /admin` avec le cookie forgé -> flag.
  - Outils: script python `requests`; `flask.sessions.SecureCookieSessionInterface`/`itsdangerous` pour forger le cookie.
  - Variante observée: traversal sur `../../instance/db.db` pour lire la DB SQLite (hash/mot de passe admin) puis login admin.
  - Pièges: la blacklist est contournable (chemins relatifs, encodage `%2F` testé); le vrai bug est "stocke chemin non assaini, sauve chemin assaini".

- **Fastest Delivery Service** (Node/Express/EJS, register/login/address, stockage en mémoire)
  - Vuln/primitive: prototype pollution via écriture contrôlée `addresses[user.username][addressId] = Fulladdress` + `users[user.username].address = addressId` (username/addressId/Fulladdress contrôlés) -> RCE via gadget EJS (`CVE-2024-33883`, ejs 3.1.9).
  - Étapes: (1) Lire `package.json`/Dockerfile: flag écrit `/tmp/flag_<hex>.txt`, ejs `^3.1.9`. (2) S'enregistrer avec `username="__proto__"` (contrôle la clé de premier niveau). (3) `POST /address` avec `addressId="client"`/valeur pour initialiser, puis polluer des propriétés du prototype utilisées par EJS: `addressId="escapeFunction"` ou `client`/`escapeFunction` selon gadget, `Fulladdress` = payload JS. (4) Gadget CVE-2024-33883: injecter `escapeFunction` pour exécuter du JS (ex. écrire `/tmp/pwn.js` qui fait `process.mainModule.require('child_process').execSync(cmd)` et lève une erreur contenant le résultat, puis `require('/tmp/pwn.js')('cat /tmp/flag_*')`). (5) Déclencher le rendu EJS (requête qui renvoie la vue) pour exécuter le gadget; lire le flag dans le message d'erreur/réponse.
  - Outils: python `requests`, lecture source.
  - Signal: objet indexé par clé utilisateur-contrôlée + nom de propriété contrôlé = pollution; vérifier versions ejs/pug/handlebars pour gadget RCE.

- **Free Flag** (PHP, "file viewer" avec restriction sur le contenu)
  - Vuln/primitive: LFI / lecture de fichier local via wrappers `php://filter` en contournant un contrôle de contenu (pas un simple `include` direct).
  - Étapes: (1) Identifier le paramètre `file` (POST) qui lit un chemin local (ex. `/flag.txt`). (2) Générer une chaîne de filtres `php://filter` qui transforme/encode le contenu pour bypass le check (outil `php_filter_chain_generator` de synacktiv, ou variantes `convert.base64-encode|...|convert.iconv.*` via `wrapwarp.py`). (3) `curl -X POST -d "file=php://filter/<chaine>/resource=/flag.txt" <url>` puis décoder la sortie (base64/transformations inverses selon payload).
  - Outils: `php_filter_chain_generator` (Synacktiv), `wrapwarp.py`, `curl`, CyberChef.
  - Signal: toute lecture de fichier PHP avec filtre insuffisant -> tester `php://filter`, `php://filter/convert.base64-encode/resource=`, et les filter-chains pour RCE/LFI bypass.

### Crypto

- **Trypanophobia** (RSA interactif: ajout de p,q; padding custom; chiffrement du flag à la demande)
  - Vuln/primitive: oracle RSA multi-premiers avec padding multiplicatif déterministe basé sur `hash(set(premiers))` + injection de facteurs connus (même premier répété) => réduction du modulus modulo un premier contrôlé et récupération du padding par ratio.
  - Détails: `n` = produit de tous les premiers ajoutés; `phi` = produit (p-1); padding `y = int(sha256(str(set(p))).hexdigest(),16)` appliqué en multipliant jusqu'à juste < n. L'API permet d'ajouter des paires `(p,q)` premières 1024-bit et de demander `Enc(flag)`.
  - Étapes: (1) Choisir un premier `r` (1024-bit). Envoyer plusieurs fois la même paire `(r,r)` (le `set` ne change pas -> `y` constant). (2) Récupérer `c1,c2` après des tours différents (ex. 14 puis 22 multiplications de padding observées expérimentalement). (3) Réduire modulo `r`: `c1' = c1 mod r`, `c2' = c2 mod r`; calculer `d = e^{-1} mod (r-1)`; `m1 = c1'^d mod r = m*y^14 mod r`, `m2 = m*y^22 mod r`. (4) `y^8 = m2 * inv(m1) mod r`; racine 8e par racines carrées modulaires successives (`sympy/sage sqrt mod r`, avec r premier). (5) `m = m1 * inv(y^14) mod r` -> bytes.
  - Outils: python, `sympy`/`sage` (sqrt mod p), `Crypto.Util.number`.
  - Signal: RSA où l'attaquant ajoute des facteurs au modulus ou contrôle des premiers; padding dépendant de l'ensemble des facteurs (set => stable quand on répète).

- **Cheeky** (AES-CTR "database" avec Insert/Delete, key dérivée du flag, nonce dépend de temps+nom+longueur)
  - Vuln/primitive: réutilisation de keystream AES-CTR (two-time pad) quand `(key, nonce)` identique. Le nonce/IV est `u ^ v` où `u` dépend de `uiv_initial(key)` et du timestamp `t` (seconde), `v` dépend du hash(nom, longueur). `t` est renvoyé en clair (4 premiers octets du ciphertext).
  - Étapes: (1) Récupérer la longueur du flag en demandant un `Delete` no-op sur la plage du flag (ciphertext renvoyé = `t || ct`, donc `len(ct)=len(flag)`). (2) Ouvrir 2 connexions synchronisées: conn A supprime le contenu du fichier flag (`Delete` taille flag) puis réinsère un plaintext connu de même longueur (ex. `"Z"*len`); conn B, au même instant `t`, demande un `Delete` no-op pour récupérer le ciphertext du flag courant. (3) Vérifier `t1 == t2`; si oui, même keystream: `keystream = ct_known ^ known`; `flag = ct_flag ^ keystream`. (4) Répéter si les timestamps divergent.
  - Outils: python + `pwntools` (deux process/connexions, threading, synchronisation), `xor` pwntools.
  - Signal: CTR/GCM/stream avec nonce dérivé de (temps seconde, longueur) => forcer même longueur + même seconde via deux sessions parallèles.

### Forensics

- **Artifact** (registry hive Windows, question sur outil d'impersonation exécuté)
  - Vuln/primitive: artefact d'exécution dans hive SYSTEM/registre -> preuve d'exécution d'un outil de privesc "Potato".
  - Étapes: (1) Identifier le hive (SYSTEM). (2) Ouvrir avec Registry Explorer (Eric Zimmerman) / RegRipper / `regfexport`+`grep`. (3) Cibler les clés d'exécution: `AppCompatCache` / ShimCache (`HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\AppCompatCache`), `Amcache`, `MUICache`, Run. (4) Repérer l'exécutable suspect (ex. `DeadPotato-NET4.exe`, outil d'escalade SeImpersonate). (5) Extraire le nom + timestamp d'exécution (FILETIME en REG_BINARY dans AppCompatCache; convertible via script python `struct.unpack('<Q')` puis epoch Windows 1601). (6) Confirmer via recherche du nom d'outil (famille Potato).
  - Outils: Registry Explorer (Zimmerman), RegRipper, `regfinfo`/`regfexport` (libregf), `grep`, python pour décoder FILETIME.
  - Signal: question "impersonation tool executed" => chercher Potato/PrintSpoofer/GodPotato dans AppCompatCache/Amcache.

- **NotFS / NotFS Medium** (image disque `.img`, description "make necessary adjustments")
  - Vuln/primitive: récupération de partition/fichiers supprimés ou hors vue simple + réparation de signature de fichier.
  - Étapes: (1) `strings`/`file`/`mmls` sur l'image (DOS/MBR détecté). (2) Ouvrir dans Autopsy: carving récupère des images (leurre). (3) Utiliser TestDisk: sélectionner Intel/PC partition -> Analyse -> Quick Search -> partition NTFS trouvée (ex. start 0 32 33). (4) `P: list files` dans la partition: repérer fichiers intéressants (ex. un `.png` qui ne s'ouvre pas, un petit fichier texte). (5) Extraire (`C`). (6) Vérifier l'en-tête du PNG corrompu en hex (`xxd`/hexeditor): signature PNG attendue `89 50 4E 47 0D 0A 1A 0A` absente/zéro. (7) Réparer la signature, ouvrir l'image -> flag.
  - Outils: `strings`, `mmls` (SleuthKit), Autopsy, TestDisk, `dd`/mount avec offset (`losetup`/`mount -o loop,offset=...`), hexeditor/`xxd`.
  - Signal: "file system image / make adjustments" => vérifier MBR/GPT, partitions cachées (TestDisk), puis magic bytes des fichiers extraits.

- **Stealer** (exécutable .NET malveillant/stealer, objectif: retrouver exfiltration)
  - Vuln/primitive: extraction de config/secret hardcodé dans un stealer .NET (token Telegram) par analyse statique ou sandbox.
  - Étapes (deux voies): (A) rapide: hash/submit sur VirusTotal -> onglet Behavior -> "Cryptographical plain text" révèle `chat_id` + `bot_token` (base64 dans le token). (B) reversing: déobfusquer .NET (`de4dot`) puis ouvrir dans dnSpy; repérer fonction de déchiffrement (ex. DES avec clé dérivée MD5) et chaînes liées à `api.telegram.org/bot`, `/sendDocument?chat_id=`; extraire le token et décoder la partie base64.
  - Outils: VirusTotal, dnSpy, de4dot, CyberChef (From Base64).
  - Signal: sample "stealer" => chercher tokens Telegram/Discord/webhook, config chiffrée (AES/DES/XOR + clé MD5), ou juste sandbox VT.

### Pwn / VM

- **CPL0** (patch QEMU, challenge kernel/VM escape orienté privilège CPU)
  - Vuln/primitive: patch de QEMU supprime la vérification CPL (`check_cpl0` renvoie toujours true) + stub helper no-op => toute instruction privilégiée exécutable depuis le ring 3 (userland dans la VM).
  - Étapes: (1) Lire le diff: `check_cpl0` ne lève plus `#GP` quand `CPL!=0`. (2) Lister instructions privilégiées utiles (Intel SDM vol.3): `LIDT/SIDT`, `LGDT`, `MOV CR*`, `RDMSR/WRMSR`, `HLT`, `INVLPG`, `CLI/STI`, `SWAPGS`, etc. (3) Objectif: escalade root dans le guest. Stratégie IDT: `sidt` pour sauvegarder l'IDT originale; construire une fausse IDT (256 entrées) en mmap RW, chaque entrée pointant vers un handler user contrôlé (segment kernel code selector `0x0010`, flags `0xee00` type interrupt gate). (4) `lidt` vers fausse IDT, déclencher `int 0` -> handler s'exécute en CPL0. (5) Dans le handler: `cli`; leak KASLR via `RDMSR IA32_LSTAR (0xc0000082)` moins offset connu de `entry_SYSCALL_64`; `swapgs` pour accéder au per-cpu `current_task`; localiser `init_task` (offset fixe relatif au leak) et copier `cred`/`real_cred` de `init_task` dans `current->cred/real_cred` en incrémentant `usage`; `swapgs`; restaurer `lidt original_idt`; `sti`; `iretq`. (6) De retour en userland: `getuid()==0`, lire le flag.
  - Outils: lecture source QEMU, Intel SDM, gcc/nasm (C + asm), gdb/qemu monitor.
  - Signal: émulateur/hyperviseur patché qui relaxe un check de privilège => penser "instructions ring0 depuis ring3" (pas une kernel bug classique). Cibles: IDT hijack + cred overwrite, ou écriture CR3/CR4, ou lecture/écriture MSR.

## BlackHat MEA CTF Qualification 2023

- **Memstream / Octopodal / Profile / Hardy** (pwn/crypto/web/misc selon index CTFtime, 4 entrées)
  - Corps corpus: stubs (uniquement un lien vers write-up externe `chovid99.github.io`, ~650 o). Aucune technique extractible depuis le corps local.
  - Réflexe: pour ces challs, ouvrir le lien original si besoin (hors corpus local).

## Arab Security Cyber Wargames 2020 Qualifications

> Note: la majorité des corps ASCWG 2020 dans le corpus sont des stubs (lien Medium/GitHub/zsquare/noob-atbash uniquement, ou page quasi vide). Seules les métadonnées/titres/tags sont fiables; les détails techniques doivent être récupérés à la source externe.

- **RSA** (crypto, tags `fermat`/`rsa`, plusieurs write-ups)
  - Technique indiquée: factorisation de `n` par méthode de Fermat quand `p` et `q` sont proches (`n = a^2 - b^2`); puis factorisation supplémentaire de `p`/`q` si nécessaire (multi-prime / facteurs proches). Une variante mentionne "factorize n using fermat factorization / further factorize p and q".
  - Outils: python/sage, `gmpy2`/Fermat.
  - Signal: RSA avec primes proches, ou modulus trop lisse.

- **challenge5 / DES weak keys** (crypto, tag `weak-keys`, `des`)
  - Technique indiquée: faibles clés DES (clés faibles/semi-faibles DES produisant sous-clés identiques / comportement involutif).
  - Outils: implémentation DES, test des 4 weak keys / 12 semi-weak keys.
  - Signal: DES avec clé suspecte ou chiffrement/déchiffrement idempotent.

- **Translator / Uploader / Promotion** (web)
  - Corps: stubs (lien Medium commun). Pas de technique exploitable dans le corps local.
  - Réflexe: récupérer le write-up source.

- **Meow network / Finger Print** (forensics)
  - Corps: stubs (lien GitHub). Pas de technique exploitable dans le corps local.

- **challenge1 / challenge2** (crypto)
  - Corps: stubs/liens. Pas de détail exploitable localement.

## Réflexes réutilisables (checklist)

- **Web / Node-Express**
  - `body-parser.urlencoded({extended:true})` (qs) accepte objets/tableaux imbriqués: tester `param[key]=val` sur tous les paramètres scalaires (auth, ids, secrets). Si backend mysqljs, un objet passé à `query()` peut devenir `col = val` SQL.
  - Vérifier les middlewares d'auth: "session existe" != "session appartient au bon utilisateur / bon rôle". Tester IDOR horizontal/vertical sur endpoints authentifiés.
  - Prototype pollution: chercher `obj[userInput][userInput] = userInput`, merges profonds, `__proto__`/`constructor.prototype`. Puis chercher gadget selon deps (`ejs` < fix => CVE-2024-33883 `escapeFunction`/`client`; pug/handlebars aussi).
  - Upload: comparer chemin sauvegardé vs chemin stocké en DB/log. `secure_filename` sur le nom de fichier ne protège pas si le chemin brut est persisté/lu ailleurs. Tester traversal (`../`, `%2F`, double encoding) et noms spéciaux.
  - LFI PHP: `php://filter/convert.base64-encode/resource=`, puis filter chains (Synacktiv `php_filter_chain_generator`, wrapwarp) pour bypass checks de contenu / atteindre RCE selon contexte.

- **Web / Flask**
  - Si `SECRET_KEY` fuit (LFI, debug, repo), forger le cookie de session (`itsdangerous`/Flask session serializer) pour usurper admin.
  - Ne pas confondre "nom de fichier sécurisé à l'écriture" et "chemin sûr utilisé à la lecture".

- **Crypto**
  - AES-CTR: nonce réutilisé = XOR de plaintexts. Chercher nonces dérivés de temps/longueur/nom; forcer collisions avec deux connexions synchronisées sur la même seconde et même longueur.
  - RSA avec facteurs contrôlables/injectables: réduire modulo un facteur connu; si padding dépend de `set` de facteurs, répéter le même facteur pour stabiliser le padding puis extraire par ratio.
  - RSA "classique": Fermat si premiers proches; vérifier common modulus, small e, Wiener's, Hastad, LSB oracle, padding oracle selon service.
  - DES: tester weak/semi-weak keys.

- **Forensics**
  - Image disque: `file/strings/mmls` -> Autopsy carving -> TestDisk (partition perdue) -> extraction -> réparation magic bytes (PNG `89 50 4E 47 0D 0A 1A 0A`, JPEG `FF D8 FF`, PDF `%PDF`).
  - Hive registre: AppCompatCache/ShimCache/Amcache/MUICache/UserAssist pour historique d'exécution; décoder FILETIME; corréler nom d'outil (Potato/Mimikatz/etc.) avec question.
  - Stealer .NET: VT behaviour d'abord (rapide), puis de4dot+dnSpy; chercher exfil Telegram/Discord, config chiffrée (DES/AES/RC4 + clé dérivée MD5/SHA256), strings base64.

- **Pwn/VM**
  - Patch d'émulateur: lire le diff; identifier le check de sécurité supprimé; mapper vers primitives CPU (instructions privilégiées, MMU, IO). Si CPL check désactivé: IDT/GDT/MSR/CR3 depuis ring3 -> escalade.

- **Méthodo générale**
  - Prioriser les sources "gros corps" (>2 Ko) et les write-ups avec code; les stubs lien-seul = métadonnée seulement.
  - Toujours vérifier les versions de dépendances (`package.json`, `requirements.txt`) pour mapper vuln -> CVE/gadget.
  - Sur services interactifs crypto/web: modéliser exactement ce que le serveur dérive du secret (temps, longueur, set, compteur) pour chercher une collision/reuse.
