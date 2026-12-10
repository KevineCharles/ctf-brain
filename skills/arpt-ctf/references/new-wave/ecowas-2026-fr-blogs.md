# ECOWAS CTF 2026 — Blogs FR (t3chw1z4rd / sec-fortress / h4ckyou)

> Synthèse de 43 write-ups (index `patrickleondev.github.io` -> 43 sous-pages) + sec-fortress (multi-défis) + h4ckyou (recap finales Accra). Medium `@franckbello0` inaccessible (403). Aucun flag réel recopié : remplacés par `<FLAG>` en gardant la transformation.

## Crypto
- **RSA petit exposant e=3 (racine cubique)** — rsababy (50) : `n` énorme mais `c` assez petit pour être un cube parfait ; `iroot(c,3)` = message en clair. — Leçon : e=3 sans padding (PKCS#1 v1.5) = cassable ; tester `iroot` avant toute factorisation.
- **Encodage en couches inversé** — layer-cake (100) : le blob a été `[::-1]` puis base64/hex imbriqués ; inverser l'ordre exact des opérations (CyberChef en ordre inverse). — Leçon : lire le sens des couches, inverser en dernier-entré-premier-sorti.
- **Symbole de Legendre comme PRG → known-plaintext** — legendre-symbol (100) : 336 entiers, préfixe clair connu `ECOWAS{` ; pour chaque bit généré, tester si `pow(ch, (p-1)//2, p)==1` décide bit en comparant au préfixe, récupérer `p` (premier) puis régénérer tout le keystream. — Leçon : PRG arithmétique déterministe = récupération de seed/paramètre par KPA sur préfixe.
- **ROT8000 + Rail Fence** — emergency (100) : texte "Call the Police" en CJK n'est PAS du chinois = ROT8000 (rotation Unicode) ; décoder ROT8000 puis Rail Fence avec offset connu. — Leçon : caractères CJK incohérents = ROT8000/encodage Unicode déguisé.
- **Brainfuck** — runic2 (100) : symboles runiques = alphabet Brainfuck réarrangé ; transcrire vers `[]<>+-.,` puis exécuter (BF interpreter/CyberChef). — Leçon : alphabet custom = substituer vers l'alphabet standard de l'esolang.
- **Adinkra multi-chiffrement (8 symboles = 8 méthodes)** — adinkra (200) : `scrolls.json` liste 8 symboles Adinkra, chacun = base64 / hex / ROT13 / base64 inversé / Vigenère / XOR 0x42 / AES / Rail Fence ; appliquer la méthode indiquée par le symbole sur son segment puis concaténer/ROT13. — Leçon : table de correspondance symbole→méthode ; un symbole mal identifié bloque tout.
- **Courbe elliptique singulière → factorisation de n** — ec-rsa (300) : le "modulus" est aussi discriminant de courbe E ; `b²-4ac=0` (singulière) permet d'attaquer la courbe et de factoriser `n`, puis déchiffrer RSA. — Leçon : réutiliser une même valeur pour RSA et ECC = fuite ; vérifier le discriminant.
- **ECDSA nonce généré par LCG récupérable** — sankofa (300) : `oracle.py` + `output.json` ; nonce produits par un générateur linéaire, 2 signatures suffisent à résoudre le LCG puis `k=(z1-z2)/(s1-s2)`, `d=(s1k-z1)/r`. — Leçon : nonce faible/prédictible = clé privée exposée (RFC6979 obligatoire).
- **ECDSA HNP (nonces biaisés MSB) → réseau LLL** — dogon-nonce (500) : 100 signatures secp256k1, nonces avec MSB à zéro (`k < 2^l`) ; construire le lattice Hidden Number Problem + `LLL`/`fpylll` pour retrouver `d`, puis dériver clé AES-CBC-128 et déchiffrer. — Leçon : biais de nonce même faible = récupération clé ; LLL résout HNP.
- **RSA Coppersmith (bits bas de p connus)** — coppersmith (500) : N 1024-bit, ~319 bits de poids faible de `p` fournis ; `f(x)=p_known + x`, `small_roots` (Sage) récupère `p` puis déchiffre. — Leçon : connaître > moitié des bits d'un facteur ≡ factoriser (Coppersmith).
- **Modulus partagé + fuite (e,d) → factorisation Miller-Rabin** — 5-friends (500) : 5 clés partagent `N`, un `d` fuité ; `k=e*d-1` pair, choisir `g` aléatoire, `g^(k/2) mod N` révèle un facteur (algorithme probabiliste de Miller-Rabin) ; puis pour chaque clé `d_i = inv(e_i, φ(N))` et recombiner le message/`d_total`. — Leçon : un seul `d` fuité sur modulus partagé casse tout le monde ; RSA multi-utilisateur = risque.
- **Bits cachés dans un arbre de Merkle** — bit2bit (400) : 295 arbres de 4 feuilles ; `merge_nodes(a,b+bias)` injecte un biais qui encode un bit ; récupérer 295 bits, regrouper en octets -> message. — Leçon : structure "arbre" = canal de bits ; chercher le paramètre constant/biais.
- **Décodage multi-couches numérique** — Decode_me (sec-fortress) : nombre décimal -> hex -> URL-encode -> base64 ; enchaîner `2535→0x...→%XX→base64 -d`. — Leçon : chaque couche a une signature (0x, %XX, =padding) ; décoder dans l'ordre détecté.

## Reverse
- **Flags leurres dans `strings` (Mach-O ARM64)** — gates (100) : magic `cf fa ed fe`, plusieurs faux flags au format `<FLAG>` injectés ; le vrai est produit/valide ailleurs (ARM64), pas en clair. — Leçon : `strings|grep` donne des leurres ; toujours valider la logique réelle (`otool -tV`/`ghidra`).
- **Jeu de mouvements → keystream XOR sur ARM64** — nyankonton (200) : Mach-O ARM64, "24 moves" ; le programme calcule un keystream à partir des mouvements (`XOR` avec constante codée en dur + `ROR64`), le flag = entrée attendue. — Leçon : reconstituer le keystream et inverser la boucle (ROR/XOR), pas brute-forcer.
- **UPX + VM custom + AES inverse** — ngoma (300) : binaire UPX (dépacker `upx -d`), puis bytecode d'une VM maison obfusquée ; extraire les 4 rondes AES inversées et rejouer. — Leçon : `upx -d` d'abord, puis identifier l'interpréteur (switch sur opcodes).
- **S-box 4-bit + DP sur ARM64** — phase-noise (300) : `__text` 496 o (124 instr.) + `__const` 68 o = S-box nibble (16 o) + `expected[52]` ; le checker applique une S-box par nibble, résoudre par programmation dynamique nibble par nibble au lieu de brute-force. — Leçon : checker nibble-wise = DP/backtracking, pas 16^n.
- **LFSR état-machine → S-box** — djinn (500) : ELF 64-bit ; machine à registre à décalage linéaire émet des valeurs = S-box utilisée pour transformer le flag ; modéliser le LFSR et inverser. — Leçon : reconnaître LFSR (décalages + XOR taps) puis inverser l'état.
- **Whitebox table-lookup, positions indépendantes (ARM64)** — swahili-mangle (500) : Mach-O ARM64 116 352 o ; grande table de lookup, chaque octet de sortie ne dépend que de sa position -> brute-force position par position. — Leçon : si sortie octet = f(position), brute 256 par octet = trivial.
- **VM custom, inversion S-box XOR** — yoruba-vm (500) : ELF interprétant un bytecode custom ; le flag est calculé par S-box + XOR, inverser l'opération (sortie attendue -> entrée) — le write-up affiche la sortie, remplacée ici par `<FLAG>`. — Leçon : VM maison = dumper les opcodes, comprendre la transformation, inverser.

## Web
- **Cookie hex → endpoint caché** — cookie-collector (100) : cookie `token` en hex/ASCII ; `bytes.fromhex(...)` puis `GET /hidden?token=<decoded>`. — Leçon : décoder tout cookie opaque (hex/base64) et le rejouer en paramètre.
- **Source → JS → debug → route base64** — hidden-user (100) : commentaire HTML révèle `/static/app.js` ; le JS expose un endpoint debug listant users ; le chemin privilégié est en base64 à décoder. — Leçon : lire commentaires HTML + JS ; décoder chemins base64.
- **IDOR classique (`id=0`)** — Trust Misplaced (100) : `/api/user?id=<n>` sans contrôle ; `id=0` (admin) renvoie le flag. — Leçon : toujours tester id=0/1/voisin sur objets séquentiels.
- **LFI chemin absolu** — goree-memorial-archive (100, port 5005) : `/read?doc=` lit un fichier arbitraire ; `/read?doc=/flag.txt` ou traversée. — Leçon : tester chemins absolus, pas seulement `../`.
- **Confiance en-têtes `X-Forwarded-For` + `Accept-Language`** — silly-access (200, port 5003) : le serveur autorise l'admin si `X-Forwarded-For: 127.0.0.1` et sert le flag pour une langue (`Accept-Language`) ; forger les deux en-têtes via Burp/curl `-H`. — Leçon : en-têtes client = forgeables ; ne jamais faire confiance pour authz.
- **XXE via fuite d'erreur** — monrovia-press-release (200, port 5007) : `gobuster` trouve un endpoint XML ; injecter DOCTYPE `SYSTEM "file:///flag.txt"` dans une entité et refléter via le message d'erreur. — Leçon : upload/parse XML = tester XXE (entités + OOB si pas de reflet direct).
- **XSS DOM + `jquery.min.js` piégé → répertoire caché** — XSS 101 (sec-fortress) : `jquery.min.js` modifié référence un chemin caché `/win` ; lire la source JS locale pour trouver la route qui déclenche le flag. — Leçon : auditer les libs JS servies (supply-chain/altérées), pas seulement le code applicatif.
- **Path traversal en chaîne** — Chevrolet Traverse (sec-fortress) : `?page=` -> `../../secrets/...` -> fichier intermédiaire donnant `almost_there` -> `almost_there/flag.txt`. — Leçon : suivre les indices trouvés dans les fichiers lus successivement.
- **IDOR + fuzzing d'ID produit + logique d'achat** — SoppazShoes (sec-fortress) : énumérer `product id` jusqu'à 35 pour accumuler des indices ; boucle "buy" x40 -> checkout débloque le flag. — Leçon : fuzzer les IDs, cumuler indices, automatiser la boucle métier.
- **Creds hardcodées dans `.dex` → backend** — voir Mobile (Obscura) : APK contient des identifiants en clair servant au login du service web. — Leçon : un mobile leak souvent un secret côté serveur.

## Forensics
- **ARP poisoning dans un pcap** — Abidjan (100) : 105 paquets ; un MAC `00:11:22:33:44:55` se déclare `192.168.1.1` (spoof/ARP poison) ; le flag = le MAC attaquant/format attendu, extraire via `scapy` (`arp.op==2`, comparer source). — Leçon : sur pcap ARP, chercher réponses ARP en conflit d'IP = MITM.
- **Firmware header custom + XOR + gzip + tar + base64** — GrIOT (100) : magic `ECFW`, header struct `version@4, device_id@8, xor_key@28, payload_offset@32, payload_size@36` ; extraire payload, XOR avec clé, dé-gzip, dé-tar, base64 -> token. — Leçon : parser le header (`struct.unpack`), appliquer XOR puis pipelines d'archives connus.
- **Triage rapide de fichier** — grep / Strings (sec-fortress) : `grep -r "<FLAG>"` et `strings file | grep -i flag` suffisent quand le flag est en clair/dans un inode décompressé. — Leçon : toujours `strings`+`grep` avant tools lourds.

## Steganography
- **stegsnow (texte)** — Silent Whispers I (100) : `hexdump` d'abord (confirmer texte), puis `stegsnow -C fichier` (l'option `-C` décompresse). — Leçon : stegsnow sur tout `.txt` à espacement suspect.
- **stegsnow → base64 → ZIP chiffré** — Silent Whispers II (200) : `stegsnow -C` donne du base64 -> `base64 -d` -> ZIP protégé -> casser avec `fcrackzip -u -D -p rockyou.txt` (ou `zip2john`+john). — Leçon : chaîne stego->encodage->archive->crack.
- **stegsnow + réseau → OpenSSL AES-CBC "Salted"** — Silent Whispers III (500) : `information_III.txt` + `traffic.pcapng` ; stegsnow sur le txt, mot de passe/clé récupéré dans le pcap (HTTP), puis `openssl enc -d -aes-256-cbc` (header `Salted__`). — Leçon : croiser artefact stego et capture réseau pour la clé.
- **Audio Morse → casse + ROT13 + base64** — Star Drums (200) : WAV -> Morse (Audacity) -> texte UPPERCASE (perte de casse) ; deviner la casse d'origine, ROT13, puis base64. — Leçon : Morse moderne (mélodies/tambours) ; UPPERCASE = lever l'ambiguïté base64 par heuristique.
- **LSB alpha PNG + Vigenère à avance de clé** — Adinkra Echoes (200) : PNG ; `zsteg`/`exiftool`/`binwalk`/`stegoveritas` ; LSB du canal alpha encode du texte, puis Vigenère où l'index de clé avance sur les caractères pertinents. — Leçon : tester tous les canaux/bits (RGBA) avec `zsteg -a`; recaler la clé Vigenère.
- **PRNG seed fixe + LSB canal G + XOR répétitif** — Elmina Shadows (200) : `Shadow remembers its name: ELMINA` (commentaire ZIP) = passphrase ; cover générée par PRNG seed 42, données en LSB du canal vert, XOR à offset répétitif. — Leçon : recréer le cover PRNG (seed) pour isoler le delta, puis XOR.
- **Passphrase dans commentaire ZIP → steghide** — variante Elmina : le commentaire ZIP (`zipinfo`/`unzip -z`) livre le mot de passe `steghide`. — Leçon : lire commentaires/metadata d'archives avant extraction.
- **zsteg LSB + ROT7** — Baobab Whispers (150) : `zsteg` révèle du texte caché (LSB), puis ROT7 pour l'lisible. — Leçon : tester `zsteg` en premier sur PNG, puis ROT-n.
- **steghide/steghide-crack + WAV + ROT47** — Sentinnelle (sec-fortress) : `steghide extract` (ou `stegseek`+rockyou pour la passphrase), récupère un WAV, données en ROT47. — Leçon : `stegseek` pour brute la passphrase steghide ; ROT47 sur ASCII imprimable.
- **Snow stego + CyberChef magic** — Read Me Please (sec-fortress) : fichier avec `snow` (espaces/tabs), extraire, puis CyberChef "Magic"/bouton baguette pour détecter les encodages. — Leçon : `snow -C` (compression) pour texte blanc-sur-blanc.

