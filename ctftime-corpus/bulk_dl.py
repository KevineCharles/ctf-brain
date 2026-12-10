#!/usr/bin/env python3
import re, json, time, os, sys, random
import requests
from bs4 import BeautifulSoup

BASE = "https://ctftime.org"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
OUT = "/home/kevine/ctf/ctftime-corpus"
BODY = os.path.join(OUT, "bodies")
LOG = os.path.join(OUT, "dl.log")
os.makedirs(BODY, exist_ok=True)

S = requests.Session(); S.headers.update({"User-Agent": UA})
idx = json.load(open(os.path.join(OUT, "index_full.json")))

def log(*a):
    with open(LOG, "a") as f:
        f.write(time.strftime("%Y-%m-%d %H:%M:%S ") + " ".join(str(x) for x in a) + "\n")

log("START bulk download, total", len(idx))
n_ok = n_skip = n_err = 0
for w in idx:
    wid = w["id"]
    fp = os.path.join(BODY, wid + ".txt")
    if os.path.exists(fp) and os.path.getsize(fp) > 50:
        n_skip += 1; continue
    for attempt in range(3):
        try:
            r = S.get(f"{BASE}/writeup/{wid}", timeout=30)
            if r.status_code == 200:
                txt = BeautifulSoup(r.text, "html.parser").get_text("\n", strip=True)
                with open(fp, "w") as f:
                    f.write(txt)
                n_ok += 1
                break
            elif r.status_code == 404:
                with open(fp, "w") as f: f.write("<<404>>")
                n_err += 1; break
            else:
                time.sleep(2 * (attempt + 1))
        except Exception as e:
            time.sleep(2 * (attempt + 1))
    if (n_ok + n_err) % 100 == 0:
        log(f"progress ok={n_ok} skip={n_skip} err={n_err} last={wid}")
    time.sleep(0.55 + random.random() * 0.25)
log(f"STOP ok={n_ok} skip={n_skip} err={n_err}")
print(f"DONE ok={n_ok} skip={n_skip} err={n_err}")
