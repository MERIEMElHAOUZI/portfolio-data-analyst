SELECT categorie, SUM(quantite*prix) AS chiffre_affaires, SUM(quantite*(prix-cout_unitaire)) AS marge FROM donnees GROUP BY categorie;
