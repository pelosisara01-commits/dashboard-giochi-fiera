CREATE TABLE giochi (
    id        INTEGER PRIMARY KEY,
    nome      TEXT NOT NULL UNIQUE,
    categoria TEXT NOT NULL
);

CREATE TABLE partite (
    id        INTEGER PRIMARY KEY,
    gioco_id  INTEGER NOT NULL REFERENCES giochi(id),
    giorno    TEXT    NOT NULL CHECK (giorno IN ('Sabato', 'Domenica')),
    ora       INTEGER NOT NULL CHECK (ora BETWEEN 0 AND 23),
    giocatori INTEGER NOT NULL CHECK (giocatori > 0),
    minuti    INTEGER NOT NULL CHECK (minuti > 0),
    voto      INTEGER NOT NULL CHECK (voto BETWEEN 1 AND 5)
);
