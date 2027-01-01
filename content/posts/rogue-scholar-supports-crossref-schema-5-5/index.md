---
title: Rogue Scholar supports Crossref schema 5.5
description: Yesterday the Rogue Scholar science blog archive started using Crossref schema 5.5 that was released last Friday.
date: '2026-07-14T09:37:57Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
- Metadata
- Commonmeta
- InvenioRDM
keywords:
- Information Systems
doi: 10.53731/kct5e-8fn82
rogueScholarId: 50qss-rnh02
license: CC-BY-4.0
image: photo-1471965187167-4a4c69ae4707.jpg
---

Yesterday the [Rogue Scholar](https://rogue-scholar.org) science blog archive started using Crossref schema 5.5 that was released last Friday [@feeneySchema55Now2026].

The most relevant change in the new schema for Rogue Scholar is the introduction of a dedicated content type **blog post** (as type **posted_content**, subtype **blog**). This makes it easier to cite blog posts with Crossref DOIs as many citation styles (e.g. *APA*) format blog posts differently than preprints [@fennerItTimeBlog2025]. And it also makes it easier to recognize the content type of a reference, as previously Rogue Scholar used the generic preprint/posted_content content type.

The other important change in schema 5.5 is the support for [CRediT](https://credit.niso.org/) contributor roles. Rogue Scholar already supports a wider range of contributor roles [@fennerSupportingBlogContributions2025b], and this is now reflected in the metadata sent to Crossref.

Rogue Scholar will over time update all more than 50K blog posts to use schema 5.5. Crossref schema 5.5 support is via the [commonmeta-py](https://github.com/front-matter/commonmeta-py) library, which will also provide Crossref DOI registration functionality to other repositories using the InvenioRDM platform in the upcoming v14.0 release.

Please reach out via [Slack](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA), [email](mailto:info@rogue-scholar.org), [Mastodon](https://wisskomm.social/@rogue_scholar), or [Bluesky](https://bsky.app/profile/rogue-scholar.bsky.social) if you have any questions or comments.

> [!NOTE]
> Rogue Scholar is a scholarly infrastructure that is free for all authors and readers. You can support Rogue Scholar with a one-time or recurring [donation](https://ko-fi.com/rogue_scholar) or by becoming a sponsor.