## Mobile
- **APK = ZIP, flag en clair dans `resources.arsc`** — App Peek (100) : `unzip` l'APK, `strings resources.arsc | grep -i ecowas` suffit si le flag est stocké en ressource. — Leçon : dézipper et `strings`/`grep` sur `.arsc`, `.xml`, `assets/`.
- **Stager Metasploit + creds en clair dans `classes.dex`** — Obscura (100) : APK 3 fichiers, package `com.metasploit.stage` (payload Meterpreter/stager) ; logique dans `classes.dex`, contient user/pass base64 et cible `http://labs.ecowasctf.com.gh:5003/` ; utiliser les creds sur le backend pour le flag. — Leçon : `jadx`/`apktool`/`strings classes.dex` ; un stager cache ses C2/creds en clair.

## OSINT
- **API Wayback CDX pour page disparue** — Golden Jubilee (100) : `web.archive.org/cdx/search/cdx?url=ecowas.int&output=json&from=1990&to=2002` ; identifier la 1re capture (~2001-02-02) et son contenu (dernière mise à jour de la page). — Leçon : CDX API = historique complet d'une URL ; filtrer par plage de dates.
- **what3words → coordonnées DMS** — Approfondir (100) : 3 mots (`afterschool.buffets.rebuffed`) -> what3words donne lat/lon (ex. 9.04195°N 7.524997°E) -> convertir en DMS `9°2'31"N 7°31'30"E`. — Leçon : what3words = grille 3m ; toujours convertir au format demandé.

