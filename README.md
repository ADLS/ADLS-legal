# ADLS-legal

Documents légaux publics des applications de Lionel (ADLS), publiés avec GitHub Pages.

- `steamproperty/index.html` : politique de confidentialité de SteamProperty (français / anglais). Source de référence : `docs/politique-publique/` du dépôt privé `ADLS/SteamProperty` ; les deux textes doivent rester identiques.

- `wetairproperties/index.html` : politique de confidentialité de WetAirProperties (source de référence : `docs/politique-publique/` du dépôt privé `ADLS/WetAirProperties`).
- `conditions/terms.json` : **source unique des conditions d'utilisation** des deux applications (FR / EN). `conditions/index.html` en est la page publique, générée par `python3 tools/build_terms_page.py`.

Chaque application embarque ce texte dans ses ressources (elle ne contacte aucun serveur) : après toute modification de `terms.json`, lancer dans chaque dépôt `python3 tools/sync_terms.py` puis committer ; la CI de chaque application signale un écart (`--check`).

Adresse de la page : https://adls.github.io/ADLS-legal/steamproperty/ (après activation de GitHub Pages : Settings → Pages → branche `main`, dossier `/ (root)`).

Ce dépôt est public : n'y mettre aucun code ni secret.
