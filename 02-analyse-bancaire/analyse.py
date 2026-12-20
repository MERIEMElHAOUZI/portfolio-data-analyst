from pathlib import Path
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

base = Path.cwd()
if not (base / 'data/donnees.csv').exists():
    base = Path(__file__).resolve().parent
out = base / 'outputs'
out.mkdir(exist_ok=True)
df = pd.read_csv(base / 'data/donnees.csv')
print('Valeurs manquantes :', df.isna().sum().to_dict())
df = df.drop_duplicates(subset='id').dropna()
print('Taux de rejet :', df['statut'].eq('Rejeté').mean()*100, '%')
resultat = df.groupby('type')['montant'].sum().sort_values(ascending=False)
print(resultat)
resultat.to_csv(out / 'indicateurs.csv')
ax = resultat.plot.bar(color='#245780', title='Montant total enregistré (MAD)')
ax.set_ylabel('Montant total enregistré (MAD)')
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(out / 'graphique.png', dpi=150)
plt.close()
with sqlite3.connect(out / 'analyse.sqlite') as con:
    df.to_sql('donnees', con, if_exists='replace', index=False)
    synthese = pd.read_sql_query((base / 'requetes.sql').read_text(), con)
    synthese.to_csv(out / 'synthese_sql.csv', index=False)
    print(synthese)
