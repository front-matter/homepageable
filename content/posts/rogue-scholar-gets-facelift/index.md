---
title: Rogue Scholar gets a facelift
description: The science blog archive Rogue Scholar relaunched on a new platform today. Now running on the InvenioRDM repository platform, Rogue Scholar continues to improve science blogs in important ways, including full-text search, long-term archiving, DOIs and metadata, and now also communities. The fundamental services that Rogue Scholar provides have not changed.
date: '2024-11-04T00:00:00Z'
lastmod: '2025-01-23T16:38:44Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
keywords:
- Information Systems
doi: 10.53731/jg09j-8ng60
rogueScholarId: q1ftz-0rs63
license: CC-BY-4.0
image: photo-1504386106331-3e4e71712b38.jpg
---

The science blog archive [Rogue Scholar](https://rogue-scholar.org) relaunched on a new platform today. Now running on the [InvenioRDM repository platform](https://inveniordm.docs.cern.ch/), Rogue Scholar continues to *improve science blogs in important ways, including full-text search, long-term archiving, DOIs and metadata, and **now also** communities*.

The fundamental services that Rogue Scholar provides have not changed. Rogue Scholar makes it easier to discover, read, and reuse science blog posts by providing a central place to search, a full-text search of all content, rich metadata (DOIs, ORCID IDs, ROR IDs, abstracts, references, funding, subject classification, and more), long-term archiving and free access to all content via web UI and API under a Creative Commons CC-BY license.

The migration to the InvenioRDM platform [@fennerRogueScholarMigrates2024] adds new functionalities to Rogue Scholar, including a beautiful user interface that also works nicely on mobile devices and a highly scalable, customizable, and interoperable frontend and backend. Rogue Scholar is part of a growing community of repository developers, administrators, and users, and will benefit from new InvenioRDM features as they are developed and launched.

![](Bildschirmfoto-2024-11-05-um-09.57.52.png)

Some Rogue Scholar functionalities are unique among InvenioRDM repositories, including the automatic metadata and content extraction from blog RSS feeds, the DOI registration via Crossref, DOIs pointing to content hosted outside of InvenioRDM, the full-text search, and the automatic generation of content in PDF and other formats. In the coming months, Rogue Scholar will further integrate these functionalities into the InvenioRDM platform, and make them available to other InvenioRDM repositories where it makes sense, e.g. the DOI registration with Crossref.

## Next Steps

Over the next few days, Rogue Scholar will address two aspects of the migration to InvenioRDM that are not yet fully addressed:

- Improve redirection of old links from the Rogue Scholar user interface. The migration doesn't affect the Rogue Scholar DOI links, which continue to point to the originating science blogs, and important links are already redirected, e.g. links to queries in specific blogs such as <https://rogue-scholar.org/blogs/svpow?query=experimental+history>.
- Use the URL <https://rogue-scholar.org>. Users are currently redirected to <https://beta.rogue-scholar.org>, and in some cases to the old site now at <https://legacy.rogue-scholar.org>. The complex redirection of old links makes this switch non-trivial.

And of course many small migration issues need to be addressed in the coming days, weeks and months. Not so much with the basic functionality of the InvenioRDM platform, but with the unique needs of the Rogue Scholar community. One example is the prominent positioning of the DOIs as navigation links, as the original content – in contrast to most InvenioRDM instances – is hosted outside of the Rogue Scholar repository.

![](Bildschirmfoto-2024-11-04-um-18.52.55-1.png)

Another example is the configuration of the InvenioRDM editor. While the editor makes it easy to update metadata (e.g. add a missing ORCID ID or affiliation), this would break the current workflow science blog -\> Rogue Scholar -\> Crossref -\> many other places.

![](Bildschirmfoto-2024-11-04-um-18.57.58.png)

A third example is the use of RSS feeds that Rogue Scholar heavily depends on to automatically fetch metadata and content from new or updated blog posts – new blog posts typically appear in Rogue Scholar and Crossref DOI metadata within 20 minutes after publication. What Rogue Scholar does not yet provide is RSS feeds with aggregated content from multiple blogs, e.g. around specific topics [@fennerRogueScholarLearns2024].
