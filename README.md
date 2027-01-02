# Chroniques de la Terre du Milieu — wiki LOTR: Rise to War (Bien et Mal)

Site 100 % statique (HTML/CSS/JS), FR + EN, sans build ni serveur.
Ouvre `index.html` ou déploie le dossier tel quel.

**En ligne :** https://timaitreniku.github.io/rtw-wiki/

## Déploiement gratuit
- **Netlify** : app.netlify.com/drop → glisse le dossier.
- **Cloudflare Pages** / **Vercel** : importe le dossier, aucune commande de build, dossier de sortie = racine.
- **GitHub Pages** : Settings > Pages > Source : GitHub Actions. Les pages `fr/` et `en/` sont générées automatiquement à chaque envoi.

## Contenu
- 68 héros (36 du Bien, 32 du Mal), 169 objets, 101 unités, 685 pages.
- Statistiques, titres, compétences et simulateur pour les 68 héros.
- Statistiques (0 à 5 étoiles) et effets pour les 169 objets ; coûts de recrutement pour 76 unités.
- Bloc « Qui affrontez-vous ? » : verdict Faible / Moyen / Fort selon le build (`tools/matchups.json`, estimations issues de combats simulés).
- Filtres + recherche sur les listes ; fiches détaillées pour chaque entrée.

## Modifier les données
Édite `tools/data.py`, `tools/heroes/*.json`, `tools/items.json` ou `tools/units_cost.json`, puis lance `python3 tools/build.py` (régénère `fr/` et `en/`).

## Images
Le site utilise les images de `assets/img/` quand elles y sont, sinon celles du wiki d'origine (lotr-wiki-iota.vercel.app).
Pour tout récupérer : `python3 tools/build.py && python3 tools/images.py && python3 tools/build.py`.

Attention : `tools/mkheroes.py` réécrit certains fichiers de `tools/heroes/` avec les anciens rounds. Ne le relance pas.
