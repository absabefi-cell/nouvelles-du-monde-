"""Ajoute le brief du jour dans data/jours.json et garde seulement les 7 derniers jours.

Usage : python3 scripts/ajouter_jour.py chemin/vers/jour.json
Le fichier du jour contient un objet : {"date": "AAAA-MM-JJ", "intro": "...", "sections": [...]}
Si la date existe déjà, elle est remplacée.
"""
import json
import sys
from datetime import date, timedelta
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
FICHIER = RACINE / "data" / "jours.json"
JOURS_GARDES = 7
STATUTS = {"confirme", "une_source", "non_confirme"}


def valider(jour):
    date.fromisoformat(jour["date"])
    for section in jour["sections"]:
        assert section["nom"], "section sans nom"
        for it in section["items"]:
            assert it["titre"] and it["resume"], "nouvelle sans titre ou résumé"
            assert it.get("statut") in STATUTS, f"statut invalide : {it.get('statut')}"
            for lien in it.get("sources", []) + it.get("videos", []):
                assert lien["url"].startswith(("https://", "http://")), f"lien invalide : {lien['url']}"
            if it["statut"] == "confirme":
                assert len(it.get("sources", [])) >= 2, f"« {it['titre']} » est marqué confirmé avec moins de 2 sources"


def main():
    nouveau = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    valider(nouveau)

    donnees = {"jours": []}
    if FICHIER.exists():
        donnees = json.loads(FICHIER.read_text(encoding="utf-8"))

    jours = [j for j in donnees["jours"] if j["date"] != nouveau["date"]]
    jours.append(nouveau)
    jours.sort(key=lambda j: j["date"], reverse=True)

    limite = date.fromisoformat(nouveau["date"]) - timedelta(days=JOURS_GARDES - 1)
    jours = [j for j in jours if date.fromisoformat(j["date"]) >= limite][:JOURS_GARDES]

    FICHIER.parent.mkdir(parents=True, exist_ok=True)
    FICHIER.write_text(json.dumps({"jours": jours}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"OK : {len(jours)} jour(s) gardé(s) : {', '.join(j['date'] for j in jours)}")


if __name__ == "__main__":
    main()
