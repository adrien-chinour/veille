---
sujet: PHP
date: 2026-12-01
periode: 2026-01-01 au 2026-12-01
artefact: https://claude.ai/artifact/QmEx4K48sm2npcLBARrnBw
---
# PHP

## Synthèse

PHP 8.6.0 sort le 19 novembre 2026 (application partielle de fonctions, Polling API, `Time\Duration`, `clamp()`,
nouveaux défauts de session). Douze releases correctives, dont six de sécurité : deux RCE à CVSS 9,2 le 21 octobre,
18 CVE corrigées par 8.5.13 le 19 novembre. Licence passée en BSD-3-Clause, génériques rejetés. PHP 8.2 en fin de
vie le 31 décembre 2026. Composer 2.10 et 2.11 et Packagist renforcent la chaîne d'approvisionnement.

## Sources

| # | Source | Type | Publiée | Lue le | Ce qu'on en tire |
|---|---|---|---|---|---|
| 1 | [Supported Versions](https://www.php.net/supported-versions.php) | officielle | — | 2026-12-01 | Support actif et sécurité de 8.2 à 8.6 |
| 2 | [Releases](https://www.php.net/releases/) | officielle | — | 2026-12-01 | Patchs 2026 par branche (page tronquée) |
| 3 | [Accueil php.net](https://www.php.net/) | officielle | — | 2026-12-01 | 8.6.0 et patchs du 19 nov. |
| 4 | [News Archive 2026](https://www.php.net/archive/2026.php) | officielle | 2026 | 2026-12-01 | 12 dates de release, 6 de sécurité, pré-versions 8.6, avis du 23 et 26 oct. |
| 5 | [PHP 8.6 Release](https://www.php.net/releases/8.6/en.php) | officielle | 2026-11-19 | 2026-12-01 | Fonctionnalités, performances sans chiffres, dépréciations, ruptures |
| 6 | [PHP 8.5 Release](https://www.php.net/releases/8.5/en.php) | officielle | 2025-11-20 | 2026-12-01 | Point de départ, hors période |
| 7 | [Index des RFC](https://wiki.php.net/rfc) | officielle | — | 2026-12-01 | 28 RFC pour 8.6 contre 25, RFC rejetées en 2026, 8.7, 9.0, votes en cours |
| 8 | [RFC Partial Function Application v2](https://wiki.php.net/rfc/partial_function_application_v2) | officielle | 2025-12-05 | 2026-12-01 | 33-0 |
| 9 | [RFC clamp v2](https://wiki.php.net/rfc/clamp_v2) | officielle | 2025-11-15 | 2026-12-01 | 23-3, 6 abstentions |
| 10 | [RFC Polling API](https://wiki.php.net/rfc/poll_api) | officielle | 2026-06-03 | 2026-12-01 | 33-1, 4 abstentions |
| 11 | [RFC Deprecations for PHP 8.6](https://wiki.php.net/rfc/deprecations_php_8_6) | officielle | 2026-08-09 | 2026-12-01 | `return` dans `finally` 39-3, `list()` rejeté 23-23 (page tronquée) |
| 12 | [RFC PHP License Update](https://wiki.php.net/rfc/php_license_update) | officielle | 2026-03-31 | 2026-12-01 | BSD-3-Clause, 51-0, 2 abstentions |
| 13 | [RFC Bound-Erased Generic Types](https://wiki.php.net/rfc/bound_erased_generic_types) | officielle | 2026-06-28 | 2026-12-01 | Rejetée 7-19, 10 abstentions |
| 14 | [GHSA-w8hw-w9fx-j79w](https://github.com/php/php-src/security/advisories/GHSA-w8hw-w9fx-j79w) | officielle | 2026-10-21 | 2026-12-01 | CVE-2026-109618, CVSS v4 9,2, versions corrigées |
| 15 | [Today's PHP Security Release](https://thephp.foundation/blog/2026/10/21/todays-php-security-release-and-how-were-strengthening-php-security/) | officielle | 2026-10-21 | 2026-12-01 | mod_php et FPM, fuite des CVE, 15 CVE de juillet à octobre, audit Calif |
| 16 | [Avis du 21 oct.](https://www.php.net/archive/2026.php) | officielle | 2026-10-21 | 2026-12-01 | CVE-2026-109619 |
| 17 | [ChangeLog PHP 8](https://www.php.net/ChangeLog-8.php) | officielle | 2026-11-19 | 2026-12-01 | 18 CVE dans 8.5.13 (page tronquée) |
| 18 | [Security advisories php-src](https://github.com/php/php-src/security/advisories) | officielle | 2026-11-19 | 2026-12-01 | Advisories critiques du 19 nov. (page 1 sur 9) |
| 19 | [Blog PHP Foundation](https://thephp.foundation/blog/) | officielle | 2026 | 2026-12-01 | Direction, Ecosystem Security Team |
| 20 | [Impact and Transparency Report 2025](https://thephp.foundation/blog/2026/05/27/impact-and-transparency-report-2025/) | officielle | 2026-05-27 | 2026-12-01 | 730 534 $ de dons, 11 développeurs, 42 % des commits |
| 21 | [PIE 1.5 Released](https://thephp.foundation/blog/2026/10/07/pie-1-5-released/) | officielle | 2026-10-07 | 2026-12-01 | Fonctionnalités de PIE 1.5 |
| 22 | [Composer 2.10.0](https://getcomposer.org/changelog/2.10.0) | officielle | 2026-05-28 | 2026-12-01 | Filtrage des malwares, fin du repli sur les sources |
| 23 | [Blog Packagist](https://blog.packagist.com/) | officielle | 2026 | 2026-12-01 | Composer 2.11 cooldown, versions immuables, intégrité, transparence, 200 milliards d'installations |
| 24 | [PHPUnit 13](https://phpunit.de/announcements/phpunit-13.html) | officielle | 2026-02-06 | 2026-12-01 | PHP 8.4 requis, `withConsecutive()` remplacé |
| 25 | [Unsupported Branches](https://www.php.net/eol.php) | officielle | — | 2026-12-01 | 8.1 en fin de vie le 2025-12-31 |

## Non vérifié

- Pages en 404 : RFC Duration (vote non vérifié).
- Pages tronquées à la lecture : `/releases/`, ChangeLog, RFC Deprecations 8.6, index des RFC, advisories (page 1 sur 9).
- php.net : 8.3.34 absente de la liste des releases ; pas d'annonce RC1 ni RC6 de 8.6.
- Nombre de failles du 19 nov. : 18 CVE au ChangeLog pour 8.5.13 ; sources tierces entre 12 et 18, découpage par branche non vérifié.
- Régression SOAP de 8.2.36 et 8.4.28 : source tierce seulement.
- Fins de support de Composer 2.9 et 2.10 : sources tierces non lues.
- Performances de 8.6 : aucun chiffre officiel.

## Prochaine veille

- Reprendre à partir du 2026-12-01.
- Suivre : fin de vie de 8.2 (2026-12-31), 8.4 en sécurité seule au 2027-01-01, calendrier de PHP 8.7, RFC en vote (JSON, enums Filter, `grapheme_str_pad()`), application de la licence BSD, rapport State of PHP 2026, résultats de l'audit Calif.
