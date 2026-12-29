"""Récupère la météo journalière passée de quelques villes via l'API Open-Meteo."""
import json
from pathlib import Path

import requests

URL_ARCHIVE = "https://archive-api.open-meteo.com/v1/archive"
VARIABLES = ["temperature_2m_max", "temperature_2m_min", "precipitation_sum"]
VILLES = {
    "limoges": (45.83, 1.26),
    "bonn": (50.73, 7.10),
    "paris": (48.85, 2.35),
    "lyon": (45.74, 4.84)
}
DOSSIER_BRUT = Path("data/raw")


def recuperer_meteo(latitude, longitude, debut, fin):
    """Appelle l'API et renvoie la réponse JSON sous forme de dictionnaire."""
    parametres = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": debut,
        "end_date": fin,
        "daily": ",".join(VARIABLES),
        "timezone": "Europe/Paris",
    }
    reponse = requests.get(URL_ARCHIVE, params=parametres, timeout=30)
    reponse.raise_for_status()
    return reponse.json()


def sauvegarder_brut(donnees, ville, debut, fin):
    """Enregistre la réponse telle quelle, sans la modifier."""
    DOSSIER_BRUT.mkdir(parents=True, exist_ok=True)
    chemin = DOSSIER_BRUT / f"meteo_{ville}_{debut}_{fin}.json"
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=2)
    return chemin


def resumer(donnees):
    """Calcule quelques indicateurs en ignorant les valeurs manquantes (None)."""
    jours = donnees["daily"]["time"]
    t_max = [t for t in donnees["daily"]["temperature_2m_max"] if t is not None]
    pluie = [p for p in donnees["daily"]["precipitation_sum"] if p is not None]
    return {
        "nb_jours": len(jours),
        "t_max_moyenne": round(sum(t_max) / len(t_max), 1) if t_max else None,
        "pluie_totale": round(sum(pluie), 1),
    }


def main():
    debut, fin = "2026-11-01", "2026-11-30"
    for ville, (latitude, longitude) in VILLES.items():
        try:
            donnees = recuperer_meteo(latitude, longitude, debut, fin)
        except requests.HTTPError as erreur:
            code = erreur.response.status_code
            raison = erreur.response.json().get("reason", "raison inconnue")
            print(f"{ville} : échec, code {code} ({raison})")
            continue
        chemin = sauvegarder_brut(donnees, ville, debut, fin)
        stats = resumer(donnees)
        print(f"{ville} : {stats['nb_jours']} jours, "
              f"max moyen {stats['t_max_moyenne']} °C, "
              f"pluie totale {stats['pluie_totale']} mm ({chemin})")

if __name__ == "__main__":
    main()