"""Carica i CSV in SQLite, esegue le query ed esporta i risultati e la dashboard."""
import csv
import json
import sqlite3
from pathlib import Path

BASE = Path(__file__).parent


def carica(percorso=":memory:"):
    db = sqlite3.connect(percorso)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    db.executescript((BASE / "schema.sql").read_text(encoding="utf-8"))
    for tabella in ("giochi", "partite"):
        with open(BASE / "dati" / f"{tabella}.csv", encoding="utf-8") as f:
            righe = list(csv.reader(f))[1:]
        segnaposti = ",".join("?" * len(righe[0]))
        db.executemany(f"INSERT INTO {tabella} VALUES ({segnaposti})", righe)
    db.commit()
    return db


def interroga(db, nome):
    sql = (BASE / "query" / f"{nome}.sql").read_text(encoding="utf-8")
    return [dict(r) for r in db.execute(sql)]


def main():
    db = carica()
    uscita = BASE / "risultati"
    uscita.mkdir(exist_ok=True)
    risultati = {}
    for file in sorted((BASE / "query").glob("*.sql")):
        righe = risultati[file.stem] = interroga(db, file.stem)
        # utf-8-sig: così Excel riconosce le lettere accentate
        with open(uscita / f"{file.stem}.csv", "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, righe[0].keys(), lineterminator="\n")
            w.writeheader()
            w.writerows(righe)
    modello = (BASE / "modello.html").read_text(encoding="utf-8")
    pagina = modello.replace("/*DATI*/", json.dumps(risultati, ensure_ascii=False))
    (BASE / "dashboard.html").write_text(pagina, encoding="utf-8")
    print("Creati dashboard.html e", len(risultati), "file CSV in risultati/")


if __name__ == "__main__":
    main()
