---
title: Minimal requirements for a science blog
description: Last Friday I attended a workshop by the Infra Wiss Blogs project in Berlin.
date: '2024-12-09T00:00:00Z'
lastmod: '2025-01-23T16:35:39Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Feature
- Rogue Scholar
keywords:
- Information Systems
doi: 10.53731/pzvna-jcs28
rogueScholarId: rax7w-xcm12
license: CC-BY-4.0
image: photo-1600356604548-4c8ed58f97e4.jpg
---

Last Friday I attended a workshop by the Infra Wiss Blogs [@ochsnerProjectLaunchInfra2024] project in Berlin. Infra Wiss Blogs is a [project funded](https://gepris.dfg.de/gepris/projekt/528958385) by the German Research Foundation and started in July 2024 with the following goal:

> Infra Wiss Blogs aims to support blogging researchers and information infrastructure institutions in identifying potential solutions for ensuring the long-term accessibility of scientific blogs in Germany.

In this blog post, I want to focus on one particular aspect of the many interesting topics that came up during the presentations and discussion: what are the minimal requirements for a science blog so that infrastructure providers can help with long-term accessibility?

1.  Provide a public RSS Feed,
2.  Provide license information,
3.  (Ideally) Register an ISSN (International Standard Serial Number).

## RSS Feed

RSS feeds are a technical specification that allows automated distribution of blog content and metadata. They are a defining element of blogs and widely used since the 2000s, but some issues are frequently encountered (but often easily fixed):

- [RSS](https://en.wikipedia.org/wiki/RSS) has various flavors and alternative formats ([Atom](https://datatracker.ietf.org/doc/html/rfc4287), [JSON Feed](https://www.jsonfeed.org/)). RSS is the most widely supported format but has two major shortcomings relevant for science blogs: a) no support for multiple authors or author metadata (e.g ORCID ID), and b) no support for *update_date* of blog posts.
- Some of the available RSS integrations in various blogging have limitations that require workarounds, e.g. when only the last 10 posts are included in a feed, or only including the summary rather than the full-text content (complicating archiving).
- Even if a working RSS feed exists, the Feed URL is often hidden rather than prominently displayed.

## License Information

Very few science blogs provide clear license information, ideally with a widely used open license that allows unrestricted reuse, including archiving. Creative Commons Attribution ([CC-BY](https://creativecommons.org/licenses/by/4.0/legalcode)) is the recommended license [@kadenOpenAccessBasics2024] for Open Access scholarly content. More restrictive Creative Commons licenses such as Attribution Non-Commercial ([CC BY-NC](https://creativecommons.org/licenses/by-nc/4.0/legalcode)), or commercial licenses that don't allow archiving and redistribution pose challenges to the long-term accessibility of scientific blogs.

## ISSN

ISSN is the standard unique identifier for serialized publications such as journals or blogs. ISSN has limitations, e.g. it is not a persistent identifier (the ISSN changes when the publication title changes) and has very limited metadata and API. But the ISSN is free and easy to register in many countries, in Germany [via the German National Library](https://www.dnb.de/EN/Professionell/Services/ISSN/issn_node.html) (DNB). The ISSN is recommended for all science blogs as it makes it easier to discover science blogs, e.g. for systematic archiving of German language blogs by the DNB.

## Rogue Scholar

The science blog archive [Rogue Scholar](https://rogue-scholar.org) has followed these recommendations since its launch in 2023, e.g. only including blogs with an RSS feed that contains the full-text content under a CC-BY license. With an update today of the InvenioRDM repository platform that has powered Rogue Scholar since November, the above minimal requirements are better highlighted. Every landing page for a blog participating in Rogue Scholar now includes a prominent link to the RSS feed (alternatively Atom or JSON Feed). The ISSN is displayed (if known), as is the license, even though the license is shown next to every blog post and only one blog doesn't have a CC-BY license ([Science in the Open](https://rogue-scholar.org/communities/cameronneylon) has a CC0 waiver, the only alternative license besides CC-BY that Rogue Scholar accepts).

![](Bildschirmfoto-2024-12-09-um-16.42.14.png)

Information about the feed format and blogging platform helps infrastructure providers process content and metadata and is part of the RSS Feed specification.

All this information has also been made available to the community search, allowing users to search for blogs using the [Quarto blogging platform](https://rogue-scholar.org/communities/search?q=quarto&l=list&p=1&s=10&sort=newest) or the [JSON Feed](https://rogue-scholar.org/communities/search?q=%22application%2Ffeed%2Bjson%22&l=list&p=1&s=10&sort=newest) spec, or searching a specific blog via its ISSN.
