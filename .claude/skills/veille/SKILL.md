---
name: veille
description: Fait une veille technique sur un sujet (framework, outil, langage, domaine) — recherche sur des sources primaires, consignation des sources dans le dépôt ~/code/veille, puis article web publié en artefact Claude, mélange d'infographies et d'article minimaliste. À utiliser quand l'utilisateur demande une veille, « où en est X », « quoi de neuf dans X depuis… », ou les changements majeurs d'un outil sur une période.
argument-hint: "<sujet> [période, ex. « 6 mois » ou « depuis 2026-06-01 »] (défaut : depuis la dernière veille du sujet, sinon 12 mois)"
---

# Veille technique

Arguments : $ARGUMENTS. Le **sujet** est le texte libre ; une **période** explicite (« 6 mois », « depuis
2026-06-01 ») la fixe. Sinon : depuis la date de la dernière veille du même sujet dans le dépôt, à défaut 12 mois.

Le skill vit dans le dépôt `~/code/veille` (GitHub `adrien-chinour/veille`, public, site
<https://adrien-chinour.github.io/veille/>), dans `.claude/skills/veille/`. Lire le `CLAUDE.md` du dépôt **en
entier avec l'outil Read** avant tout : il fixe la structure, le contrat de l'article et les règles.

## 1. Situer la veille

1. Chercher une veille précédente sur le sujet : `grep -il "^sujet:.*<mot>" ~/code/veille/veilles/*/sources.md`.
   Si elle existe, lire son `sources.md` : la période commence à sa date, et sa section « Prochaine veille »
   donne les points à suivre en priorité.
2. Fixer `DATE` (aujourd'hui, `AAAA-MM-JJ`), le `slug` (kebab-case court, ex. `react-nextjs`) et la période.
3. Ouvrir le worktree : `git -C ~/code/veille fetch -q origin && git -C ~/code/veille worktree add
   ~/code/.worktrees/veille/veille/<DATE>-<slug> -b veille/<DATE>-<slug> origin/main`. Tout le travail se fait
   dans ce worktree, jamais dans le checkout principal.

## 2. Rechercher

- Ne jamais répondre de mémoire sur l'état actuel : la date de coupure du modèle est dépassée. Tout fait de
  l'article vient d'une page lue pendant cette veille ; un rappel de mémoire est marqué comme tel et va dans
  « Non vérifié ».
- `WebSearch` en mode `extended` pour l'état actuel (dernières versions, annonces), plusieurs requêtes dans le
  même tour.
- Puis lire les **sources primaires** (blog officiel, notes de version, changelog, avis de sécurité, RFC) avec
  `WebFetch` ou l'agent `web-fetch`, un agent par famille de sources, en parallèle. Leur demander dates, faits et
  chiffres exacts, rien d'autre ; et la liste des pages qu'ils n'ont pas pu lire.
- Une source tierce (agrégateur, Wikipédia, article de blog) ne sert que si aucune source primaire ne donne le
  fait ; elle est marquée `tierce`. Deux sources en désaccord : le dire dans l'article, en une ligne.
- Couvrir au minimum : versions sorties (mineures et majeures) avec dates, nouveautés qui changent la façon de
  travailler, changements cassants et dépréciations, sécurité, gouvernance ou écosystème, ce qui est annoncé.

## 3. Consigner les sources

Écrire `veilles/<DATE>-<slug>/sources.md` dans le worktree, sur le modèle de la dernière veille du dépôt :

- en-tête YAML `sujet`, `date` (= `DATE`), `periode` (`AAAA-MM-JJ au AAAA-MM-JJ`), `artefact` (URL, remplie à
  l'étape 4) ;
- `## Synthèse` : trois à cinq lignes ;
- `## Sources` : tableau `# | Source | Type (officielle, tierce) | Publiée | Lue le | Ce qu'on en tire`, une ligne
  par page réellement lue ; les numéros sont ceux des renvois de l'article ;
- `## Non vérifié` : faits de sources tierces, rappels de mémoire, pages illisibles (code HTTP) ;
- `## Prochaine veille` : date de reprise et points à suivre (annonces sans date, bêtas, failles ouvertes).

## 4. Écrire et publier l'article

1. Appeler `Artifact` `action: "quickstart"` avec `intent: "other"` (une fois par session), puis lire
   `design.md` (à côté de ce fichier) et l'`index.html` de la veille la plus récente du dépôt : ils fixent le
   style maison, qui prime sur les cartes de couleurs génériques du quickstart.
2. Copier cet `index.html` vers `veilles/<DATE>-<slug>/index.html` et le réécrire : garder l'en-tête HTML, le
   `<style>`, le lien de retour, la structure des sections et le moteur de la frise ; remplacer le titre, le
   texte, les tableaux `EVENTS`, `LANES`, `GAINS` et les sections. Adapter les couloirs et l'infographie
   secondaire au sujet (voir `design.md`). Respecter le contrat de l'article du `CLAUDE.md` : la même page
   complète sert l'artefact et le site.
3. Ajouter la veille en tête de la liste de l'`index.html` racine (date, sujet, texte du `<h1>`, période).
4. Publier avec `Artifact` (`file_path` = l'article, `title` « Veille <sujet> », `icon` `article`, une phrase en
   `description`). Reporter l'URL dans l'en-tête `artefact` de `sources.md`.

## 5. Vérifier, committer, PR

1. `scripts/check.sh` doit passer dans le worktree (structure, page complète, présence dans l'index racine).
2. Relire l'article contre `sources.md` : chaque chiffre et chaque date de l'article figure dans le tableau des
   sources ou dans « Non vérifié ».
3. Commit `docs: veille <sujet> du <DATE>` (Conventional Commits, français), push de la branche, PR vers `main`
   avec le lien de l'artefact. Ne jamais fusionner : à la fusion, GitHub Pages sert la page sur
   `https://adrien-chinour.github.io/veille/veilles/<DATE>-<slug>/`.

## 6. Rendre compte

Répondre à l'utilisateur en quelques lignes : versions actuelles, trois à cinq changements majeurs, ce qui est
urgent, le lien de l'artefact, celui de la PR et l'adresse que la page aura sur le site, ce qui n'a pas pu
être vérifié. Puis l'entrée de journal du workspace (portée `code/veille`) comme pour toute tâche.
