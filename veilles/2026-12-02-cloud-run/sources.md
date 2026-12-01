---
sujet: Cloud Run (GCP)
date: 2026-12-02
periode: 2026-01-01 au 2026-12-01
artefact: https://claude.ai/artifact/HQhnmmowAccd9evQJPmGmN
---
# Cloud Run (GCP)

## Synthèse

50 entrées de release notes en 2026 (22 GA, 28 Preview, aucune en mai). Cloud Run vise les agents IA : serveur MCP
en GA, GPU RTX PRO 6000 en GA, sandboxes et Cloud Run instances (7 jours) en Preview. Plafonds de dépense en GA, jobs
différés 30 % moins chers, worker pools en GA, multi-région avec bascule en GA, IAP sans load balancer. Sept runtimes
retirés dans l'année, dont Node.js 20 ; PHP 8.2 déprécié au 31 décembre. Trois bulletins critiques (PHP, JDK).

## Sources

| # | Source | Type | Publiée | Lue le | Ce qu'on en tire |
|---|---|---|---|---|---|
| 1 | [Cloud Run release notes](https://docs.cloud.google.com/run/docs/release-notes) | officielle | continue | 2026-12-02 | Toutes les entrées datées et leur statut, 50 entrées |
| 2 | [Blog serverless](https://cloud.google.com/blog/products/serverless) | officielle | — | 2026-12-02 | Liste des articles |
| 3 | [What's new for Cloud Run at Next '26](https://cloud.google.com/blog/products/serverless/whats-new-for-cloud-run-at-next26) | officielle | 2026-04-22 | 2026-12-02 | Annonces Next '26, développeurs actifs doublés |
| 4 | [Cloud Run pricing](https://cloud.google.com/run/pricing) | officielle | non datée | 2026-12-02 | Prix CPU des services, jobs différés et worker pools |
| 5 | [Cloud Run quotas](https://docs.cloud.google.com/run/quotas) | officielle | non datée | 2026-12-02 | Limites par instance, requêtes, jobs |
| 6 | [Introducing Cloud Run instances](https://cloud.google.com/blog/products/serverless/introducing-cloud-run-instances) | officielle | 2026-08-28 | 2026-12-02 | 7 jours, 5,70 $ par mois pour 1 vCPU et 1 Gio |
| 7 | [NVIDIA RTX PRO 6000 on Cloud Run](https://cloud.google.com/blog/products/serverless/cloud-run-supports-nvidia-rtx-6000-pro-gpus-for-ai-workloads) | officielle | 2026-02-03 | 2026-12-02 | 44 vCPU, 176 Go, 96 Go de mémoire GPU |
| 8 | [Multi-region Cloud Run services](https://cloud.google.com/blog/products/serverless/cloud-run-multi-region-services-enhanced-for-high-availability) | officielle | 2026-07-21 | 2026-12-02 | GA multi-région, coût |
| 9 | [GPU support for services](https://docs.cloud.google.com/run/docs/configuring/services/gpu) | officielle | non datée | 2026-12-02 | Régions et minimums par GPU |
| 10 | [Runtime support](https://docs.cloud.google.com/run/docs/runtime-support) | officielle | non datée | 2026-12-02 | Dates de dépréciation et de retrait |
| 11 | [Cloud Run functions release notes](https://docs.cloud.google.com/functions/docs/release-notes) | officielle | continue | 2026-12-02 | VPC egress des fonctions, outil de mise à niveau 1st gen |
| 12 | [Execution environments](https://docs.cloud.google.com/run/docs/configuring/execution-environments) | officielle | non datée | 2026-12-02 | Aucune dépréciation de gen1 |
| 13 | [Security bulletins](https://docs.cloud.google.com/support/bulletins) | officielle | continue | 2026-12-02 | GCP-2026-055, 070, 071, 082, 089, 090 |

## Non vérifié

- Décomptes GA / Preview / entrées par mois : comptage manuel des release notes, pas un chiffre publié.
- Release notes : derniers 3 727 caractères non lus (entrées antérieures à fin 2025).
- Bulletins GCP-2026-001 à 022 non vérifiés explicitement (page de 458 000 caractères, lue jusqu'à 200 000).
- Limite de 8 vCPU et 32 Gio par instance contre 44 vCPU et 176 Go avec RTX PRO 6000 : le plafond ne vaut probablement pas pour les instances GPU.
- Prix des sandboxes, des GPU fractionnés et des instances (hors l'exemple à 5,70 $) : introuvables.
- Page de tarification non datée : aucun changement de prix daté identifié.

## Prochaine veille

- Reprendre à partir du 2026-12-01.
- Suivre : GA des sandboxes, des instances, de SSH, des GPU fractionnés et des URL `*.cloud.run` ; service bindings annoncés à Next '26 ; retraits de Go 1.24, Python 3.10, .NET 8 et PHP 8.2 au premier semestre 2027 ; date éventuelle de fin des fonctions 1st gen.
