# Interception à Conakry

- **Catégorie** : Forensics
- **Points** : 150
- **Fichier** : `/home/Katagiri/arpt-ctf-challenge/24/conakry.pcap`

## L'énoncé

Une capture réseau contient une tentative de connexion suspecte. Je devais analyser le trafic (tshark/Wireshark) pour retrouver des identifiants en clair ou un payload exposant le flag.

## Ce que j'ai fait

### 1. Identification et aperçu du fichier

```
$ file conakry.pcap
conakry.pcap: pcap capture file, microsecond ts (little-endian) - version 2.4 (Ethernet, capture length 65535)
```

Petit fichier (932 octets), 5 paquets seulement.

### 2. Liste des paquets

```
$ tshark -r conakry.pcap
1   0.000000 192.168.1.10 → 192.168.1.1  HTTP 133 GET /index.html HTTP/1.1
2   0.000000 192.168.1.10 → 192.168.1.1  TCP 139 [TCP Retransmission] 54321 → 80 [PSH, ACK] Seq=1 Ack=1 Win=65535 Len=85
3   0.000000 192.168.1.10 → 192.168.1.1  TCP 243 [TCP Retransmission] 54321 → 80 [PSH, ACK] Seq=1 Ack=1 Win=65535 Len=189
4   0.000000 192.168.1.10 → 192.168.1.1  TCP 177 [TCP Retransmission] 54321 → 80 [PSH, ACK] Seq=1 Ack=1 Win=65535 Len=123
5   0.000000 192.168.1.10 → 192.168.1.1  TCP 136 [TCP Retransmission] 54321 → 80 [PSH, ACK] Seq=1 Ack=1 Win=65535 Len=82
```

Une seule conversation TCP (port 80, client `192.168.1.10:54321` vers serveur `192.168.1.1:80`). Les paquets 2 à 5 sont marqués "retransmission" par Wireshark (capture artificielle/fragmentée, probablement reconstituée à la main pour le challenge) mais portent en fait la suite de la requête HTTP, coupée en plusieurs segments.

### 3. Reconstruction du flux TCP complet

```
$ tshark -r conakry.pcap -q -z follow,tcp,ascii,0

===================================================================
Follow: tcp,ascii
Filter: tcp.stream eq 0
Node 0: 192.168.1.10:54321
Node 1: 192.168.1.1:80
79
GET /index.html HTTP/1.1
Host: portail-conakry.gn
User-Agent: Mozilla/5.0


6
/html>
104
urlencoded
Content-Length: 70

username=admin&password=GN{c0n4kry_pc4p_http_cr3ds_l34k}&remember=true
===================================================================
```

En suivant le flux TCP complet (et pas seulement le premier paquet HTTP détecté par tshark), j'ai reconstitué une requête POST de login vers `portail-conakry.gn` avec les credentials envoyés **en clair** (pas de TLS, formulaire `application/x-www-form-urlencoded`). Le champ `password` contenait directement le flag.


## Flag

```
GN{c0n4kry_pc4p_http_cr3ds_l34k}
```

## Ce que j'en retiens

- Le listing `tshark -r` ne montre que le premier paquet HTTP ; j'ai reconstitué le flux avec `-z follow,tcp,ascii,0` pour voir les octets coupés en plusieurs segments.
- Un formulaire de login en HTTP clair, c'est un credentials leak : je regarde `password=`, `Authorization:` et `Cookie:` dans le flux reconstruit.
- Même une capture minuscule (932 octets, 5 paquets) peut cacher un payload complet réparti sur plusieurs paquets.

---
*Write-up par Katagiri*
