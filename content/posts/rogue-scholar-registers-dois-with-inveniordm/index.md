---
title: Rogue Scholar now registers DOIs with InvenioRDM
description: This week, the Rogue Scholar science blog archive started registering DOIs and metadata with Crossref using the InvenioRDM repository platform rather than relying on external tooling. InvenioRDM has of course supported DOI registration with DataCite for a long time, so this adds another option for repositories hosting reports, preprints, dissertations, or other textual documents.
date: '2025-09-11T00:00:00Z'
lastmod: '2025-09-11T08:32:20Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
- InvenioRDM
keywords:
- Information Systems
- Information Systems and Management
- Academic Publishing and Open Access
doi: 10.53731/pk03d-24338
rogueScholarId: q4gww-bae42
license: CC-BY-4.0
image: photo-1657694815219-1b495178f426.jpg
---

This week, the [Rogue Scholar](https://rogue-scholar.org) science blog archive started registering DOIs and metadata with Crossref using the InvenioRDM repository platform rather than relying on external tooling. [InvenioRDM](https://inveniordm.docs.cern.ch/) has of course supported DOI registration with DataCite for a long time, so this adds another option for repositories hosting reports, preprints, dissertations, or other textual documents.

Rogue Scholar has registered content with Crossref since its launch two years ago (more than [45,000](https://docs.rogue-scholar.org/dashboard) blog posts to date), and migrated to the InvenioRDM repository platform 12 months ago [@fennerRogueScholarMigrates2024], but it always relied on external tooling for Crossref integration. This new Crossref integration into InvenioRDM simplifies the DOI registration workflow. The main difference for Rogue Scholar blog authors and readers is that automatic DOI registration has become faster, happening within a few minutes after a blog post on a participating blog is published or updated.

Rogue Scholar checks the RSS feeds of participating blogs for new or updated content every 10 minutes. When new or updated content is found, uploading the post to InvenioRDM and registering/updating a DOI and metadata with Crossref now happens in 1-2 minutes (depending on how many posts have to be updated at the same time). Further improvements in the time it takes to register blog posts with InvenioRDM and Crossref will depend on improving the monitoring of RSS feeds, e.g. by adding a *push* mechanism (triggered by the blog when content is updated) instead of the current *pull* mechanism.

## Versioning

The InvenioRDM platform supports versioning of content, which is particularly important for datasets and software, but also relevant for text documents such as blog posts. Examples include major new versions of content [@marcumDrinkingFirehoseWrite2025], possibly after having received feedback via peer review [@marcumPeerReviewBlogPost2025a] using the [Publish, Review, Curate](https://elifesciences.org/inside-elife/dc24a9cd/open-science-what-is-publish-review-curate) workflow. Other use cases are corrections and retractions [@hendricksConnectedDynamicScholarly2022]. Crossref added version information to its metadata schema with the 5.4.0 release in March [@feeneyVersion540Metadata2025a], and I am currently testing this functionality in the Rogue Scholar Staging server:

![](Bildschirmfoto-2025-09-11-um-09.41.21.png)

One challenge is that the InvenioRDM Crossref integration supports multiple DOI prefixes, so this is a bit more work compared to the DataCite integration only supporting one DOI prefix. In addition, versioning adds complexity to DOI suffix generation. Luckily, the built-in InvenioRDM tooling uses the same DOI naming scheme that Rogue Scholar has used since its launch [@fennerPersistentIdentifiersRandom2025], but going forward, Rogue Scholar will no longer support custom DOI suffixes that I introduced for WordPress and Substack blogs. Several blogs participating in Rogue Scholar do their own DOI registrations, and those DOIs (what InvenioRDM calls [externally managed DOIs](https://inveniordm.docs.cern.ch/operate/customize/dois/#versioning-and-externally-managed-doi)) will not be versioned.

## InvenioRDM

Crossref DOI registration uses the `commonmeta-py` Python package to generate Crossref XML metadata and a fork of the `invenio-rdm-records` package to integrate with InvenioRDM. After completing versioning support and more testing, the functionality will be merged into the InvenioRDM core functionality, and the discussion with the other InvenioRDM maintainers has started. Soon, every InvenioRDM instance will be able to use Crossref DOI registration with a simple configuration setting (and Crossref member credentials), very similar to how DataCite DOI registration works.
