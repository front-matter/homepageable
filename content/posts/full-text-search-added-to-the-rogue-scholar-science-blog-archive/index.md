---
title: Full-text search added to the Rogue Scholar science blog archive
description: In January I started the Rogue Scholar blog archive with the slogan "science blogging on steroids", promising to enhance science blogs in important ways. Earlier this month I began DOI registrations for blog posts, and I am well on track to complete this for the included 35 blogs with more than 1,000 blog posts in the next few weeks.
date: '2023-06-27T00:00:00Z'
lastmod: '2024-02-07T19:53:39Z'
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
- Safety Research
- Academic integrity and plagiarism
doi: 10.53731/80awr-zcc48
rogueScholarId: 28sg2-v9r46
license: CC-BY-4.0
image: Bildschirmfoto-2023-06-27-um-14.23.30.png
---

In January I started the [Rogue Scholar](https://rogue-scholar.org) blog archive with the slogan "science blogging on steroids", promising to enhance science blogs in important ways. Earlier this month I began DOI registrations for blog posts [@fennerStartingRegisterDOIs2023], and I am well on track to complete this for the included 35 blogs with more than 1,000 blog posts in the next few weeks. Another promise was the full-text search of blog posts, a functionality that is not typically part of blogging platforms, or that is implemented with only limited functionality.

Today, I am happy to announce the first version of full-text search for all Rogue Scholar content. Full-text search works either for specific blogs and does a much better job of finding relevant content compared to blogging platforms or generic web searches, e.g. this blog post describing the work of a group of researchers from the University of Geneva.

![](Bildschirmfoto-2023-06-27-um-14.27.30.png)

Full-text search also works across all blogs included in the Rogue Scholar, something that would be much harder to accomplish otherwise. A good example are topics widely discussed in the blogosphere such as [COVID](https://rogue-scholar.org/posts?query=covid), [climate change](https://rogue-scholar.org/posts?query=climate+change), or [ChatGPT](https://rogue-scholar.org/posts?query=chatgpt), but also more obscure content where we don't remember the source, for example, a blog post about the [Tasmanian Devil](https://en.wikipedia.org/wiki/Tasmanian_devil) (a carnivorous marsupial from Tasmania that is severely affected by a transmissible facial tumor that threatens the survival of the species).

![](Bildschirmfoto-2023-06-27-um-14.39.04.png)

The first implementation of full-text search of course has some limitations, mainly:

- Author names not yet included (unless they also appear in the full-text)
- No relevance sorting of results (they are always sorted by reverse publication date)
- Improvements in the search user interface, either a faceted search interface powered by [Elasticsearch](https://www.elastic.co/), or the floating modal search window made popular by Algolia and the [Instantsearch](https://github.com/algolia/instantsearch) open source library

The Rogue Scholar full-text search is implemented with the [Postgres database full-text search](https://supabase.com/blog/postgres-full-text-search-vs-the-rest), which is a nice alternative to a dedicated search index particularly if you don't need to search millions of documents. And the full-text search was only possible because all blogs participating in the Rogue Scholar agreed to a Creative Commons Attribution ([CC-BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode)) license for all their posts.
