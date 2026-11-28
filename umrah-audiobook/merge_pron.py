#!/usr/bin/env python3
"""Merge research/pron-*.tsv (the writers' additions) into pronunciations.tsv.

Entries already in pronunciations.tsv win; OVERRIDES settle conflicts between writers
(each chosen by checking Kokoro's en-gb phonemes). Run once after drafting."""
import glob, os
HERE = os.path.dirname(os.path.abspath(__file__))
OVERRIDES = {
    "isma'il": "Is-maa-yeel", "ji'ranah": "Jih-raa-nah", "shajarah": "Sha-jah-rah",
    "nisa'": "nee-saa", "dhul-hulayfah": "Zul Hu-lay-fah", "hudaybiyah": "Hu-day-bee-yah",
    "abu qubays": "Abu Ku-bays", "sa'y": "Sa-yee",
}
base_path = os.path.join(HERE, "pronunciations.tsv")
lines = open(base_path, encoding="utf-8").read().rstrip("\n").split("\n")
have = {l.split("\t")[0].lower() for l in lines if l and not l.startswith("#") and "\t" in l}
added = []
for f in sorted(glob.glob(os.path.join(HERE, "research", "pron-*.tsv"))):
    for l in open(f, encoding="utf-8"):
        l = l.rstrip("\n")
        if not l or l.startswith("#") or "\t" not in l:
            continue
        w, s = l.split("\t", 1)
        if w.lower() in have:
            continue
        have.add(w.lower())
        added.append((w, OVERRIDES.get(w.lower(), s)))
for k, v in OVERRIDES.items():
    if k not in {w.lower() for w, _ in added} and k not in {l.split("\t")[0].lower() for l in lines if "\t" in l}:
        added.append((k, v))
lines += ["", "# Umrah series additions (merged from research/pron-*.tsv)"] + [f"{w}\t{s}" for w, s in sorted(added, key=lambda p: p[0].lower())]
open(base_path, "w", encoding="utf-8").write("\n".join(lines) + "\n")
print(f"added {len(added)} entries")
