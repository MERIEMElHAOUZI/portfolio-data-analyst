import sqlite3, csv, random
from pathlib import Path
root=Path(__file__).resolve().parent
out=root/'outputs'; out.mkdir(exist_ok=True)
random.seed(42)
with sqlite3.connect(':memory:') as db:
    db.executescript((root/'schema.sql').read_text())
    db.execute("INSERT INTO administrateur VALUES (1,'Admin demo')")
    db.execute("INSERT INTO campagne VALUES (1,'Satisfaction universitaire',1)")
    db.executemany('INSERT INTO question VALUES (?,1,?)',[(1,'Cours'),(2,'Bibliotheque'),(3,'Administration')])
    for i in range(1,101):
        db.execute('INSERT INTO etudiant VALUES (?,?)',(i,f'E{i:03}'))
        db.execute('INSERT INTO participation VALUES (?,1)',(i,))
        db.executemany('INSERT INTO reponse VALUES (?,1,?,?)',[(i,q,random.randint(1,5)) for q in range(1,4)])
    db.commit()
    cur=db.execute((root/'requetes.sql').read_text())
    with (out/'satisfaction.csv').open('w',newline='') as f:
        w=csv.writer(f); w.writerow([x[0] for x in cur.description]); w.writerows(cur.fetchall())
    with sqlite3.connect(out/'enquetes.sqlite') as dest: db.backup(dest)
print((out/'satisfaction.csv').read_text())
