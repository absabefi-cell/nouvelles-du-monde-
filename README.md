# Nouvelles du monde

Journal quotidien des nouvelles vérifiées, mis à jour chaque matin vers 9 h (heure du Maroc).

Site : https://absabefi-cell.github.io/nouvelles-du-monde-/

## Fonctionnement

* `index.html` affiche les nouvelles de `data/jours.json`, avec un menu ⚙️ Paramètres (types d'information et pays, gardés sur l'appareil) et deux vues : par sujet et par pays.
* `data/pays.json` : liste des pays (codes ISO, noms en français). `data/liens.json` : sites officiels par pays et par sujet pour approfondir.
* `scripts/ajouter_jour.py` valide le brief du jour (catégories, codes pays, sources) et garde seulement les 7 derniers jours. Le format est décrit en tête du script.
* Catégories : politique, guerres, economie, finance, innovation, creation, films, musique, people, jeux_video, tendances, incidents, science_sante, environnement, football, sport (autres sports), aviation.
* Une nouvelle est marquée **Confirmé** seulement si au moins deux sources fiables et indépendantes la rapportent.
* Langues : français, arabe, anglais, espagnol. Chaque nouvelle a ses traductions (titre et résumé) dans "traductions".
* Les vidéos ne sont pas copiées : seulement des liens vers la vidéo chez le média.
