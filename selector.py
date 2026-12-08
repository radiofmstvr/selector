"""Vytiahne z PRS Word dokumentu zoznam skladieb.

Pouzitie:
    python selector.py "D:\\_relacie\\selector\\1321\\1321_ PRS 2026.docx"

Vystup (vypise sa a zaroven ulozi ako .txt vedla .docx):
    1. skladby s cislom v TRACK #   ->  composer - label
    2. skladby s TRACK # AFTER DARK ->  artist<TAB>title<TAB>composer<TAB>label
"""
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def cell_text(cell):
    # bunka moze mat viac odstavcov -> spojime ich medzerou
    paragraphs = ("".join(t.text or "" for t in p.iter(W + "t")) for p in cell.iter(W + "p"))
    return " ".join(p.strip() for p in paragraphs if p.strip())


def norm_key(key):
    # "TRACK #" / "Track#" / "TRACK  #" -> "TRACK#"
    return "".join(key.split()).upper()


def read_tracks(docx_path):
    with zipfile.ZipFile(docx_path) as z:
        root = ET.fromstring(z.read("word/document.xml"))

    # kazda skladba je samostatna tabulka s riadkami "POLE | HODNOTA"
    for tbl in root.iter(W + "tbl"):
        track = {}
        for row in tbl.findall(W + "tr"):
            cells = row.findall(W + "tc")
            if len(cells) >= 2:
                track[norm_key(cell_text(cells[0]))] = cell_text(cells[1])
        if "TRACK#" in track:
            yield track


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    docx_path = Path(sys.argv[1])
    numbered, after_dark = [], []

    for t in read_tracks(docx_path):
        track_no = t.get("TRACK#", "").strip().upper()
        if track_no.isdigit():
            numbered.append(f"{t.get('COMPOSER', '')} - {t.get('LABEL', '')}")
        elif track_no == "AFTER DARK":
            after_dark.append("\t".join(
                t.get(k, "") for k in ("ARTIST", "TITLE", "COMPOSER", "LABEL")
            ))

    output = "\n".join(numbered) + "\n\nAFTER DARK\n\n" + "\n".join(after_dark) + "\n"

    out_path = docx_path.with_name(docx_path.stem + "_selector.txt")
    out_path.write_text(output, encoding="utf-8")

    sys.stdout.reconfigure(encoding="utf-8")
    print(output)
    print(f"[{len(numbered)} skladieb + {len(after_dark)} AFTER DARK -> {out_path}]")


if __name__ == "__main__":
    main()
