# Design des articles de veille

Le style est fixe pour que toutes les veilles forment une série. L'`index.html` de chaque veille en est
l'implémentation (la première : `veilles/2026-12-01-react-nextjs/`) : on garde le `<style>` tel quel et on n'y
ajoute que ce que le sujet exige. L'`index.html` racine du site reprend les mêmes polices et couleurs.

## Principe

Une page de revue technique : une colonne de lecture calme, des infographies qui prennent toute la largeur, des
notes en marge. Le texte est minimaliste ; les graphiques portent les dates, les chiffres et les comparaisons.

## Typographie et couleurs

- Titres et texte : Spectral (500 pour les titres, 400 pour le texte, 17px). Chiffres, légendes, tableaux,
  notes et infographies : Inter.
- Fond blanc, encre `#14110f`, outremer `#1d2bd8` pour l'accent et la série principale, rouge `#d7263d` réservé à
  la sécurité et aux ruptures. Nuit : fond `#0d0e18`, accent `#8a93ff`, rouge `#ff6b7c`. Toutes les couleurs
  passent par les variables `light-dark()` de l'exemple.
- Pas de dégradé, pas d'ombre, pas d'emoji, pas de libellé en capitales espacées.

## Structure, dans l'ordre

1. **En-tête** : ligne « Veille <sujet>, de <mois> à <mois>. Rédigée le <date>. », titre qui énonce le constat
   principal (pas le nom du sujet), chapô de deux phrases.
2. **Frise** pleine largeur à l'échelle réelle du temps : un couloir par produit, plus un couloir rouge
   « Sécurité » s'il y a des avis. Versions mineures en points pleins et étiquetés, correctifs en petits cercles,
   événements non techniques (gouvernance) en losange. Une seule annotation, sur l'événement le plus grave.
3. **Rangée de chiffres** filetée : trois ou quatre chiffres clés (dernières versions, score de faille, compte
   d'événements), le rouge seulement pour la sécurité.
4. **« Ce qu'il faut faire »** : liste à cocher des actions concrètes, en premier, avec renvois aux sources.
5. **Une section par changement majeur**, titre = le point de la section. Texte court, sous-titres en Inter,
   `code` pour les API. Une note en marge par section au plus (gouvernance, nuance, chose à vérifier).
6. **Deux infographies secondaires au plus**, choisies selon le contenu :
   - gains chiffrés : barres horizontales HTML (`GAINS`), valeur dans sa propre colonne ;
   - trajectoire d'une fonctionnalité (option, puis défaut, puis obligatoire) : la route à stations (`.route`),
     dernière station en pointillé si elle n'est qu'annoncée ;
   - comparaison de versions : tableau fileté `Version | Date | Ce qui compte`.
7. **Sources** numérotées, mêmes numéros que `sources.md` ; une source tierce le dit entre parenthèses.

## Règles d'écriture

- Français, présent, phrases courtes. Pas de superlatifs ni de formules d'annonce.
- Chaque fait a un renvoi `<sup>` vers sa source, ou une note « À vérifier » s'il vient de mémoire.
- Ce qui n'est qu'annoncé est écrit comme tel, avec sa source.

## Contraintes techniques

- Doit tenir à 400px et à 700px : la frise réduit ses étiquettes (mois un sur trois, correctifs sans libellé)
  sous 620px ; route et barres passent en vertical sous 700px.
- Script dans un bloc `{ }`, données en tableaux, dessin dans un `ResizeObserver`. Commentaires de code en
  anglais.
