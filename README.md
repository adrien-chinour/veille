# Veille

Veilles techniques : sources consultées et articles. Site : <https://adrien-chinour.github.io/veille/>.

Chaque veille est un dossier `veilles/AAAA-MM-JJ-<slug>/` :

- `sources.md` : en-tête (`sujet`, `date`, `periode`, `artefact`), synthèse, tableau des sources lues, ce qui
  n'est pas vérifié, et où reprendre la prochaine fois ;
- `article.html` : l'article, un fragment HTML publié en artefact Claude et sur le site.

Les veilles sont produites par le skill Claude Code `/veille` (`.claude/skills/veille/`), qui fixe aussi le
design des articles. La procédure complète, avec ou sans le skill, est dans `CLAUDE.md`.

Pour rendre le skill disponible depuis n'importe quel dossier :

```bash
ln -s ~/code/veille/.claude/skills/veille ~/.claude/skills/veille
```

## Vérifier et prévisualiser

```bash
scripts/check.sh
python3 -I scripts/build_site.py              # génère _site/
python3 -m http.server -d _site 8000          # http://localhost:8000
```

À chaque fusion sur `main`, le workflow `pages.yml` vérifie, construit et publie le site.
