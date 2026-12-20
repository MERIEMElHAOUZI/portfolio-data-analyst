# Satisfaction universitaire
## Objectif
Identifier les services les moins bien évalués. Une note de 4 ou 5 indique une satisfaction.
## Données
300 observations fictives. Colonnes : id, filiere, service, note.
## Méthode
Contrôle des valeurs manquantes, dédoublonnage, agrégation par service, visualisation et synthèse SQL.
## Exécution
`python analyse.py` depuis ce dossier.
## Résultats de démonstration
![Graphique](outputs/graphique.png)
Consulter `outputs/indicateurs.csv` et `outputs/synthese_sql.csv` pour les valeurs calculées.
## Limites
Les données simulées ne permettent aucune conclusion sur une organisation réelle. Le nettoyage par suppression des lignes manquantes est une simplification pédagogique.
