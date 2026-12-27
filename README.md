# Dashboard: giochi in fiera

Quali giochi da tavolo attirano più persone in fiera, e in quali ore serve più gente al tavolo? Un piccolo percorso completo sui dati: CSV, database SQL, query e dashboard interattiva.

> **I dati sono simulati.** Giochi, partite e voti sono inventati e generati da `genera_dati.py`.

## Come provarla

Apri `dashboard.html` nel browser. Per ricreare tutto basta Python, senza librerie esterne:

```bash
python genera_dati.py
python crea_dashboard.py
python -m unittest
```

## Come funziona

1. `genera_dati.py` crea i CSV in `dati/`, sempre uguali grazie a un seme fisso.
2. `schema.sql` definisce due tabelle collegate, con vincoli che rifiutano i valori non validi.
3. Le query in `query/` rispondono alle domande con `JOIN`, `GROUP BY` e una funzione finestra (`RANK`).
4. `crea_dashboard.py` esegue le query in SQLite ed esporta i risultati nella dashboard e in `risultati/`, in CSV apribili con Excel o Power BI.

La dashboard si può filtrare per giorno, si adatta al telefono e ha una tabella con tutti i valori.
