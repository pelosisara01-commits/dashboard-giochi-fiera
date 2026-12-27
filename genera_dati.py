"""Crea dati SIMULATI di una fiera di giochi da tavolo. Il seme fisso li rende ripetibili."""
import csv
import random
from pathlib import Path

CARTELLA = Path(__file__).parent / "dati"

# nome (inventato), categoria, minuti medi, popolarità, voto medio
GIOCHI = [
    ("Torri di Carta", "Famiglia", 20, 9, 4.4),
    ("Il Mercante Distratto", "Strategia", 50, 5, 4.2),
    ("Pesca la Volpe", "Bambini", 15, 7, 4.5),
    ("Codice Nebbia", "Cooperativo", 40, 6, 4.6),
    ("Regno di Sale", "Strategia", 75, 3, 4.0),
    ("Parole in Fuga", "Party", 20, 8, 4.3),
    ("Ultimo Treno", "Cooperativo", 35, 4, 3.8),
    ("Draghi in Cucina", "Famiglia", 30, 6, 4.1),
]
AFFLUENZA = {10: 3, 11: 6, 12: 5, 13: 3, 14: 6, 15: 9, 16: 10, 17: 8, 18: 4}
GIORNI = {"Sabato": 1.0, "Domenica": 1.25}


def scrivi(nome, intestazione, righe):
    with open(CARTELLA / nome, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(intestazione)
        w.writerows(righe)


def main():
    CARTELLA.mkdir(exist_ok=True)
    caso = random.Random(2026)
    partite = []
    for giorno, fattore in GIORNI.items():
        for ora, media in AFFLUENZA.items():
            for _ in range(round(media * fattore * caso.uniform(0.8, 1.2))):
                g = caso.choices(range(len(GIOCHI)), [x[3] for x in GIOCHI])[0]
                _, _, minuti, _, voto = GIOCHI[g]
                partite.append((
                    len(partite) + 1, g + 1, giorno, ora, caso.randint(2, 6),
                    max(5, round(caso.gauss(minuti, minuti * 0.15))),
                    min(5, max(1, round(caso.gauss(voto, 0.7)))),
                ))
    scrivi("giochi.csv", ["id", "nome", "categoria"],
           [(i, g[0], g[1]) for i, g in enumerate(GIOCHI, 1)])
    scrivi("partite.csv", ["id", "gioco_id", "giorno", "ora", "giocatori", "minuti", "voto"], partite)
    print(f"{len(partite)} partite simulate salvate in {CARTELLA}")


if __name__ == "__main__":
    main()
