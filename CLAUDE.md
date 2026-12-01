# Veille

Dépôt public des veilles techniques : sources consultées et articles, publiés tels quels par GitHub Pages
(branche `main`, racine, sans build) sur <https://adrien-chinour.github.io/veille/>. Pas de code applicatif.

## Structure

```
index.html              page d'accueil : une ligne par veille, la plus récente en premier (tenue à la main)
.nojekyll               Pages sert les fichiers tels quels, sans Jekyll
veilles/AAAA-MM-JJ-<slug>/
  index.html            l'article : page HTML complète, servie par Pages et publiée en artefact Claude
  sources.md            en-tête sujet, date, periode, artefact ; synthèse, sources, non vérifié, prochaine veille
.claude/skills/veille/  le skill /veille : méthode (SKILL.md) et design des articles (design.md)
scripts/check.sh        vérifie la structure des veilles et leur présence dans l'index
```

## Créer une nouvelle veille

Le chemin normal est le skill `/veille <sujet> [période]` (`.claude/skills/veille/`, lié dans
`~/.claude/skills/veille` pour être disponible depuis n'importe quelle session) : il fait la recherche
et suit les étapes ci-dessous. Sans le skill, ou pour reprendre une veille à la main :

1. Worktree : `git worktree add ~/code/.worktrees/veille/veille/<DATE>-<slug> -b veille/<DATE>-<slug> origin/main`.
   Jamais de branche dans le checkout principal.
2. Dossier `veilles/<DATE>-<slug>/`, slug en kebab-case court (`react-nextjs`). Si le sujet a déjà une veille,
   la période part de sa date et sa section « Prochaine veille » donne les points à suivre.
3. `sources.md` : copier celui de la veille la plus récente et le réécrire. Une ligne par page réellement lue ;
   les numéros du tableau sont ceux des renvois `<sup>` de l'article.
4. `index.html` de la veille : copier celui de la veille la plus récente et remplacer contenu et données. Le
   design est fixé par `.claude/skills/veille/design.md` : on garde le `<style>` et le moteur de la frise.
5. `index.html` racine : ajouter un `<li>` en tête de liste, sur le modèle des autres (date, sujet, texte du
   `<h1>`, période ; lien `veilles/<DATE>-<slug>/`).
6. Publier l'article en artefact Claude (titre « Veille <sujet> », icône `article`) et reporter son URL dans
   l'en-tête `artefact` de `sources.md`.
7. `scripts/check.sh`, commit `docs: veille <sujet> du <DATE>`, PR vers `main`. La page est en ligne dès la
   fusion, sur `https://adrien-chinour.github.io/veille/veilles/<DATE>-<slug>/`.

## Contrat de l'article (`veilles/*/index.html`)

- Page complète : `<!doctype html>`, `<html lang="fr">`, `<head>` avec `<meta charset="utf-8">`,
  `<meta name="viewport">`, `<title>`, polices et un seul `<style>` ; `<body>` avec le lien de retour vers
  l'accueil, le contenu et un `<script>`. L'hôte d'artefacts accepte la même page telle quelle.
- Un seul `<h1>`, repris mot pour mot dans l'index racine.
- Ressources externes : polices Google Fonts seulement, aucune image distante ni requête réseau ; tout le reste
  est inline (SVG, données en tableaux JS). Liens : ancres `#` ou URL absolues, jamais de chemin relatif, car
  la page vit aussi en artefact.
- Lisible à 400px, en clair et en sombre (`light-dark()`).

## Règles

- `sources.md` et l'article d'une veille fusionnée ne se réécrivent pas : une nouvelle veille crée un nouveau
  dossier. Seule exception : corriger une erreur factuelle, en le disant dans la PR.
- Rédaction en français ; chaque fait de l'article renvoie à une source du tableau, sinon il va dans
  « Non vérifié ». Le dépôt est public : jamais d'information privée ni de nom de projet interne.
- Commentaires de code (CSS, JS, Bash) en anglais.

## Workflow agent

- **Mode** : poc
- **Vérification** : `scripts/check.sh`
- **Branches** : `veille/<AAAA-MM-JJ>-<slug>` pour une veille, `feat/<slug>` pour la structure ; base `main`.
- **Fusion** : le mainteneur.
