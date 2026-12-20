# Analyse bancaire et chèques
## Objectif
Comparer les volumes et taux de rejet par type de transaction. Les montants incluent les opérations rejetées.
## Données
500 observations fictives. Colonnes : id, mois, type, montant, statut.
## Méthode
Contrôle des valeurs manquantes, dédoublonnage, agrégation par type, visualisation et synthèse SQL.
## Exécution
`python analyse.py` depuis ce dossier.
## Résultats de démonstration
![Graphique](outputs/graphique.png)
Consulter `outputs/indicateurs.csv` et `outputs/synthese_sql.csv` pour les valeurs calculées.
## Limites
Les données simulées ne permettent aucune conclusion sur une organisation réelle. Le nettoyage par suppression des lignes manquantes est une simplification pédagogique.
