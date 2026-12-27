-- Quali giochi attirano più persone, e quanto piacciono?
-- La somma dei voti serve a ricalcolare la media corretta quando si uniscono i giorni.
SELECT g.nome, g.categoria, p.giorno,
       COUNT(*)         AS partite,
       SUM(p.giocatori) AS giocatori,
       SUM(p.minuti)    AS minuti,
       SUM(p.voto)      AS somma_voti
FROM partite p
JOIN giochi g ON g.id = p.gioco_id
GROUP BY g.id, p.giorno
ORDER BY g.nome, p.giorno;
