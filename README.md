# Veille

Sources et articles de ma veille technique. Chaque veille est un dossier `veilles/AAAA-MM-JJ-<slug>/` :

- `sources.md` : en-tête (`sujet`, `date`, `periode`, `artefact`), synthèse, tableau des sources lues, ce qui
  n'est pas vérifié, et où reprendre la prochaine fois ;
- `article.html` : l'article publié en artefact Claude (lien dans l'en-tête de `sources.md`).

Les veilles sont produites par le skill `/veille` du workspace (`~/workspace/skills/veille/`), qui fixe aussi le
design des articles. Une nouvelle veille sur un sujet déjà traité repart de la date de la précédente.

## Vérification

```bash
scripts/check.sh
```
