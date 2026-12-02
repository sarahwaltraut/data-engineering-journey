"""Statistiques simples sur un fichier de matchs (CSV)."""
import csv
import sys
from pathlib import Path


def lire_matchs(chemin):
    with open(chemin, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def calculer_stats(matchs):
    nb = len(matchs)
    total_buts = sum(int(m["buts_dom"]) + int(m["buts_ext"]) for m in matchs)
    repartition = {"H": 0, "D": 0, "A": 0}
    for m in matchs:
        repartition[m["resultat"]] += 1
    return {
        "nb_matchs": nb,
        "total_buts": total_buts,
        "moyenne_buts": round(total_buts / nb, 2) if nb else 0,
        "repartition": repartition,
    }


def main():
    if len(sys.argv) != 2:
        print("Usage : python stats.py <fichier.csv>")
        sys.exit(1)
    chemin = Path(sys.argv[1])
    if not chemin.exists():
        print(f"Fichier introuvable : {chemin}")
        sys.exit(1)
    stats = calculer_stats(lire_matchs(chemin))
    print(f"Nombre de matchs : {stats['nb_matchs']}")
    print(f"Buts         : {stats['total_buts']}")
    print(f"Moyenne      : {stats['moyenne_buts']} buts par match")
    for resultat, nb in stats["repartition"].items():
        pct = 100 * nb / stats["nb_matchs"]
        print(f"Résultat {resultat}   : {nb} ({pct:.1f} %)")


if __name__ == "__main__":
    main()