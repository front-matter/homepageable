---
title: The Rogue Scholar migration to InvenioRDM is taking shape
description: Last week I integrated the InvenioRDM API with the Rogue Scholar API, enabling the automated export of metadata to the InvenioRDM platform. As of today, 5,046 (28.8%) blog posts have been exported to InvenioRDM and can be explored via UI and API, The export currently includes most metadata, but support for references, relations and funding information still needs to be added, as does the export of full-text in markdown and PDF formats.
date: '2024-10-14T00:00:00Z'
lastmod: '2025-03-02T14:15:52Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
- Open Infrastructure
keywords:
- Information Systems
doi: 10.53731/a7v8h-8px31
rogueScholarId: d2xjn-ffx72
license: CC-BY-4.0
image: photo-1587582423116-ec07293f0395.jpg
---

Last week I integrated the InvenioRDM API with the Rogue Scholar API, enabling the automated export of metadata to the InvenioRDM platform. As of today, 5,046 (28.8%) blog posts have been exported to InvenioRDM and can be explored via [UI](https://beta.rogue-scholar.org) and [API](https://beta.rogue-scholar.org/api/records), The export currently includes most metadata, but support for references, relations and funding information still needs to be added, as does the export of full-text in markdown and PDF formats.

There have been only minor glitches in a very small number of posts that could easily be fixed manually. The management of InvenioRDM communities for each blog is also now done via API, and includes the blog title, description, and homepage URL, as well as the automatic upload of the blog icon.

With a significant number of science blog posts now hosted by InvenioRDM, we can start exploring the functionalities the platform provides. For each blog post we display the metadata in the standard format of the InvenioRDM platform, including the field of science (FOS) following the OECD classification, the language and license, and export functions for formatted citations and metadata in a variety of formats.

![](Bildschirmfoto-2024-10-14-um-17.29.36.png)

In the search interface, we provide customized facets for language and subjects, and order the results by best match, publication date, or date and time the record was last updated.

![](Bildschirmfoto-2024-10-14-um-17.35.58.png)

The faceted search interface is an improvement over the current Rogue Scholar interface, as it makes it easy to further drill down on the results, e.g. to only show posts published in a specific language.

The same search interface is also available for communities, either all posts of a blog or all posts in a curated topic area, as discussed last week [@fennerRogueScholarLearns2024]. As subjects/keywords/categories/tags are not standardized across blogs besides the OECD fields of science, they show more variety across blog communities. In the rOpenSci blog community, you can for example filter by [posts about software peer review](https://beta.rogue-scholar.org/communities/ropensci/records?q=&f=subject%3ASoftware%20Peer%20Review&l=list&p=1&s=10&sort=newest).

![](Bildschirmfoto-2024-10-14-um-17.44.11.png)

Since last week I have expanded the topic communities to also include the following topics, all popular with multiples science blogs:

- [Book Review](https://beta.rogue-scholar.org/communities/bookreview)\
  Reviews of books of interest to scholars.
- [Interviews](https://beta.rogue-scholar.org/communities/interviews)\
  Interviews with scholars of all kinds.
- [Events](https://beta.rogue-scholar.org/communities/events)\
  Scholarly events (announcements, summaries, feedback)
- [Rogue Scholar](https://beta.rogue-scholar.org/communities/oaweek)\
  Blog posts talking about Rogue Scholar.
- [Open Access Week](https://beta.rogue-scholar.org/communities/oaweek)\
  Blog posts about the [Open Access Week](https://www.openaccessweek.org/), the 2024 edition is from October 21-27 (next week)

The relaunch of Rogue Scholar on the InvenioRDM platform on November 4 is on track. There is lots of work ahead for the next three weeks, but please explore the new service and provide feedback or report bugs via [email](mailto:info@rogue-scholar.org) or [Mastodon](https://wisskomm.social/@rogue_scholar).
