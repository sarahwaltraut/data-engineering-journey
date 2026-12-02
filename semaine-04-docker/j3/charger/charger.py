"""Charge un CSV de matchs dans PostgreSQL."""
import csv
import os
import sys

import psycopg

CREATION_TABLE = """
CREATE TABLE IF NOT EXISTS matchs_docker (
    date_match  DATE,
    equipe_dom  TEXT,
    equipe_ext  TEXT,
    buts_dom    INTEGER,
    buts_ext    INTEGER,
    resultat    CHAR(1)
)
"""

INSERTION = """
INSERT INTO matchs_docker (date_match, equipe_dom, equipe_ext, buts_dom, buts_ext, resultat)
VALUES (%s, %s, %s, %s, %s, %s)
"""


def lire_lignes(chemin):
    with open(chemin, encoding="utf-8", newline="") as f:
        return [
            (m["date_match"], m["equipe_dom"], m["equipe_ext"],
             int(m["buts_dom"]), int(m["buts_ext"]), m["resultat"])
            for m in csv.DictReader(f)
        ]


def main():
    chemin = sys.argv[1] if len(sys.argv) > 1 else "/donnees/matchs_2425.csv"
    lignes = lire_lignes(chemin)

    with psycopg.connect(
        host=os.environ["PGHOST"],
        port=os.environ.get("PGPORT", "5432"),
        user=os.environ["PGUSER"],
        password=os.environ["PGPASSWORD"],
        dbname=os.environ["PGDATABASE"],
    ) as conn:
        with conn.cursor() as cur:
            cur.execute(CREATION_TABLE)
            cur.execute("TRUNCATE matchs_docker")
            cur.executemany(INSERTION, lignes)
            cur.execute("SELECT COUNT(*) FROM matchs_docker")
            nb = cur.fetchone()[0]

    print(f"{nb} matchs chargés dans la table matchs_docker")


if __name__ == "__main__":
    main()