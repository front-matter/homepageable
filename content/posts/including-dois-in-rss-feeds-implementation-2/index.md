---
title: 'Including DOIs in RSS Feeds: Implementation'
description: Last week I wrote about the options we have for including DOIs in RSS feeds. This week is implementation time. Starting today, the Atom feed of this blog includes the DOI in the Atom<id> metadata field.
date: '2025-01-13T00:00:00Z'
lastmod: '2025-01-23T16:34:01Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
keywords:
- Information Systems
doi: 10.53731/m9d5v-xmr74
rogueScholarId: km08e-m7x14
license: CC-BY-4.0
image: mfenner_bird_feeder_with_lots_of_snow_--ar_43_--profile_23c8l_c4fffaaf-623d-4a4e-8f18-b982124f6049_0-1.png
---

Last week I wrote about the options we have for including DOIs in RSS feeds [@fennerHowIncludeDOIs2025a]. This week is implementation time. Starting today, the [Atom feed of this blog](https://blog.front-matter.de/atom/) includes the DOI in the Atom`<id>` metadata field. This information is stored as `guid` identifier in the Rogue Scholar science blog archive:

![](Bildschirmfoto-2025-01-13-um-17.25.51.png)

RSS feeds have a corresponding field called `<guid>` and JSON Feed also uses `<id>`. Two other blogs participating in Rogue Scholar also use the `id`/`guid` and I have updated Rogue Scholar accordingly: [Upstream](https://rogue-scholar.org/communities/upstream) and [chem-bla-ics](https://rogue-scholar.org/communities/chem_bla_ics).

The `id`/`guid` is used by feed readers, and also the Rogue Scholar API, to determine whether blog content is new or only has moved to a different location – to a different host or using a different schema to generate the URL. A good example of the latter is permalinks in WordPress: <https://blog.dini.de/EPub_FIS/?p=3605> and <https://blog.dini.de/EPub_FIS/2025/01/06/barcelona-declaration> point to the same page. Deciding that a blog post is new based on the URL is therefore tricky, and Rogue Scholar had switched to using the `id`/`guid`provided by all RSS feeds in November 2023 [@fennerRogueScholarUpdates2023b].

One challenge with the `id`/`guid` provided by static site generators such as Hugo, Jekyll or Quarto is that it is often the same as the URL and therefore may change over time. It is better to use a stable unique string such as an `UUID` or use a DOI, and then store that string in the blog post front matter.

When using the DOI as `id`/`guid` another potential issue may come up with new posts: either the `id`/`guid` may point to a DOI string that is not yet registered with the DOI system, or the `id`/`guid` changes when the DOI is registered after publication, potentially confusing the feed reader. One solution would be to use [pending publication DOIs](https://www.crossref.org/documentation/research-nexus/pending-publications/), but the extra effort involved is probably not worth it as Rogue Scholar registers DOIs within minutes after blog post publication. As the `id`/`guid` is used as a globally unique identifier in RSS feeds and not used to resolve links, it should be fine to have a public`id`/`guid` that for a few minutes is not yet registered as DOI. This simplifies the workflow of blogs using DOIs as it no longer requires a second step of blog updates after DOI registration.

There are still details to sort out, but if you have a blog participating in Rogue Scholar, you can install the commonmeta [Go](https://pkg.go.dev/github.com/front-matter/commonmeta) or [Python](https://pypi.org/project/commonmeta-py/) library and generate a DOI string with the DOI prefix assigned to your blog:

    commonmeta encode 10.5555

This will return a string similar to [`https://doi.org/10.5555/5raav-08t93`](https://doi.org/10.5555/5raav-08t93) and you can include this string in the RSS feed of your blog. When the blog post is published, Rogue Scholar will register the DOI with the metadata for the post included in the feed.

One remainingabout is storing the DOI in the blog backend, including the DOI in the RSS feed, and showing the DOI in the blog frontend. Watch this blog for updates on this in the coming weeks and months, and/or [reach out](mailto:info@rogue-scholar.org) about how to implement this for your blog.

## A Refresh of the Front Matter Blog

As part of the work on the Atom feed for this blog, I updated the look and feel of the blog. This includes a few new tags/topics/subjects, which are also used in Rogue Scholar:

![](Bildschirmfoto-2025-01-13-um-18.25.12.png)

Sharing blog posts via clipboard or email using the DOI has become easier:

![](Bildschirmfoto-2025-01-13-um-18.26.16.png)

The left sidebar now includes an **Article Information** box and a table of contents:

![](Bildschirmfoto-2025-01-13-um-18.27.06.png)

Finally, there are now several options for how to display the feature image, including this wide display:

![](Bildschirmfoto-2025-01-13-um-18.30.23.png)

As always, you can sign up to receive blog posts via newsletter (free, about once per week), and/or to post comments. The link is in the footer:

![](Bildschirmfoto-2025-01-13-um-18.34.27.png)
