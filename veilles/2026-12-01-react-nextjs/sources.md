---
sujet: React et Next.js
date: 2026-12-01
periode: 2025-12-01 au 2026-12-01
artefact: https://claude.ai/artifact/XdjKGmpSk93CoqodmfFyHX
---
# React et Next.js

## Synthèse

React est en 19.3 (19.3.1 le 14 oct. 2026), Next.js en 16.4 (16.4.6 le 9 nov. 2026). Pas de version majeure
dans la période. Faits marquants : failles critiques des React Server Components (CVE-2025-55182, CVSS 10),
React Foundation, View Transitions et Fragment Refs stables, Cache Components par défaut dans `create-next-app`.

## Sources

| # | Source | Type | Publiée | Lue le | Ce qu'on en tire |
|---|---|---|---|---|---|
| 1 | [React 19.3](https://react.dev/blog/2026/09/09/react-19-3) | officielle | 2026-09-09 | 2026-12-01 | `<ViewTransition>`, Fragment Refs stables, `browser()`, Context dans les RSC, Strict Mode à l'hydratation |
| 2 | [Critical Security Vulnerability in RSC](https://react.dev/blog/2025/12/03/critical-security-vulnerability-in-react-server-components) | officielle | 2025-12-03 | 2026-12-01 | CVE-2025-55182, RCE, CVSS 10 ; corrigé en 19.0.1, 19.1.2, 19.2.1 |
| 3 | [DoS and Source Code Exposure in RSC](https://react.dev/blog/2025/12/11/denial-of-service-and-source-code-exposure-in-react-server-components) | officielle | 2025-12-11 (maj 2026-01-26) | 2026-12-01 | CVE-2025-55184, -67779, -55183, CVE-2026-23864 ; versions sûres 19.0.4, 19.1.5, 19.2.4 |
| 4 | [The React Foundation](https://react.dev/blog/2026/02/24/the-react-foundation) | officielle | 2026-02-24 | 2026-12-01 | React, React Native, JSX transférés à la fondation (Linux Foundation) |
| 5 | [VersionLog React](https://versionlog.com/react/) | tierce | — | 2026-12-01 | 19.3.1 au 2026-10-14 |
| 6 | [Next.js Blog](https://nextjs.org/blog) | officielle | — | 2026-12-01 | Liste des versions, dont 16.1 (index seulement), et des 8 bulletins de sécurité Next.js de la période (2025-12-03, 2025-12-11, 2026-07-20, 2026-08-25, 2026-09-22, 2026-09-30, 2026-10-14, 2026-11-03) |
| 7 | [Next.js 16.2](https://nextjs.org/blog/next-16-2) | officielle | 2026-03-18 | 2026-12-01 | Démarrage dev −87 %, rendu HTML des RSC 25 à 60 % plus rapide, Adapters stables, `next start --inspect` |
| 8 | [Next.js 16.3](https://nextjs.org/blog/next-16-3) | officielle | 2026-08-03 | 2026-12-01 | Mémoire dev jusqu'à −90 %, cache de build, streams Node natifs (jusqu'à +22 % de requêtes), Instant Navigations, TypeScript 7, `AGENTS.md` |
| 9 | [Next.js 16.4](https://nextjs.org/blog/next-16-4) | officielle | 2026-10-06 | 2026-12-01 | Cache Components par défaut, `ensureStatic`, `next upgrade --agent`, cache disque Turbopack 20 à 25 % plus petit, défaut de Next 17 |
| 10 | [Wikipédia Next.js](https://en.wikipedia.org/wiki/Next.js) | tierce | — | 2026-12-01 | 16.4.6 au 2026-11-09 |

## Non vérifié

- Numéros de patch 19.3.1 et 16.4.6 : sources tierces, pas confirmés sur npm.
- Rappel d'octobre 2025 (React 19.2, Compiler 1.0, Next.js 16) : de mémoire, hors période, aucune source lue.
- `CHANGELOG.md` de React : HTTP 503 au moment de la lecture.
- Billet Next.js 16.1 non ouvert : contenu tiré de l'index du blog.

## Prochaine veille

- Reprendre à partir du 2026-12-01.
- Suivre : annonce de Next.js 17, React Conf et gouvernance de la React Foundation, nouveaux bulletins RSC.
