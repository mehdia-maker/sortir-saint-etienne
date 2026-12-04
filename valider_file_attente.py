#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lit file_attente_propositions.csv, vérifie 4 critères, déplace vers
propositions_validees.csv (+ 00_INDEX_MAITRE.csv) ou propositions_rejetees.csv.

Usage : python valider_file_attente.py
"""
from __future__ import annotations

import csv
import re
import sys
import unicodedata
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

DIR = Path(__file__).resolve().parent
QUEUE = DIR / "file_attente_propositions.csv"
VALIDATED = DIR / "propositions_validees.csv"
REJECTED = DIR / "propositions_rejetees.csv"
INDEX = DIR / "00_INDEX_MAITRE.csv"
try:
    TZ = ZoneInfo("Europe/Paris")
except Exception:
    TZ = datetime.now().astimezone().tzinfo

QUEUE_FIELDS = [
    "ID_File", "Date_Soumission", "Nom", "Type", "Adresse", "Description",
    "Horaires", "Prix", "Public_Vise", "Lien_Source", "Nb_Participants", "Statut",
]
VALID_FIELDS = QUEUE_FIELDS + ["Date_Traitement", "Justification", "ID_Index"]
REJECT_FIELDS = QUEUE_FIELDS + ["Date_Traitement", "Raison"]

INDEX_FIELDS = [
    "ID", "Nom", "Categorie", "Sous_Categorie", "Tags", "Adresse", "Quartier",
    "Jours_Horaires", "Tarifs", "Offres_Speciales_Ville_Age_DE", "Type_Public",
    "Pct_Filles_Femmes", "Pct_Garcons_Hommes", "Pct_Enfants_Jeunes_Adultes_Seniors",
    "Source_Estimation_Public", "Contact", "Source_URL", "Plateforme_Source",
]

METRO_COMMUNES = {
    "saint-etienne", "saint etienne", "st etienne", "st-etienne",
    "saint-priest-en-jarez", "saint priest en jarez",
    "villars", "sorbiers", "la talaudiere", "la tour-en-jarez", "la tour en jarez",
    "l'etrat", "l etrat", "la fouillouse", "saint-genest-lerpt", "saint genest lerpt",
    "saint-heand", "saint heand", "saint-jean-bonnefonds", "saint jean bonnefonds",
    "saint-chamond", "l'horme", "l horme", "roche-la-moliere", "roche la moliere",
    "la ricamarie", "le chambon-feugerolles", "le chambon feugerolles",
    "firminy", "unieux", "fraisses", "andrezieux-boutheon", "andrezieux boutheon",
    "caloire", "cellieu", "chagnon", "saint-christo-en-jarez", "saint christo en jarez",
    "saint-paul-en-jarez", "saint paul en jarez", "saint-paul-en-cornillon",
    "saint-romain-en-jarez", "saint-maurice-en-gourgois", "fontanes", "fontanès",
    "valfleury", "la gimond", "saint-joseph", "saint-martin-la-plaine",
    "genilac", "farnay", "doizieux", "la valla-en-gier",
}

METRO_CP = {
    "42000", "42100", "42150", "42152", "42160", "42230", "42240", "42270",
    "42290", "42350", "42390", "42400", "42480", "42490", "42530", "42570",
    "42580", "42650", "42700", "42170",
}

ELSEWHERE = re.compile(
    r"\b(paris|lyon|marseille|toulouse|lille|nantes|bordeaux|strasbourg|"
    r"nice|montpellier|rennes|lille|grenoble(?!s)|roanne|clermont)\b",
    re.I,
)

URL_RE = re.compile(r"https?://[^\s<>\"')\]]+", re.I)


def fold(s: str) -> str:
    s = unicodedata.normalize("NFD", s or "")
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return s.lower().strip()


def now_str() -> str:
    return datetime.now(TZ).strftime("%Y-%m-%d %H:%M:%S")


def ensure_csv(path: Path, fields: list[str]) -> None:
    if path.exists() and path.stat().st_size > 0:
        return
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        csv.DictWriter(f, fieldnames=fields, delimiter=";").writeheader()


def read_csv(path: Path, fields: list[str] | None = None) -> tuple[list[str], list[dict]]:
    if not path.exists() or path.stat().st_size == 0:
        return (fields or []), []
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, delimiter=";")
        names = list(reader.fieldnames or fields or [])
        rows = [dict(r) for r in reader]
    return names, rows


def write_csv(path: Path, fields: list[str], rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter=";", extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") or "" for k in fields})


def append_csv(path: Path, fields: list[str], row: dict) -> None:
    ensure_csv(path, fields)
    with path.open("a", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter=";", extrasaction="ignore")
        w.writerow({k: row.get(k, "") or "" for k in fields})


def is_metro(addr: str, nom: str = "") -> bool:
    blob = fold(f"{addr} {nom}")
    if not blob:
        return False
    for cp in METRO_CP:
        if cp in blob:
            return True
    for com in METRO_COMMUNES:
        if com in blob:
            return True
    if "metropole" in blob or "saint-etienne" in blob or "saint etienne" in blob:
        return True
    if ELSEWHERE.search(blob) and "saint-etienne" not in blob and "saint etienne" not in blob:
        return False
    return False


def has_name_and_type(nom: str, typ: str) -> bool:
    return bool(fold(nom)) and bool(fold(typ))


def verifiable_source(lien: str) -> bool:
    if not lien:
        return False
    m = URL_RE.search(lien.strip())
    if not m:
        # accept www. without scheme
        s = lien.strip()
        if re.match(r"^(www\.)?[\w.-]+\.[a-z]{2,}(/.*)?$", s, re.I):
            return True
        return False
    url = m.group(0).rstrip(".,;:")
    try:
        from urllib.parse import urlparse
        p = urlparse(url)
        return p.scheme in ("http", "https") and bool(p.netloc)
    except Exception:
        return False


def next_index_id(index_rows: list[dict]) -> str:
    n = 0
    for r in index_rows:
        m = re.match(r"PROP-(\d+)$", (r.get("ID") or "").strip())
        if m:
            n = max(n, int(m.group(1)))
    return f"PROP-{n+1:04d}"


def is_duplicate(nom: str, index_rows: list[dict], validated_rows: list[dict]) -> str | None:
    target = re.sub(r"[^a-z0-9]+", " ", fold(nom)).strip()
    if not target or len(target) < 3:
        return None
    for r in index_rows:
        other = re.sub(r"[^a-z0-9]+", " ", fold(r.get("Nom") or "")).strip()
        if other and (other == target or (len(target) >= 6 and (target in other or other in target))):
            return f"doublon de l'entrée {r.get('ID')} « {r.get('Nom')} »"
    for r in validated_rows:
        other = re.sub(r"[^a-z0-9]+", " ", fold(r.get("Nom") or "")).strip()
        if other and other == target:
            return f"doublon déjà validé ({r.get('ID_File') or r.get('ID_Index')})"
    return None


def to_index_row(prop: dict, new_id: str, justification: str) -> dict:
    typ = (prop.get("Type") or "").strip()
    tags = "#proposition"
    t = fold(typ)
    if "sport" in t:
        tags += " #sport"
    if "bar" in t or "soir" in t:
        tags += " #bar"
    return {
        "ID": new_id,
        "Nom": (prop.get("Nom") or "").strip(),
        "Categorie": "06 Associations & clubs de loisirs / sport",
        "Sous_Categorie": typ or "Proposition citoyenne",
        "Tags": tags,
        "Adresse": (prop.get("Adresse") or "").strip(),
        "Quartier": "non précisé",
        "Jours_Horaires": (prop.get("Horaires") or "").strip() or "non communiqué / à vérifier",
        "Tarifs": (prop.get("Prix") or "").strip() or "non communiqué / à vérifier",
        "Offres_Speciales_Ville_Age_DE": "—",
        "Type_Public": (prop.get("Public_Vise") or "").strip() or "Non précisé",
        "Pct_Filles_Femmes": "Non mesuré",
        "Pct_Garcons_Hommes": "Non mesuré",
        "Pct_Enfants_Jeunes_Adultes_Seniors": "Non mesuré",
        "Source_Estimation_Public": "Non mesuré – proposition citoyenne",
        "Contact": (prop.get("Description") or "").strip()[:300] or "non communiqué / à vérifier",
        "Source_URL": (prop.get("Lien_Source") or "").strip(),
        "Plateforme_Source": f"validée par l'agent — {justification}",
    }


def validate_one(prop: dict, index_rows: list[dict], validated_rows: list[dict]) -> tuple[bool, str]:
    nom = (prop.get("Nom") or "").strip()
    typ = (prop.get("Type") or "").strip()
    addr = (prop.get("Adresse") or "").strip()
    lien = (prop.get("Lien_Source") or "").strip()
    if not has_name_and_type(nom, typ):
        return False, "nom et type obligatoires"
    if not is_metro(addr, nom):
        return False, "le lieu doit se situer à Saint-Étienne ou dans la Métropole"
    if not verifiable_source(lien):
        return False, "source non vérifiable (URL http/https requise)"
    dup = is_duplicate(nom, index_rows, validated_rows)
    if dup:
        return False, dup
    return True, "critères remplis (Saint-Étienne/Métropole, nom+type, source URL, pas de doublon)"


def process(queue_path: Path | None = None) -> dict:
    qpath = queue_path or QUEUE
    ensure_csv(qpath, QUEUE_FIELDS)
    ensure_csv(VALIDATED, VALID_FIELDS)
    ensure_csv(REJECTED, REJECT_FIELDS)

    _, queue_rows = read_csv(qpath, QUEUE_FIELDS)
    _, validated_rows = read_csv(VALIDATED, VALID_FIELDS)
    _, rejected_rows = read_csv(REJECTED, REJECT_FIELDS)
    index_fields, index_rows = read_csv(INDEX, INDEX_FIELDS)
    if not index_fields:
        index_fields = INDEX_FIELDS

    pending = [r for r in queue_rows if (r.get("Nom") or "").strip() or (r.get("ID_File") or "").strip()]
    if not pending:
        return {"traites": 0, "validees": 0, "rejetees": 0, "restants": 0, "details": []}

    details = []
    kept = []
    n_ok = n_ko = 0
    when = now_str()

    for prop in pending:
        # skip already processed status if any leftover
        ok, reason = validate_one(prop, index_rows, validated_rows)
        prop_out = dict(prop)
        prop_out["Date_Traitement"] = when
        if ok:
            new_id = next_index_id(index_rows)
            justif = reason
            prop_out["Statut"] = "validée par l'agent"
            prop_out["Justification"] = justif
            prop_out["ID_Index"] = new_id
            validated_rows.append(prop_out)
            append_csv(VALIDATED, VALID_FIELDS, prop_out)
            idx = to_index_row(prop, new_id, justif)
            index_rows.append(idx)
            n_ok += 1
            details.append({"id": prop.get("ID_File"), "nom": prop.get("Nom"), "statut": "validée", "detail": justif, "id_index": new_id})
        else:
            prop_out["Statut"] = "rejetée"
            prop_out["Raison"] = reason
            rejected_rows.append(prop_out)
            append_csv(REJECTED, REJECT_FIELDS, prop_out)
            n_ko += 1
            details.append({"id": prop.get("ID_File"), "nom": prop.get("Nom"), "statut": "rejetée", "detail": reason})

    # queue emptied of processed rows (all pending were processed)
    write_csv(qpath, QUEUE_FIELDS, kept)
    write_csv(INDEX, index_fields, index_rows)

    return {
        "traites": n_ok + n_ko,
        "validees": n_ok,
        "rejetees": n_ko,
        "restants": len(kept),
        "details": details,
    }


def main() -> int:
    result = process()
    print(
        f"File d'attente : {result['traites']} traité(s), "
        f"{result['validees']} validée(s), {result['rejetees']} rejetée(s), "
        f"{result['restants']} restant(s)."
    )
    for d in result["details"]:
        print(f"  - {d.get('id') or '—'} « {d.get('nom')} » : {d['statut']} — {d['detail']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
