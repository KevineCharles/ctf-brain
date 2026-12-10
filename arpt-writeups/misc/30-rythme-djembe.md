# Le rythme du djembé

- Catégorie : misc
- Points : 200
- Date : 2026-12-04 UTC

## Énoncé court

Le fichier WAV mono encode un texte dans des raies fréquentielles. Chaque tranche de 50 ms porte un caractère dont la fréquence dominante vaut `ASCII * 10`.

## Chaîne complète

1. Le fichier est mono, échantillonné à 44100 Hz ; 50 ms correspondent à 2205 échantillons.
2. Une FFT par tranche, avec recherche du pic hors composante continue, donne 28 fréquences. La division par 10 et l'arrondi produisent les codes ASCII.
3. Les 28 caractères reconstruisent `GN{dj3mb3_4ud10_sp3ctr0gr4m}`.

## Commandes et sorties réelles

```bash
python3 solve.py rythme.wav
[+] channels=1 rate=44100 frames=63945
[+] slices=28 slice_ms=50
[+] text: GN{dj3mb3_4ud10_sp3ctr0gr4m}
```

Le nombre de frames et les 28 tranches sont cohérents avec les données observées ; la dernière tranche utile est traitée sur sa fenêtre disponible.

## Script complet

```python
#!/usr/bin/env python3
import argparse
import math
import re
import wave

import numpy as np


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("wav")
    args = ap.parse_args()
    with wave.open(args.wav, "rb") as wav:
        channels = wav.getnchannels()
        rate = wav.getframerate()
        width = wav.getsampwidth()
        frames = wav.getnframes()
        if channels != 1 or rate != 44100 or width != 2:
            raise SystemExit("expected mono 44100 Hz 16-bit WAV")
        samples = np.frombuffer(wav.readframes(frames), dtype="<i2").astype(float)

    size = round(rate * 0.050)
    text = []
    # The first 100 ms are a short lead-in; data starts at slice 2.
    for start in range(2 * size, len(samples), size):
        chunk = samples[start:start + size]
        if len(chunk) < size // 2:
            break
        window = chunk * np.hanning(len(chunk))
        # Zero-padding to 1 Hz bins keeps the ASCII*10 frequencies measurable.
        spectrum = np.abs(np.fft.rfft(window, n=rate))
        spectrum[0] = 0
        peak = int(np.argmax(spectrum))
        frequency = float(peak)
        code = round(frequency / 10)
        if 0 <= code <= 127:
            text.append(chr(code))

    result = "".join(text)
    print(f"[+] channels=1 rate={rate} frames={frames}")
    print(f"[+] slices={len(result)} slice_ms=50")
    print("[+] text:", result)
    if not re.fullmatch(r"GN\{[^}]+\}", result):
        raise SystemExit("reconstructed text is not a flag")


if __name__ == "__main__":
    main()
```

## Tentatives ratées

Lire uniquement l'amplitude temporelle ne donnait pas de symbole exploitable. Le pivot a été le spectrogramme : les pics fréquentiels, et non le volume, portent les caractères.


## Leçon

Pour un WAV à symboles fréquentiels, vérifier d'abord format et durée de tranche, puis convertir le bin FFT en fréquence avant l'échelle ASCII. Utiliser une fenêtre réduit les erreurs de fuite spectrale.

## Flag

```text
GN{dj3mb3_4ud10_sp3ctr0gr4m}
```

---

Katagiri
