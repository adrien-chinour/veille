---
sujet: Cloud Load Balancing (GCP)
date: 2026-12-02
periode: 2026-01-01 au 2026-12-01
artefact: https://claude.ai/artifact/M2CJeakVwk2Go7Kf9Sx9kK
---
# Cloud Load Balancing (GCP)

## Synthèse

43 entrées de release notes en 2026 (16 GA, 21 Preview, 6 autres), 8 fonctionnalités passées de Preview à GA.
Échange de clés post-quantique actif par défaut depuis octobre 2026, certificats gérés par Google à 45 jours.
Routage regex et SNI en GA, IPv6 frontend en GA sur six load balancers régionaux, NLB passthrough global et Global
Front End en Preview. Aucun bulletin de sécurité ne vise les load balancers. Pas de date de fin pour les LB classiques.

## Sources

| # | Source | Type | Publiée | Lue le | Ce qu'on en tire |
|---|---|---|---|---|---|
| 1 | [Cloud Load Balancing release notes](https://cloud.google.com/load-balancing/docs/release-notes) | officielle | 2026-01-16 au 2026-11-23 | 2026-12-02 | Fonctionnalités, statuts, 43 entrées, post-quantique, 45 jours, IPv6, regex, SNI |
| 2 | [Service Extensions release notes](https://cloud.google.com/service-extensions/docs/release-notes) | officielle | 2026-04-09 au 2026-10-23 | 2026-12-02 | Agent Gateway, ext_authz, Global Front End |
| 3 | [Cloud Armor release notes](https://cloud.google.com/armor/docs/release-notes) | officielle | 2026-02-13 au 2026-11-16 | 2026-12-02 | Corps 64 ko, CRS 4.22, rate limiting |
| 4 | [Cloud CDN release notes](https://cloud.google.com/cdn/docs/release-notes) | officielle | 2026-03-30 au 2026-08-19 | 2026-12-02 | Politiques de cache, CDN pour GKE Gateway |
| 5 | [Certificate Manager release notes](https://cloud.google.com/certificate-manager/docs/release-notes) | officielle | 2026-05-19 au 2026-10-14 | 2026-12-02 | Certificats à 45 jours, 2nd gen |
| 6 | [What's new in cloud networking at Next 26](https://cloud.google.com/blog/products/networking/whats-new-in-cloud-networking-at-next26) | officielle | 2026-04-22 | 2026-12-02 | Inference Gateway (TTFT −35 %), Agent Gateway, Global Front End (TCO −15 %) |
| 7 | [GKE release notes](https://cloud.google.com/kubernetes-engine/docs/release-notes) | officielle | 2026 | 2026-12-02 | SNI GKE Gateway, subsetting par défaut en 1.36 |
| 8 | [Migration classique vers global](https://docs.cloud.google.com/load-balancing/docs/https/migrate-to-global) | officielle | non datée | 2026-12-02 | Aucune date de fin, rollback 90 jours |
| 9 | [Cloud Load Balancing pricing](https://cloud.google.com/load-balancing/pricing) | officielle | non datée | 2026-12-02 | Aucun changement daté |
| 10 | [Security bulletins](https://cloud.google.com/support/bulletins) | officielle | 2026 | 2026-12-02 | Aucun bulletin LB ; GCP-2026-089 (NGINX) avec mitigation par ALB |

## Non vérifié

- Comptage GA / Preview / autres : classification faite à la lecture des entrées, pas un chiffre publié par Google.
- Post-quantique : phase 2 annoncée pour octobre 2026, release note datée du 2026-11-16.
- Global Front End : 2026-08-19 dans les notes LB, Armor et CDN, 2026-08-20 dans Service Extensions ; aucun prix publié.
- Page de tarification non datée : un changement de prix en 2026 n'est ni confirmé ni exclu.
- Sources tierces sur la migration classique vers global (coupures constatées) : non retenues.

## Prochaine veille

- Reprendre à partir du 2026-12-01.
- Suivre : GA du NLB passthrough global, de Global Front End et du traçage ; phase 3 du post-quantique (octobre 2027) ; date de fin éventuelle des LB classiques ; annonces Next '26 encore « soon » (adaptive protection pour les NLB, Cloud NGFW sur ALB internes).
