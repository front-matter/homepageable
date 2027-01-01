---
title: Rogue Scholar improves blog self-management
description: Rogue Scholar uses the community functionality of the InvenioRDM repository platform to manage science blogs and their associated blog posts. In the community settings one can configure basic metadata such as blog name, description, logo and URL.
date: '2026-04-01T16:30:23Z'
lastmod: '2026-04-02T15:22:18Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
keywords:
- Information Systems
doi: 10.53731/dp6ra-trw41
rogueScholarId: mwmzt-3en66
license: CC-BY-4.0
image: photo-1567361809214-b97d828071d9.jpeg
---

Rogue Scholar uses the [community](https://inveniordm.docs.cern.ch/maintenance/architecture/communities/) functionality of the InvenioRDM repository platform to manage science blogs and their associated blog posts. In the community settings one can configure basic metadata such as blog name, description, logo and URL.

![](Bildschirmfoto-2026-04-01-um-17.36.07.png)

By default this information is automatically extracted from the blog feed (RSS, Atom or JSONFeed), and since July 2025 blog authors can change these settings directly in Rogue Scholar [@fennerRogueScholarUpdates2025], e.g. because their blogging platform makes it difficult to add a logo or description.

Starting this week, more information can be updated: besides the required blog feed URL the optional ISSN and the main OpenAlex subfield of the blog. This is provided by [community custom fields](https://inveniordm.docs.cern.ch/operate/customize/metadata/custom_fields/communities/), and the subfield uses the OpenAlex subfield vocabulary built into Rogue Scholar [@fennerRogueScholarImproving2026c] and also used for blog post classification.

![](Bildschirmfoto-2026-04-01-um-17.35.20.png)

Some metadata still can't be changed by blog authors: the license (CC-BY) as it is fixed for all Rogue Scholar content, the Rogue Scholar join date, blog language, feed format (Atom, RSS or JSONFeed) and blogging platform (WordPress, Blogger, etc.) as they are determined automatically, and the DOI prefix, as this can't be as easily changed as other metadata.

InvenioRDM community members can have the roles *reader*, *curator*, *manager* and *owner*, and only owners have access to these settings. For a blog author to become an owner I have to send out an invitation to an existing Rogue Scholar account, which since the beginning of the year [@fennerRogueScholarNow2026d] means an account managed by a self-hosted Keycloak instance.

This work integrates with another change to blog communities introduced last week, community dashboards [@fennerIntroducingRogueScholar2026a]:

![](Bildschirmfoto-2026-04-01-um-18.07.55.png)

The dashboard shows the metadata from the community form, in the case of language, subfield and blogging platform now as a clickable link to all posts in Rogue Scholar with that blogging platform, etc.

What community owners still can't do is adding or updating blog posts as this is done automatically via their blog feed. And adding a new blog to Rogue Scholar still requires filling out a [submission form](https://tally.so/r/nPvNK0) (at the bottom of every Rogue Scholar page), as blog authors have to agree to provide the full-text in the blog feed with a [CC-BY](https://creativecommons.org/licenses/by/4.0/deed.en) license, submissions are not automatically accepted, and minimal one-time setup work is required.

Please use [Slack](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA), [email](mailto:info@rogue-scholar.org), [Mastodon](https://wisskomm.social/@rogue_scholar), or [Bluesky](https://bsky.app/profile/rogue-scholar.bsky.social) if you are a blog author with Rogue Scholar and want to become the owner of your blog community, or have any questions or comments.

> [!NOTE]
> Rogue Scholar is a scholarly infrastructure that is free for all authors and readers. You can support Rogue Scholar with a one-time or recurring [donation](https://ko-fi.com/rogue_scholar) or by becoming a sponsor.
