PRAGMA foreign_keys = ON;
CREATE TABLE etudiant(id INTEGER PRIMARY KEY, code TEXT UNIQUE NOT NULL);
CREATE TABLE administrateur(id INTEGER PRIMARY KEY, nom TEXT NOT NULL);
CREATE TABLE campagne(id INTEGER PRIMARY KEY, titre TEXT NOT NULL, admin_id INTEGER NOT NULL REFERENCES administrateur(id));
CREATE TABLE question(id INTEGER PRIMARY KEY, campagne_id INTEGER NOT NULL REFERENCES campagne(id), libelle TEXT NOT NULL, UNIQUE(id,campagne_id));
CREATE TABLE participation(etudiant_id INTEGER REFERENCES etudiant(id), campagne_id INTEGER REFERENCES campagne(id), PRIMARY KEY(etudiant_id,campagne_id));
CREATE TABLE reponse(etudiant_id INTEGER NOT NULL, campagne_id INTEGER NOT NULL, question_id INTEGER NOT NULL, note INTEGER NOT NULL CHECK(note BETWEEN 1 AND 5), PRIMARY KEY(etudiant_id,campagne_id,question_id), FOREIGN KEY(etudiant_id,campagne_id) REFERENCES participation(etudiant_id,campagne_id), FOREIGN KEY(question_id,campagne_id) REFERENCES question(id,campagne_id));
