SELECT service, AVG(note) AS note_moyenne, COUNT(*) AS effectif FROM donnees GROUP BY service;
