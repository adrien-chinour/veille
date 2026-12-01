# Veille

Veilles techniques : sources consultées et articles. Site : <https://adrien-chinour.github.io/veille/>.

Chaque veille est un dossier `veilles/AAAA-MM-JJ-<slug>/` :

- `index.html` : l'article, une page HTML complète, servie telle quelle par GitHub Pages et publiée en
  artefact Claude ;
- `sources.md` : en-tête (`sujet`, `date`, `periode`, `artefact`), synthèse, tableau des sources lues, ce qui
  n'est pas vérifié, et où reprendre la prochaine fois.

L'`index.html` racine liste les veilles. Pas de build : Pages publie la branche `main` telle quelle.

Les veilles sont produites par le skill Claude Code `/veille` (`.claude/skills/veille/`), qui fixe aussi le
design des articles. La procédure complète, avec ou sans le skill, est dans `CLAUDE.md`.

Pour rendre le skill disponible depuis n'importe quel dossier :

```bash
ln -s ~/code/veille/.claude/skills/veille ~/.claude/skills/veille
```

## Vérifier et prévisualiser

```bash
scripts/check.sh
python3 -m http.server 8000          # http://localhost:8000
```
