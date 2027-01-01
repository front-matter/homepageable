---
title: Rogue Scholar meets the InvenioRDM community
description: Next week the InvenioRDM community will meet in Hamburg for five days to discuss the open source repository platform. Front Matter has been part of the InvenioRDM community since August 2021, and Rogue Scholar relaunched on the InvenioRDM platform in October 2024.
date: '2025-03-19T00:00:00Z'
lastmod: '2025-03-19T12:50:32Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Meeting Report
- Rogue Scholar
- InvenioRDM
keywords:
- Information Systems
- Information Systems and Management
- Academic Publishing and Open Access
doi: 10.53731/1aw0b-pr243
rogueScholarId: 90b4z-rb126
license: CC-BY-4.0
image: photo-1586426552479-09c1d8da507a.jpg
---

Next week the [InvenioRDM community](https://inveniordm.docs.cern.ch/) will meet in Hamburg for five days to discuss the open source repository platform. Front Matter has been part of the InvenioRDM community since August 2021 [@fennerFirstInvenioRDMLongTerm2021], and Rogue Scholar relaunched on the InvenioRDM platform in October 2024 [@fennerRogueScholarMigration2024a].

The last workshop of the InvenioRDM partners took place [@InvenioRDMPartnerMeetinga] in March 2024 in Münster, so this is the first meetup where I am running a production instance of InvenioRDM. I hope to share some of the things I learned running Rogue Scholar, talk about the customizations that may be of interest to other InvenioRDM instances, and ask many questions. On the first day of the workshop we will have a session where InvenioRDM instances can present the highlights of what they are doing in 5 minutes, and today I have uploaded my slides [@RogueScholarInvenioRDM2025] to Zenodo, which is of course the repository where it all started. Here are some of the special Rogue Scholar features I want to highlight:

- All records are scholarly blog posts, in multiple languages and covering all subject areas. This makes Rogue Scholar different from both an institutional repository (research outputs from a specific institution) and a disciplinary repository (research outputs in a specific subject area). Rogue Scholar is similar to preprint servers such as [arXiv](https://arxiv.org/) or [bioRxiv](https://www.biorxiv.org/), but with a broader scope in the subject area.
- Almost everything in Rogue Scholar is automated, from extracting content and metadata from participating blogs, to uploading content to Rogue Scholar and DOI registration with Crossref.
- Rogue Scholar offers full-text search of all its content, a functionality that is not common in other InvenioRDM instances. The main reason for this is of course that full-text search is difficult to implement if content is not text, or in formats where searching is difficult (e.g. CSV or PDF).
- Rogue Scholar tracks the citations of its content and [shows them to users](https://rogue-scholar.org/search?q=citations%3A%2A&l=list&p=1&s=10&sort=oldest). This is done differently from other InvenioRDM instances, as Rogue Scholar uses DOIs from Crossref rather than DataCite and takes advantage of the [Crossref Cited-by service](https://www.crossref.org/services/cited-by/).
- More recently Rogue Scholar has improved the faceting/aggregation of search results, e.g. by affiliation or publication year. This makes it very easy to visualize key repository indicators in a dashboard [@fennerWorkingRogueScholar2025].

Some of the questions I have for the InvenioRDM community include:

- further consolidation of Python package management with [uv](https://docs.astral.sh/uv/), including support for the *site* local folder,
- improve Javascript bundling by replacing webpack with a modern alternative such as [Rspack](https://rspack.dev/),
- override UI React components. [Documented](https://inveniordm.docs.cern.ch/develop/howtos/override_components/) but I am struggling with the workflow,
- using other programming languages besides Python and React/Javascript for InvenioRDM, in particular Golang,
- simpler ways to collect use COUNTER-compliant usage stats (views and downloads) that don't use log file processing,
- interest in simplifying the InvenioRDM stack by replacing Elasticsearch/Opensearch with the [pg_search](https://www.paradedb.com/) Postgres extension.

If you are a Rogue Scholar user and have topics or questions I should discuss in Hamburg, let me know via [email](mailto:info@rogue-scholar.org) or [Slack](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA).
