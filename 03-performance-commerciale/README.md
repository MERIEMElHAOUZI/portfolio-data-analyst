# Performance commerciale
## Objectif
Comparer le chiffre d’affaires et la marge brute par catégorie.
## Données
600 observations fictives. Colonnes : id, mois, categorie, quantite, prix, cout_unitaire.
## Méthode
Contrôle des valeurs manquantes, dédoublonnage, agrégation par categorie, visualisation et synthèse SQL.
## Exécution
`python analyse.py` depuis ce dossier.
## Résultats de démonstration
![Graphique](outputs/graphique.png)
Consulter `outputs/indicateurs.csv` et `outputs/synthese_sql.csv` pour les valeurs calculées.
## Limites
Les données simulées ne permettent aucune conclusion sur une organisation réelle. Le nettoyage par suppression des lignes manquantes est une simplification pédagogique.
