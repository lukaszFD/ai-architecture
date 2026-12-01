#!/usr/bin/env python3
"""Generate fictional test contracts from the Wielbladex contract template.

Usage (from the homework/ directory):
    python3 dane-testowe/generuj_umowy.py <path to wielbladex_umowa_wzor.docx>

All people and data are fictional. The script only fills the placeholders that
scripts/dane_z_umowy.py reads (participant, trip, dates, minimum group size)
and, for one variant, removes § 8 (date shift) to simulate an older contract.
"""
import re
import sys
import zipfile
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent

# Each variant: output file name, participant line, trip, start, end, days, min group, keep § 8
VARIANTS = [
    ("umowa_Wielbladek_Rowerem_przez_Afryke_v2.docx",
     "Pani Janina Wielbłądek", "Rowerem przez Afrykę", "10.02.2027", "30.03.2027", 49, 8, True),
    ("umowa_Nowicka_Afryka_w_obiektywie_v2.docx",
     "Pani Ewa Nowicka", "Afryka w obiektywie", "03.07.2027", "14.07.2027", 12, 6, True),
    ("umowa_Kowalczyk_Serengeti_v1_bez_par8.docx",
     "Pan Marek Kowalczyk", "Z plecakiem w Serengeti", "12.06.2027", "21.06.2027", 10, 6, False),
]

PARA_RE = re.compile(r"<w:p[ >].*?</w:p>", re.S)
TEXT_RE = re.compile(r"<w:t[^>]*>([^<]*)</w:t>")


def para_text(p):
    return "".join(TEXT_RE.findall(p))


def fill(xml, participant, trip, start, end, days, min_group, keep_par8):
    paras = PARA_RE.findall(xml)
    participant_done = False
    in_par8 = False
    for p in paras:
        t = para_text(p)
        new = p
        if t == "[imię i nazwisko]" and not participant_done:
            # first occurrence = PODRÓŻNY section; signature line stays generic
            new = p.replace("[imię i nazwisko]", participant)
            participant_done = True
        elif t.startswith("[Rowerem przez Afrykę /"):
            new = TEXT_RE.sub(lambda m: m.group(0).replace(m.group(1), trip), p, count=1)
        elif "[nazwa imprezy]" in t:
            new = p.replace("[nazwa imprezy]", trip)
        elif t.startswith("[dd.mm.rrrr]"):
            new = p.replace("[dd.mm.rrrr]", start, 1).replace("[dd.mm.rrrr]", end, 1)
            new = new.replace("[liczba]", str(days), 1)
        elif "minimalna liczba uczestników:" in t:
            new = p.replace("[liczba]", str(min_group), 1)
        elif t.startswith("długość: [liczba] dni"):
            new = p.replace("[liczba]", str(days), 1)

        if not keep_par8:
            if t.startswith("§ 8"):
                in_par8 = True
            if in_par8:
                new = ""
                if t.startswith("Termin Imprezy można przesunąć tylko raz"):
                    in_par8 = False
        if new != p:
            xml = xml.replace(p, new, 1)
    return xml


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    template = Path(sys.argv[1])
    for name, *data in VARIANTS:
        with zipfile.ZipFile(template) as src:
            xml = src.read("word/document.xml").decode("utf-8")
            out = OUT_DIR / name
            with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as dst:
                for item in src.infolist():
                    if item.filename == "word/document.xml":
                        dst.writestr(item, fill(xml, *data).encode("utf-8"))
                    else:
                        dst.writestr(item, src.read(item.filename))
        print(f"saved {out.name}")


if __name__ == "__main__":
    main()
