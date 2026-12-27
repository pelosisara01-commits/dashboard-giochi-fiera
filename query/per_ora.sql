-- In quali ore servono più persone al tavolo?
SELECT giorno, ora, COUNT(*) AS partite, SUM(giocatori) AS giocatori
FROM partite
GROUP BY giorno, ora
ORDER BY giorno, ora;
