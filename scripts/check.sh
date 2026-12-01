#!/usr/bin/env bash
# check.sh — validate the veilles layout: one AAAA-MM-JJ-<slug> folder per veille, holding sources.md
# (closed YAML header with sujet, date, periode, artefact; date equal to the folder prefix) and index.html
# (complete HTML document with exactly one <h1>), and listed in the root index.html.
set -euo pipefail
cd "$(dirname "$0")/.."
errors=0
fail() { printf 'ERREUR  %s\n' "$1"; errors=$((errors + 1)); }
shopt -s nullglob
for dir in veilles/*/; do
  dir="${dir%/}"; name="$(basename "$dir")"; before=$errors
  [[ "$name" =~ ^([0-9]{4}-[0-9]{2}-[0-9]{2})-[a-z0-9]+(-[a-z0-9]+)*$ ]] || { fail "$name : nom attendu AAAA-MM-JJ-<slug>"; continue; }
  day="${BASH_REMATCH[1]}"

  article="$dir/index.html"
  if [[ -f "$article" ]]; then
    h1_count="$(grep -oE '<h1[ >]' "$article" | wc -l)"
    [[ "$h1_count" -eq 1 ]] || fail "$name : index.html doit contenir exactement un <h1> (trouvé : $h1_count)"
    # GitHub Pages serves the file as is: it must be a complete document.
    head -1 "$article" | grep -qi '^<!doctype html>' || fail "$name : index.html doit commencer par <!doctype html>"
    grep -q '<meta charset="utf-8">' "$article" || fail "$name : <meta charset=\"utf-8\"> absent de index.html"
    grep -q '<meta name="viewport"' "$article" || fail "$name : <meta name=\"viewport\"> absent de index.html"
  else
    fail "$name : index.html manquant"
  fi
  grep -qF "href=\"veilles/$name/\"" index.html || fail "$name : absente de l'index.html racine"

  src="$dir/sources.md"
  [[ -f "$src" ]] || { fail "$name : sources.md manquant"; continue; }
  [[ "$(head -1 "$src")" == "---" ]] || { fail "$name : sources.md sans en-tête YAML"; continue; }
  # The header must be closed by a second '---' line, otherwise body lines would pass for header keys.
  awk 'NR>1 && /^---$/ {found=1; exit} END {exit !found}' "$src" || { fail "$name : en-tête YAML non fermé (--- manquant)"; continue; }
  header="$(awk 'NR>1 && /^---$/ {exit} NR>1' "$src")"
  for key in sujet date periode artefact; do
    grep -qE "^$key: .+" <<<"$header" || fail "$name : clé '$key' absente de l'en-tête"
  done
  grep -qE "^date: $day$" <<<"$header" || fail "$name : la date de l'en-tête diffère du dossier ($day)"
  grep -qE '^## Sources$' "$src" || fail "$name : section « ## Sources » absente"
  (( errors == before )) && printf 'OK      %s\n' "$name"
done
exit $(( errors > 0 ))
