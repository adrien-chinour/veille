# Veille

Dépôt des veilles techniques : sources consultées et articles générés. Pas de code applicatif.

- Une veille = un dossier `veilles/AAAA-MM-JJ-<slug>/` avec `sources.md` et `article.html` (voir `README.md`).
- Une veille se produit avec le skill `/veille <sujet>` ; il porte la méthode et le design des articles.
- `sources.md` et `article.html` d'une veille fusionnée ne se réécrivent pas : une nouvelle veille crée un
  nouveau dossier. Seule exception : corriger une erreur factuelle, en le disant dans la PR.
- Rédaction en français ; chaque fait de l'article renvoie à une source du tableau, sinon il va dans
  « Non vérifié ».

## Workflow agent

- **Mode** : poc
- **Vérification** : `scripts/check.sh`
- **Branches** : `veille/<AAAA-MM-JJ>-<slug>` pour une veille, `feat/<slug>` pour la structure ; base `main`.
- **Fusion** : le mainteneur.
