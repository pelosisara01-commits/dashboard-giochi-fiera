-- Il gioco più giocato di ogni categoria (funzione finestra RANK).
WITH conteggi AS (
    SELECT g.categoria, g.nome, COUNT(*) AS partite,
           RANK() OVER (PARTITION BY g.categoria ORDER BY COUNT(*) DESC) AS posizione
    FROM partite p
    JOIN giochi g ON g.id = p.gioco_id
    GROUP BY g.id
)
SELECT categoria, nome, partite
FROM conteggi
WHERE posizione = 1
ORDER BY partite DESC;
