SELECT type, COUNT(*) AS operations, SUM(montant) AS montant_total, AVG(CASE WHEN statut = 'Rejeté' THEN 1.0 ELSE 0 END) AS taux_rejet FROM donnees GROUP BY type;
