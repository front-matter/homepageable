---
title: Working on the Rogue Scholar dashboard
description: The Rogue Scholar dashboard is taking shape. The statistics page has been renamed to dashboard, still linked from the Rogue Scholar footer. More work has been done to expose key indicators of the science blog archive, focussing on OpenSearch Search Facets.
date: '2025-03-10T00:00:00Z'
lastmod: '2025-03-29T13:05:26Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
keywords:
- Information Systems
- Information Systems and Management
- Scientific Computing and Data Management
doi: 10.53731/wtvvs-f4h04
rogueScholarId: ptwt2-6zt46
license: CC-BY-4.0
image: Bildschirmfoto-2025-03-10-um-17.43.27.png
nocite: '@fennerRogueScholarStatistics2025a'
---

The [Rogue Scholar dashboard](https://docs.rogue-scholar.org/dashboard) is taking shape. The statistics page has been renamed to *dashboard*, still linked from the Rogue Scholar footer. More work has been done to expose key indicators of the science blog archive, focussing on OpenSearch Search Facets.

The name change to *dashboard* was motivated by similar dashboards (e.g. THOR project [@daslerMonitorIdentifierLandscape2016], Europe PMC [@europepmcteamEuropePMCFunders2020], Charité Berlin [@bobrovWieFAIRSind2022]) that also show key indicators of metadata completeness and Open Science adoption.

## Rogue Scholar Search Facets

The InvenioRDM repository platform has several built-in search facets (aggregations) that we can reuse for the Rogue Scholar dashboard: faceting by language, resource type, and subject. The resource type is always **blog post**, and the **subject** facet is currently a combination of OECD subject areas such as biological sciences, and keywords such as urheberrecht (copyright).

![](Bildschirmfoto-2025-03-10-um-17.53.17.png)

With little effort, additional facets have been added: affiliations, funders, rights, author identifiers, and references. Affiliations are blog posts where authors have ROR affiliation identifiers; funders are blog posts with funding information using the funder ROR identifier; rights are blog posts with license information, and references are blog posts with references (with DOI, URL, or no identifier).

The facets make it very easy to filter Rogue Scholar blog posts by one or more criteria, e.g. German-language blog posts with author identifiers from the subject area law ([129 posts](https://rogue-scholar.org/search?q=&f=author_identifiers%3Aorcid&f=language%3Adeu&f=subject%3ALaw&l=list&p=1&s=10&sort=newest) today). They also make it easy to build a dashboard showing this information as clickable visualizations.

![](Bildschirmfoto-2025-03-10-um-18.07.36.png)

You can see in this example that Rogue Scholar blog posts have excellent adoption of ORCID and ROR identifiers, but only a small number of blog posts include funding information.

More work is needed to filter blog posts by publication year, to separate keywords from OECD subject areas, and to filter by blog posts with citations. As these facets are useful for all repositories using the InvenioRDM repository software, I have started a conversation with other repositories in the InvenioRDM community.
