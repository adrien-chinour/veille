---
sujet: Cloud SQL (GCP)
date: 2026-12-02
periode: 2026-01-01 au 2026-12-01
artefact: https://claude.ai/artifact/8GCSXbpmCACtgE9cmuuWJA
---
# Cloud SQL (GCP)

## Synthèse

MySQL 9.7 en GA (13 août), SQL Server 2025 en GA (6 avril), deux vagues de mineures PostgreSQL jusqu'à 18.6.
Serveur MCP en GA pour les trois moteurs, blue-green MySQL en GA, PSC par défaut dans les nouveaux projets.
21 lancements GA et 16 Preview ; 201 entrées de release notes. PostgreSQL 13 facturé en support étendu depuis le
1er février 2026 ; MySQL 8.0 le sera au 1er janvier 2027, PostgreSQL 14 au 1er février 2027. Un bulletin de sécurité
(eMudhra) et un changement cassant sur les rôles de lecture (export retiré).

## Sources

| # | Source | Type | Publiée | Lue le | Ce qu'on en tire |
|---|---|---|---|---|---|
| 1 | [Cloud SQL for MySQL release notes](https://cloud.google.com/sql/docs/mysql/release-notes) | officielle | dernière entrée 2026-11-17 | 2026-12-02 | MySQL 9.7, blue-green, MCP, PSC, eMudhra, 78 entrées |
| 2 | [Cloud SQL for PostgreSQL release notes](https://cloud.google.com/sql/docs/postgres/release-notes) | officielle | dernière entrée 2026-11-16 | 2026-12-02 | Mineures, pgvector 0.8.5, vector assist désactivé, 72 entrées |
| 3 | [Cloud SQL for SQL Server release notes](https://cloud.google.com/sql/docs/sqlserver/release-notes) | officielle | dernière entrée 2026-11-09 | 2026-12-02 | SQL Server 2025, read pools, fin de vie de 2017, 51 entrées |
| 4 | [Database version policies](https://cloud.google.com/sql/docs/db-versions) | officielle | 2026-11-24 | 2026-12-02 | Calendrier du support standard et étendu |
| 5 | [Extended support (MySQL)](https://cloud.google.com/sql/docs/mysql/extended-support) | officielle | 2026-11-24 | 2026-12-02 | Règles du support étendu |
| 6 | [Extended support (PostgreSQL)](https://cloud.google.com/sql/docs/postgres/extended-support) | officielle | 2026-11-24 | 2026-12-02 | Même politique, versions PostgreSQL |
| 7 | [Cloud SQL pricing](https://cloud.google.com/sql/pricing) | officielle | non datée | 2026-12-02 | Prix du support étendu en us-central1 |
| 8 | [Security bulletins](https://cloud.google.com/support/bulletins) | officielle | 2026 | 2026-12-02 | GCP-2026-071 (eMudhra), seul bulletin 2026 citant Cloud SQL |
| 9 | [Cloud SQL security bulletins](https://cloud.google.com/sql/docs/security-bulletins) | officielle | — | 2026-12-02 | Seulement des bulletins 2023 |
| 10 | [Google Cloud Next 2026 Wrap Up](https://cloud.google.com/blog/topics/google-cloud-next/google-cloud-next-2026-wrap-up) | officielle | 2026-04-25 | 2026-12-02 | Annonces Next '26 touchant Cloud SQL |
| 11 | [Cloud SQL for MySQL blue-green deployments](https://cloud.google.com/blog/products/databases/cloud-sql-blue-green-deployments) | officielle | 2026-10-29 | 2026-12-02 | Blue-green, PostgreSQL « coming soon » |
| 12 | [Database Center improvements from Next '26](https://cloud.google.com/blog/products/databases/database-center-improvements-from-next26) | officielle | 2026-05-12 | 2026-12-02 | Database Center pour Cloud SQL |

## Non vérifié

- MySQL 9.7 : début du support standard le 2026-08-06 dans db-versions, GA le 2026-08-13 dans les release notes.
- Blue-green : le blog du 2026-10-29 parle de Preview, les release notes passent en GA le 2026-11-17.
- Décomptes GA / Preview (dédoublonnés entre moteurs) et entrées par moteur : comptages faits à la lecture.
- Coût mensuel de l'exemple (4 vCPU, HA) : calcul à partir du tarif horaire, 730 heures par mois.
- Tarifs du support étendu relevés en us-central1 seulement.

## Prochaine veille

- Reprendre à partir du 2026-12-01.
- Suivre : MySQL 8.0 en support étendu (2027-01-01), PostgreSQL 14 (2027-02-01), SQL Server 2017 (création bloquée le 2027-04-12, fin de vie le 2027-10-13) ; blue-green pour PostgreSQL ; retour de vector assist ; correctif eMudhra en maintenance libre-service ; Next '27 du 13 au 15 avril 2027.
