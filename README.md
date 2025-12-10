# Meme generator v Dockerju

Enostavna spletna aplikacija za ustvarjanje memov. Uporabnik nalozi sliko, vnese zgornje in spodnje besedilo in prejme generiran meme v klasicnem formatu (top text / bottom text).

## Tehnologije

- Python
- Flask
- Pillow
- Docker (osnovna slika python:3.12-slim)

## Potek obdelave

1. Uporabnik v brskalniku odpre stran `/` in vidi obrazec.
2. Preko obrazca nalaga sliko in vnese zgornje in spodnje besedilo.
3. Strelez Flask prejme datoteko in podatke na poti `/generate`.
4. Slika se zacasa shrani v mapo `static/generated`.
5. Funkcija `generate_meme` z uporabo Pillow doda besedilo na sliko.
6. Nova slika se shrani v mapi `static/generated`.
7. Stran ponovno izpise obrazec in prikaze generiran meme.

## Zagon z Dockerjem

Gradnja slike:

```bash
docker build -t meme-generator .
