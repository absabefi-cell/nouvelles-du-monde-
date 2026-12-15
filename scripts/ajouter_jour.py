"""Ajoute le brief du jour dans data/jours.json et garde seulement les 7 derniers jours.

Usage : python3 scripts/ajouter_jour.py chemin/vers/jour.json

Format du fichier du jour :
{
  "date": "AAAA-MM-JJ",
  "intro": "une phrase",
  "traductions": {"ar": {"intro": "..."}, "en": {"intro": "..."}, "es": {"intro": "..."}},
  "items": [
    {
      "titre": "...",
      "resume": "...",
      "statut": "confirme" | "une_source" | "non_confirme",
      "categories": ["politique", ...],      (voir CATEGORIES)
      "pays": ["MA", "CA"] ou ["MONDE"],     (codes ISO de data/pays.json, ou MONDE)
      "sources": [{"nom": "...", "url": "https://..."}],
      "videos": [{"nom": "...", "url": "https://..."}],
      "traductions": {"ar": {"titre": "...", "resume": "..."}, "en": {...}, "es": {...}}
    }
  ]
}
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
CATEGORIES = {
    "politique", "guerres", "economie", "finance", "innovation", "creation", "films",
    "musique", "people", "jeux_video", "tendances", "incidents", "science_sante",
    "environnement", "football", "sport", "aviation",
}
CODES_PAYS = {p["code"] for p in json.loads((RACINE / "data" / "pays.json").read_text(encoding="utf-8"))} | {"MONDE"}
TIRETS = (chr(0x2013), chr(0x2014))
LANGUES = ("ar", "en", "es")


def valider(jour):
    date.fromisoformat(jour["date"])
    assert jour["items"], "aucune nouvelle"
    for l in LANGUES:
        assert jour.get("traductions", {}).get(l, {}).get("intro"), f"intro non traduite en {l}"
    for it in jour["items"]:
        nom = it.get("titre", "?")
        assert it.get("titre") and it.get("resume"), f"« {nom} » sans titre ou résumé"
        assert it.get("statut") in STATUTS, f"« {nom} » : statut invalide {it.get('statut')}"
        assert it.get("categories"), f"« {nom} » : aucune catégorie"
        for c in it["categories"]:
            assert c in CATEGORIES, f"« {nom} » : catégorie inconnue {c}"
        assert it.get("pays"), f"« {nom} » : aucun pays"
        for p in it["pays"]:
            assert p in CODES_PAYS, f"« {nom} » : code pays inconnu {p}"
        for lien in it.get("sources", []) + it.get("videos", []):
            assert lien["url"].startswith(("https://", "http://")), f"lien invalide : {lien['url']}"
        for l in LANGUES:
            tr = it.get("traductions", {}).get(l, {})
            assert tr.get("titre") and tr.get("resume"), f"« {nom} » : traduction {l} manquante"
        if it["statut"] == "confirme":
            assert len(it.get("sources", [])) >= 2, f"« {nom} » marqué confirmé avec moins de 2 sources"
    texte = json.dumps(jour, ensure_ascii=False)
    assert not any(t in texte for t in TIRETS), "tiret long ou moyen trouvé : à remplacer"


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
    print(f"OK : {len(nouveau['items'])} nouvelles. Jours gardés : {', '.join(j['date'] for j in jours)}")


if __name__ == "__main__":
    main()
