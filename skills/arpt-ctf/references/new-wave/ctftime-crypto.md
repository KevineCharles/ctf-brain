# CTFtime — Crypto (échantillon distillé du corpus 39k)
> 29 write-ups crypto lus (IDs de sample_crypto.txt). Aucun flag/secret recopié : remplacés par <FLAG>.
> Densité > verbosité. Chaque entrée = primitive concrète + piège + leçon.

## RSA / factorisation
- **Fermat (primes proches)** — Cyber Cooperative CTF / Eve and The Thousand Keys : `a=isqrt(n)+1`, incrémenter `a` jusqu'à `(a²-n)` carré parfait, alors `p=a±b`.
  - Ici 1000 clés SSH publiques : sonder d'abord `ssh -i pub -o BatchMode=yes` (étape "offer public key") pour isoler LA clé autorisée, factoriser elle seule (pas les 1000).
  - Reconstruire la privée : `RSA.construct((n,e,d))` avec `d=inverse(e,(p-1)(q-1))`. Leçon : filtrer par oracle d'auth *avant* de factoriser.
- **Somme de deux carrés / identité Brahmagupta–Fibonacci** — nullcon HackIM 2023 / Euclidean RSA : `n=a²+b²=c²+d²` -> `ps=ac+bd`, `pt=ad-bc`, `p=gcd(ps,pt)`, `q=n/p`. — Leçon : toute écriture de `n` en deux sommes de carrés trahit la factorisation.
- **Génération de premiers faible (LCG tronqué)** — Google CTF 2020 / chunk norris : `p` = concat de `s, a·s, a²·s… (mod 2^64)`, `s=a·s%2^64`.
  - Récupérer `s1·s2` par MSB (`n//2^1920`) et LSB (`(n%2^64)·inverse(a^30,2^64)`) -> 2-3 candidats -> `factordb` pour split -> `get_prime(s1)*get_prime(s2)`.
  - Leçon : structure répétitive d'un premier = réduire un problème 1024 bits à un nombre de 128 bits.
- **Fuite de `d` et `phi` -> quadratique** — HackTM 2023 / d-phi-enc : `e·d-1=k·phi` et `phi=n-(p+q)+1` -> équation en `(p+q)`.
  - Résoudre le second degré sur les entiers pour `s=p+q`, puis `p,q` racines de `x²-sx+n`. Leçon : deux relations liant `d`/`phi`/`n` se combinent en quadratique.
- **RSA multi-premiers à petits facteurs** — corCTF 2021 / 4096 : 128 premiers petits -> `phi=Π(p_i-1)`, `d=inverse(e,phi)` directement. — Leçon : multiprime ne protège pas si chaque facteur est trop petit.
- **RSA textbook homomorphe (chosen-plaintext)** — XeroCTF 2022 / Ugupugu : service `/encrypt`,`/decrypt` sans padding qui refuse de déchiffrer le flag.
  - Multiplier `c_flag` par `encrypt(2)` -> déchiffrer -> diviser par 2 mod `n`. Confirmer no-padding : `enc("\x00")==0`, `enc("\x01")==1`.
  - Leçon : déchiffrement partiel + homomorphisme multiplicatif `E(m1·m2)=c1·c2` = contournement du filtre ; padding obligatoire.
- **Gröbner + Coppersmith (petites racines sur composite)** — RuCTF 2023 / solaris : chiffrement par matrices semblables `C=A⁻¹·diag(m,r…)·A`.
  - `trace(C^i)=m^i+Σrᵢ^i` (i=1..n) = n équations ; `Ideal(pols).groebner_basis()` -> polynôme univarié degré n ; `small_roots(X=2^256,epsilon=0.05)` récupère `m` car `m^n<N`.
  - Leçon : traces/similarité = invariants exploitables ; Coppersmith sur polynôme résiduel quand racine < N^(1/deg).

## Symétrique / oracles
- **Padding oracle CBC** — b01lers CTF / Unlucky Strike : oracle oui/non sur validité du padding -> déchiffrement octet par octet en forgeant IV/bloc précédent (`c'=iv[j]^guess^pad`, ~256 req/octet). — Leçon : toute distinction "padding invalid" = oracle complet.
- **Récupération d'IV AES-CBC** — TMUCTF 2021 / 435! : IV non fourni mais recoverable avec un bloc clair : `P1=C0^D(C1)` donc `IV=P_known^D(C1)`. — Leçon : l'IV n'est pas secret ; un bloc clair connu le reconstruit.
- **Détection ECB vs CBC (oracle de mode)** — CSAW 2020 / modus_operandi : envoyer 64 `'a'` ; `cipher[:16]==cipher[16:32]` => ECB sinon CBC.
  - Répondre ECB=0/CBC=1 128 fois, grouper par 8 bits -> `chr(int(bits,2))` = flag. Leçon : blocs identiques = ECB ; les bits de réponse peuvent encoder le secret.