## Misc
- **Morse "talking drums"** — Talkative (50) : signal/texte en Morse (mélodie de tambour) -> décoder `.-` -> texte. — Leçon : Morse classique, mais encodé en audio/rythme.
- **Chaîne Base64→Base85→Hex→Base32→inversion** — Abnormal Chain (100) : enchaîner chaque décodage détecté (`=`, `0x`, alphabet Base85) puis inverser la chaîne finale. — Leçon : suivre les signatures d'encodage ; l'inversion est une étape à part.
- **Reconstruction de mot de passe par OSINT** — SEE (150) : email/HTML source -> indices (chiffres romains, `~`, "team token" + année milestone + symbole) -> recomposer le mot de passe exact. — Leçon : croiser les indices trouvés (commentaires HTML, RFC) pour reconstruire un secret.
- **Token embarqué dans WAV RIFF (chunk custom + XOR)** — Kora Strings (200) : WAV contient un chunk custom de données obfusquées (XOR 0x5B) -> extraire le chunk avec `wave`/numpy, XOR, décoder. — Leçon : parser les chunks RIFF (`LIST`/`INFO`/custom), tester XOR de clé unique.
- **Shell distant + exécution de fichier flag** — Unix Master (sec-fortress) : `nc host port` donne un shell ; le flag se lit/exécute via `./flag.txt` (binaire ou script non lisible directement). — Leçon : `ls -la` + `file` ; exécuter le flag s'il n'est pas lisible.

## Outils récurrents
- Encodage : CyberChef (Magic/baguette, ROT13/ROT47/ROT8000, base64/85/32/58, hex, URL), `base64 -d`, `xxd`/`hexdump -C`, `python3 -c` (bytes.fromhex, encode/décode).
- Stégo : `zsteg -a`, `steghide`/`stegseek`, `stegsnow -C`, `binwalk -e`, `exiftool`, `stegoveritas`, Audacity (Morse/spectro).
- Forensics/fichiers : `file`, `strings | grep -i`, `scapy`/`tshark` (pcap/ARP), `struct.unpack` (headers custom), `wave`+`numpy` (audio).
- Crypto : SageMath (`iroot`, `small_roots`, lattices LLL/`fpylll`), `pycryptodome`, scripts ECDSA (nonce reuse/HNP).
- Reverse : `otool -tV` (Mach-O), `ghidra`, `objdump -d` (ELF), `upx -d`, `jadx`/`apktool` (APK), `capstone`.
- Web : `curl -H` (XFF/Accept-Language), Burp, `gobuster`/`ffuf`, décodage cookies/routes base64.
- Réseau mobile/cible : `nc host port`, `unzip` APK + `strings resources.arsc`/`classes.dex`.
