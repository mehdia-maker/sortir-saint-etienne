#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Serveur local pour l'appli de recherche Saint-Étienne & Métropole.

- Sert le dossier courant (dont recherche_saint_etienne.html)
- POST /api/propositions : écrit la proposition brute dans
  file_attente_propositions.csv puis lance valider_file_attente.py
- POST /api/valider-file : traite la file d'attente
- GET  /api/health et GET /api/file-statut

Usage : python serveur_local.py
  (ou double-clic sur Lancer_Appli_Recherche.bat)
"""
from __future__ import annotations

import csv
import json
import os
import sys
import threading
import webbrowser
from datetime import datetime
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs
from zoneinfo import ZoneInfo

DIR = Path(__file__).resolve().parent
os.chdir(DIR)
sys.path.insert(0, str(DIR))

import valider_file_attente as vfa  # noqa: E402

PORT = int(os.environ.get("SE_PORT", "8765"))
try:
    TZ = ZoneInfo("Europe/Paris")
except Exception:
    TZ = datetime.now().astimezone().tzinfo
QUEUE = vfa.QUEUE
ALERTES_PATH = DIR / "alertes_utilisateur.json"

QUEUE_FIELDS = vfa.QUEUE_FIELDS
lock = threading.Lock()


def json_bytes(obj, code=200):
    data = json.dumps(obj, ensure_ascii=False).encode("utf-8")
    return code, "application/json; charset=utf-8", data


def next_file_id() -> str:
    _names, rows = vfa.read_csv(QUEUE, QUEUE_FIELDS)
    n = 0
    for r in rows:
        m = __import__("re").match(r"FA-(\d+)$", (r.get("ID_File") or "").strip())
        if m:
            n = max(n, int(m.group(1)))
    # also look at validated / rejected so IDs stay unique
    for path, fields in ((vfa.VALIDATED, vfa.VALID_FIELDS), (vfa.REJECTED, vfa.REJECT_FIELDS)):
        _, more = vfa.read_csv(path, fields)
        for r in more:
            m = __import__("re").match(r"FA-(\d+)$", (r.get("ID_File") or "").strip())
            if m:
                n = max(n, int(m.group(1)))
    return f"FA-{n+1:04d}"


def cors(handler, content_type="application/json; charset=utf-8"):
    handler.send_header("Content-Type", content_type)
    handler.send_header("Access-Control-Allow-Origin", "*")
    handler.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
    handler.send_header("Access-Control-Allow-Headers", "Content-Type")
    handler.send_header("Cache-Control", "no-store")


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, fmt, *args):
        sys.stderr.write("[%s] %s\n" % (self.log_date_time_string(), fmt % args))

    def _send(self, code, ctype, body):
        self.send_response(code)
        cors(self, ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self.send_response(204)
        cors(self)
        self.end_headers()

    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path in ("/", "/index.html"):
            self.path = "/recherche_saint_etienne.html"
            return SimpleHTTPRequestHandler.do_GET(self)
        if path == "/api/health":
            code, ctype, body = json_bytes({"ok": True, "service": "site-evenementiel", "port": PORT})
            return self._send(code, ctype, body)
        if path == "/api/alertes":
            if ALERTES_PATH.exists():
                raw = ALERTES_PATH.read_bytes()
            else:
                raw = b"[]"
            try:
                json.loads(raw.decode("utf-8") or "[]")
            except Exception:
                raw = b"[]"
            return self._send(200, "application/json; charset=utf-8", raw if raw else b"[]")
        if path in ("/api/file-statut", "/api/file-attente"):
            vfa.ensure_csv(QUEUE, QUEUE_FIELDS)
            vfa.ensure_csv(vfa.VALIDATED, vfa.VALID_FIELDS)
            vfa.ensure_csv(vfa.REJECTED, vfa.REJECT_FIELDS)
            _, q = vfa.read_csv(QUEUE, QUEUE_FIELDS)
            _, ok = vfa.read_csv(vfa.VALIDATED, vfa.VALID_FIELDS)
            _, ko = vfa.read_csv(vfa.REJECTED, vfa.REJECT_FIELDS)
            pending = [r for r in q if (r.get("Nom") or "").strip()]
            code, ctype, body = json_bytes({
                "ok": True,
                "en_attente": len(pending),
                "validees": len(ok),
                "rejetees": len(ko),
            })
            return self._send(code, ctype, body)
        return SimpleHTTPRequestHandler.do_GET(self)

    def _read_json(self):
        n = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(n) if n else b"{}"
        ctype = (self.headers.get("Content-Type") or "")
        if "application/x-www-form-urlencoded" in ctype:
            qs = parse_qs(raw.decode("utf-8", "replace"))
            return {k: (v[0] if v else "") for k, v in qs.items()}
        try:
            return json.loads(raw.decode("utf-8") or "{}")
        except json.JSONDecodeError:
            return {}

    def do_POST(self):
        path = self.path.split("?", 1)[0]
        if path in ("/api/propositions", "/api/proposition"):
            data = self._read_json()
            nom = str(data.get("Nom") or data.get("nom") or "").strip()
            typ = str(data.get("Type") or data.get("type") or "").strip()
            if not nom:
                return self._send(*json_bytes({"ok": False, "erreur": "Le nom est obligatoire."}, 400))
            with lock:
                vfa.ensure_csv(QUEUE, QUEUE_FIELDS)
                row = {
                    "ID_File": next_file_id(),
                    "Date_Soumission": datetime.now(TZ).strftime("%Y-%m-%d %H:%M:%S"),
                    "Nom": nom,
                    "Type": typ,
                    "Adresse": str(data.get("Adresse") or data.get("adresse") or "").strip(),
                    "Description": str(data.get("Description") or data.get("description") or "").strip(),
                    "Horaires": str(data.get("Horaires") or data.get("horaires") or "").strip(),
                    "Prix": str(data.get("Prix") or data.get("prix") or "").strip(),
                    "Public_Vise": str(data.get("Public_Vise") or data.get("public") or "").strip(),
                    "Lien_Source": str(data.get("Lien_Source") or data.get("lien") or data.get("source") or "").strip(),
                    "Nb_Participants": str(data.get("Nb_Participants") or data.get("participants") or "").strip(),
                    "Statut": "en_attente",
                }
                # 1. écriture brute dans la file unique
                vfa.append_csv(QUEUE, QUEUE_FIELDS, row)
                # 2. validation automatique
                result = vfa.process()
            return self._send(*json_bytes({
                "ok": True,
                "id_file": row["ID_File"],
                "message": "Proposition enregistrée dans la file d'attente.",
                "validation": result,
            }))
        if path == "/api/alertes":
            data = self._read_json()
            alertes = data.get("alertes", data if isinstance(data, list) else [])
            if not isinstance(alertes, list):
                return self._send(*json_bytes({"ok": False, "erreur": "Format attendu : {alertes: [...]}."}, 400))
            payload = json.dumps(alertes, ensure_ascii=False, indent=2).encode("utf-8")
            with lock:
                ALERTES_PATH.write_bytes(payload)
            return self._send(*json_bytes({"ok": True, "n": len(alertes)}))
        if path in ("/api/valider-file", "/api/traiter-file"):
            with lock:
                result = vfa.process()
            return self._send(*json_bytes({"ok": True, "validation": result}))
        return self._send(*json_bytes({"ok": False, "erreur": "Route inconnue."}, 404))


def main():
    vfa.ensure_csv(QUEUE, QUEUE_FIELDS)
    vfa.ensure_csv(vfa.VALIDATED, vfa.VALID_FIELDS)
    vfa.ensure_csv(vfa.REJECTED, vfa.REJECT_FIELDS)
    if not ALERTES_PATH.exists():
        ALERTES_PATH.write_text("[]", encoding="utf-8")
    httpd = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    url = f"http://127.0.0.1:{PORT}/recherche_saint_etienne.html"
    print(f"Site événementiel — serveur local sur {url}")
    print("Ctrl+C pour arrêter.")
    threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nArrêt du serveur.")
        httpd.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