- **Réutilisation de keystream RC4** — SEETF 2023 / BabyRC4 : RC4 sans IV, même clé pour `enc(flag)` et `enc(b'a'*36)` -> `keystream=c1^known`, `flag=c0^keystream` (flag retourné `[::-1]`). — Leçon : stream cipher sans nonce = two-time pad.
- **Identification de stream cipher par métadonnées** — DefCamp 2020 / bro64 : ciphertext non multiple d'un bloc => stream ; nonce base64 + clé 256 bits -> essayer `ChaCha20.new(key=…,nonce=…).decrypt(ct)` (puis Salsa20). — Leçon : longueurs + format nonce/clé = fingerprint du cipher.
- **ECB : échange/réordonnancement de blocs** — transversal : sans padding liant les blocs, ECB permet de déplacer un bloc chiffré entre positions/cookies (cut-and-paste). — Leçon : ECB = chaque bloc indépendant ; tester réinjection de blocs d'un ciphertext à un autre.

## PRNG / stream
- **PRNG de mauvaise qualité pour clé AES** — Kashi CTF 2025 / Random-Inator : clé AES dérivée d'un PRNG faible -> prédire/répliquer la sortie et déchiffrer sans toucher AES. — Leçon : auditer la source d'aléa avant le cipher ; `random` Python ≠ CSPRNG.
- **Classification statistique de fonction booléenne** — BlueHens 2021 / Guessing Game : distinguer `and/or/xor` sur des octets via comptage `bytes≥0x80` (`and`↑ valeurs basses, `or`↑ hautes, `xor` intermédiaire). — Leçon : opérations booléennes = distributions distinctes, seuils calibrés suffisent.
- **Récupération d'état LCG** — L3akCTF 2026 / BabyLCG : à partir de sorties consécutives `x_i`, poser `t_i=x_{i+1}-x_i` puis `m=gcd(t_{i+1}t_{i-1}-t_i², …)`, retrouver `a=(x_2-x_1)·inv(x_1-x_0) mod m`, `b`, prédire le reste. — Leçon : LCG = linéaire, quelques sorties suffisent à reconstruire les paramètres, inutile de brute-forcer la graine.

## ECC / ECDSA / DH
- **Pohlig–Hellman + Pollard rho (DLP, ordre friable)** — Nullcon Berlin 2025 / Field trip : DH dans `GF(2^224)`, ordre `2^224-1` se factorise.
  - Par petit facteur `pᵢ` : `A^(N/pᵢ)=(g^(N/pᵢ))^(a mod pᵢ)` -> brute ou `discrete_log` ; gros facteur `~3.5e14` -> Pollard rho (Floyd tortue/lièvre) ; CRT recompose `a` ; `K=B^a`, `sha256` -> AES-ECB.
  - Leçon : ordre lisse = Pohlig–Hellman ; factoriser l'ordre *avant* de déclarer un DLP "impossible".
- **Récupération de courbe / rational map** — TetCTF 2022 / algebra : reconstruire la courbe, ou plus court : trouver une application rationnelle vers `GF(p)`. — Leçon : addition de points custom qui fuit la structure -> chercher un morphisme plutôt qu'un DLP générique.

## Lattice / Z3
- **Z3 pour inverser un hash custom** — HTB Cyber Apocalypse 2022 / Memory Acceleration : inverser `phash` (rotations/shifts/XOR) en modélisant octet par octet (`BitVec`), brute-forcer une clé partielle (`key1`) puis laisser z3 résoudre `key2`.
  - Leçon : fonctions bit-à-bit réversibles = solveur SMT ; "brute une moitié, z3 le reste". Réutiliser `small_roots`/LLL (sage) pour les variantes Coppersmith.
- **Coppersmith via petit exposant / racine < N^(1/d)** — transversal (cf. solaris) : construire un polynôme dont la racine est petite modulo un facteur inconnu de `N`, puis `small_roots` ; sans LLL, modéliser la contrainte dans z3 quand le domaine reste fini. — Leçon : dès qu'une inconnue est "petite" face au module, penser lattice/Coppersmith avant brute-force.

