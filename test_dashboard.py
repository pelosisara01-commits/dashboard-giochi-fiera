import csv
import sqlite3
import unittest

from crea_dashboard import BASE, carica, interroga


class TestDashboard(unittest.TestCase):
    def setUp(self):
        self.db = carica()
        with open(BASE / "dati" / "partite.csv", encoding="utf-8") as f:
            self.partite = list(csv.DictReader(f))

    def tearDown(self):
        self.db.close()

    def test_totali_uguali_al_csv(self):
        giocatori = sum(int(p["giocatori"]) for p in self.partite)
        for nome in ("per_gioco", "per_ora"):
            righe = interroga(self.db, nome)
            self.assertEqual(sum(r["partite"] for r in righe), len(self.partite))
            self.assertEqual(sum(r["giocatori"] for r in righe), giocatori)

    def test_una_riga_per_categoria(self):
        categorie = {r["categoria"] for r in interroga(self.db, "classifica_categorie")}
        self.assertEqual(categorie, {"Famiglia", "Strategia", "Bambini", "Cooperativo", "Party"})

    def test_voto_fuori_scala_rifiutato(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO partite VALUES (9999, 1, 'Sabato', 10, 2, 20, 6)")


if __name__ == "__main__":
    unittest.main()
