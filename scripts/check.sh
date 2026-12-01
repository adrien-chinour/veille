#!/usr/bin/env bash
# check.sh — vérifie la structure des veilles : un dossier AAAA-MM-JJ-<slug> par veille, avec sources.md
# (en-tête sujet, date, periode, artefact ; date égale au préfixe du dossier) et article.html.
set -euo pipefail
cd "$(dirname "$0")/.."
errors=0
fail() { printf 'ERREUR  %s\n' "$1"; errors=$((errors + 1)); }
shopt -s nullglob
for dir in veilles/*/; do
  dir="${dir%/}"; name="$(basename "$dir")"; before=$errors
  [[ "$name" =~ ^([0-9]{4}-[0-9]{2}-[0-9]{2})-[a-z0-9]+(-[a-z0-9]+)*$ ]] || { fail "$name : nom attendu AAAA-MM-JJ-<slug>"; continue; }
  day="${BASH_REMATCH[1]}"
  [[ -f "$dir/article.html" ]] || fail "$name : article.html manquant"
  src="$dir/sources.md"
  [[ -f "$src" ]] || { fail "$name : sources.md manquant"; continue; }
  [[ "$(head -1 "$src")" == "---" ]] || { fail "$name : sources.md sans en-tête YAML"; continue; }
  header="$(awk 'NR>1 && /^---$/ {exit} NR>1' "$src")"
  for key in sujet date periode artefact; do
    grep -qE "^$key: .+" <<<"$header" || fail "$name : clé '$key' absente de l'en-tête"
  done
  grep -qE "^date: $day$" <<<"$header" || fail "$name : la date de l'en-tête diffère du dossier ($day)"
  grep -qE '^## Sources$' "$src" || fail "$name : section « ## Sources » absente"
  (( errors == before )) && printf 'OK      %s\n' "$name"
done
exit $(( errors > 0 ))