## Encodages / autres
- **Vigenère + known-plaintext (crib)** — LA CTF 2024 / valentines-day : clé 161 car., première phrase fournie -> `key[i]=(ct[i]-pt[i]) mod 26` sur les lettres, padder la clé répétée, déchiffrer. — Leçon : crib suffisant pour reconstruire une clé répétée partielle.
- **Substitution monoalphabétique (fréquence + manuel)** — Securebug 2021 / The Code : compter les symboles (fréquents = E/S), substituer, repérer `FLAGIS`. — Leçon : fréquences + mots probables ; pas d'outil requis.
- **Chaîne arithmétique inversible** — 1337UP / Keyless : `a=2c+10; b=(a^42)+5; c=b*3-7; out=c^23` -> inverser dans l'ordre exact `c^23; (c+7)//3; (c-5)^42; (c-10)//2`. — Leçon : transformation bijective = défaire opération par opération, ordre + divisions entières.
- **XOR clé connue/répétée (crib de flag)** — DarkCTF / haxXor + WolvCTF 2024 / yORs Truly : `key=ct XOR known_prefix` (`<FLAG_FORMAT>{` connu d'après le format), étendre/répéter la clé, XOR tout. — Leçon : XOR symétrique : connaître un préfixe = connaître la clé sur ce préfixe.
- **XOR multi-octets révélé par octets nuls** — DefCamp 2020 / why-xor : ciphertext commençant par `\x00\x00\x00` -> clé = `ctf` (car `ctf^ctf=0`) -> XOR répété. — Leçon : les zéros du ciphertext révèlent le keystream.
- **Inférence de modulus par longueur base64** — XeroCTF / Ugupugu : base64 -> 256 octets = 2048 bits => RSA-2048 avant même de voir `n`. — Leçon : taille du blob = taille de clé probable.
- **Bit-packing uint16 + lookup dictionnaire** — BYUCTF 2022 / The Most Worthy Distinction of Pain : deux octets combinés `(b0<<8)+b1` = n° de ligne dans un dictionnaire.
  - Inverser : octet pair = `n>>8`, octet impair = `n-(pair<<8)`. Leçon : encodage par index/ligne -> inverser l'arithmétique, séparer les octets.
- **Réutilisation d'une collision MD5** — Affinity CTF / Collision Course : fichiers `corkami/collisions` + `echo AFFCTF >> f1 f2` -> hash restent égaux (append après le bloc de collision). — Leçon : collisions MD5 = fichiers préfaits ; concaténation symétrique préserve l'égalité.
- **Bits -> ASCII (oracle 1 bit/question)** — CSAW / modus_operandi : accumuler 128 réponses binaires, grouper par 8, `chr(int(bits,2))`. — Leçon : canaux 1-bit accumulés = message complet.
- **Encodages en couches (base64×n / hex)** — transversal : reconnaître `=`/charset b64 -> `base64 -d` en boucle puis `xxd -r -p` ; automatiser via CyberChef "Magic". — Leçon : itérer le décodage jusqu'au clair lisible.

## Outils récurrents
- **sage** : `Zmod`, `MatrixSpace`, `PolynomialRing`, `.groebner_basis()`, `.small_roots(X,epsilon)`, `.univariate_polynomial()`, `discrete_log`.
- **pycryptodome** : `Crypto.Util.number` (`inverse,bytes_to_long,long_to_bytes,getPrime`), `Crypto.PublicKey.RSA.construct`, `Crypto.Cipher` (`AES MODE_ECB/CBC`, `ChaCha20`, `Salsa20`).
- **z3** : `BitVec`/`Solver` pour inverser des mélanges de bits ; **sympy/gmpy2** : `isqrt`, `is_prime`, `next_prime` ; **primefac** pour factoriser.
- **factordb.com** : réflexe n°1 sur tout `n`/ordre de groupe avant d'attaquer ; **pwntools** `remote`, **requests** pour services ; **CyberChef (Magic)** pour encodages en couches.
- **SSH** : `ssh -i pub -o BatchMode=yes` (offre la clé, révèle la valide) ; `serialization.load_ssh_public_key` pour extraire `n,e`.
- **crypto classique** : script padding-oracle CBC, Pohlig–Hellman + Pollard rho, Coppersmith/`small_roots`, Fermat `isqrt`, collisions de corkami.
- **Réflexes d'entrée** : factoriser/`factordb` d'abord ; tester no-padding via `E(0)=0,E(1)=1` ; mesurer longueur de blob pour déduire la taille de clé ; vérifier les zéros du ciphertext (keystream) ; détecter le mode par blocs répétés.
- **Priorités quand on est bloqué** : (1) factoriser `n`/ordre (`factordb`, Fermat, structure) ; (2) identifier le schéma exact (padding, nonce, IV, mode) ; (3) chercher un oracle (padding/auth/timing/1-bit) ; (4) modéliser en z3/sage si contraintes bit-à-bit ; (5) crib/known-plaintext avant tout brute-force.
- **Anti-pattern à éviter** : attaquer le cipher (AES/ChaCha) quand le vrai défaut est l'aléa, la clé textuelle courte, l'absence de nonce/IV, ou un RSA textbook — toujours remonter à la primitive faible en amont.
