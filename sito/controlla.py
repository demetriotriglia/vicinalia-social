#!/usr/bin/env python3
"""Controlla titolo e descrizione dei post in sito/post.json con le stesse misure del sito.

Si lancia prima di ogni push: python3 sito/controlla.py
Esce con 1 e dice cosa non va se un post resterebbe fermo sul sito. I caratteri si contano qui, non a occhio.
"""
import json
import re
import sys
from pathlib import Path

TITOLO_MAX = 90
TITOLO_GOOGLE_MAX = 60
DESCRIZIONE_MIN = 70
DESCRIZIONE_MAX = 155
# I post usciti prima di questa data sono sul sito da prima della regola e non si rileggono
DAL = "2026-12-15"


def una_riga(testo):
    return re.sub(r"\s+", " ", testo).strip() if isinstance(testo, str) else ""


def tagliato(testo):
    return testo.endswith("...") or testo.endswith("…")


def problemi(post):
    titolo = una_riga(post.get("titolo"))
    google = una_riga(post.get("titolo_google")) or titolo
    descrizione = una_riga(post.get("descrizione"))
    esito = []
    if not titolo:
        esito.append("manca il titolo")
    elif len(titolo) > TITOLO_MAX:
        esito.append(f"titolo di {len(titolo)} caratteri, massimo {TITOLO_MAX}")
    elif len(google) > TITOLO_GOOGLE_MAX:
        campo = "titolo_google" if una_riga(post.get("titolo_google")) else "titolo (senza titolo_google)"
        esito.append(f"{campo} di {len(google)} caratteri, massimo {TITOLO_GOOGLE_MAX}")
    if tagliato(titolo) or tagliato(google):
        esito.append("titolo che finisce con i puntini")
    if not descrizione:
        esito.append("manca la descrizione")
    elif not DESCRIZIONE_MIN <= len(descrizione) <= DESCRIZIONE_MAX:
        esito.append(f"descrizione di {len(descrizione)} caratteri, da {DESCRIZIONE_MIN} a {DESCRIZIONE_MAX}")
    if tagliato(descrizione):
        esito.append("descrizione che finisce con i puntini")
    if re.search("[–—]", titolo + google + descrizione):
        esito.append("trattino lungo nel titolo o nella descrizione")
    return esito


def problemi_inglese(en):
    """Blocco "en": stesse misure, e un testo da pagina web, senza le parti che servono solo su Instagram."""
    esito = problemi(en)
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", str(en.get("slug", ""))):
        esito.append("slug mancante o non valido")
    if not re.fullmatch(r"sito/[a-z0-9-]+\.jpg", str(en.get("immagine", ""))) or not (Path(__file__).parent.parent / en["immagine"]).is_file():
        esito.append("immagine JPEG mancante in sito/")
    testo = str(en.get("testo", ""))
    if not testo.strip():
        esito.append("manca il testo")
    if re.search(r"link in bio|(?:^|\s)#[A-Za-z]|^Sources?:", testo, re.IGNORECASE | re.MULTILINE):
        esito.append('nel testo restano "link in bio", hashtag o le fonti, che vanno nel campo "fonti"')
    if re.search("[–—]", testo):
        esito.append("trattino lungo nel testo")
    if not en.get("alt") or not en.get("fonti"):
        esito.append("mancano alt o fonti")
    return esito


def main():
    elenco = json.loads((Path(__file__).parent / "post.json").read_text(encoding="utf-8"))
    elenco = elenco["post"] if isinstance(elenco, dict) else elenco
    errori = []
    visti = {}
    for post in elenco:
        slug = post.get("slug", "?")
        if str(post.get("data", "")) >= DAL:
            errori += [f"{slug}: {p}" for p in problemi(post)]
        inglese = post.get("en")
        if inglese is not None:
            errori += [f"{slug} (inglese): {p}" for p in problemi_inglese(inglese)]
        for lingua, versione in (("it", post), ("en", inglese or {})):
            for campo in ("titolo", "titolo_google", "descrizione", *(("slug",) if lingua == "en" else ())):
                valore = una_riga(versione.get(campo)).lower()
                if not valore:
                    continue
                if (lingua, campo, valore) in visti:
                    errori.append(f"{slug} ({lingua}): {campo} uguale a quello di {visti[(lingua, campo, valore)]}")
                visti[(lingua, campo, valore)] = slug
    if errori:
        print("Post che resterebbero fermi sul sito:")
        for riga in errori:
            print("  " + riga)
        return 1
    print("Titoli e descrizioni a posto.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
