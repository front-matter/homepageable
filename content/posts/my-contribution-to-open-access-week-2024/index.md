---
title: My contribution to Open Access Week 2024
description: From October 21 to 27 is International Open Access Week 2024, and this blog post summarizes my contribution for 2024.
date: '2024-10-23T00:00:00Z'
lastmod: '2025-03-02T14:12:00Z'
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
- Information Systems and Management
- Academic Publishing and Open Access
doi: 10.53731/27w59-wrs22
rogueScholarId: 208c4-kg060
license: CC-BY-4.0
image: oaweek.jpg
---

From October 21 to 27 is [International Open Access Week](https://www.openaccessweek.org/) 2024, and this blog post summarizes my contribution for 2024.

> Open Access Week 2024 will continue the call to put "Community over Commercialization" and prioritize approaches to open scholarship that serve the best interests of the public and the academic community.\
> From [Open Access Week Website](https://www.openaccessweek.org/)

The title of this post was taken from a blog post by my friend and colleague Heinz Pampel [@pampelOurContributionOpen2024] on Monday, and we again have many events related to International Open Access Week this week, as well as some blog posts. This brings me to [Rogue Scholar](https://rogue-scholar.org), the science blog archive I launched in 2023 which is the main focus of my work. Just in time for Open Access Week 2024, I am happy to announce that I have migrated the metadata and full-text content of more than 17K blog posts from 100+ participating science blogs to the [InvenioRDM](https://inveniordm.docs.cern.ch/) open source repository platform and made all content available via full-text search. Rogue Scholar powered by InvenioRDM will launch to production on November 4, and the beta at <https://beta.rogue-scholar.org> has all metadata and content, and most of the functionalities of the [current Rogue Scholar](https://rogue-scholar.org) website.

Rogue Scholar previously provided full-text search but this is a new functionality for the InvenioRDM platform that powers a growing list of repositories, including [Zenodo](https://zenodo.org) at CERN where the software was started. Providing full-text search is difficult for primarily three reasons, all very relevant for Rogue Scholar and science blog posts:

- Distributed search for content hosted in many different places is technically very difficult and thus limited to a small number of very big organizations such as Google. One solution is to aggregate distributed full-text content in a central repository, which is for example done by [PubMed Central](https://pmc.ncbi.nlm.nih.gov/) for the biomedical literature. Rogue Scholar provides a central place to search for science blog posts, with content published in many different places and platforms.
- Access to full-text content is not only technically difficult but also a legal challenge, as a lot of scholarly content is still not available with an open license. That is the main reason that full-text search is available in PubMed Central only for a subset of [PubMed](https://pubmed.ncbi.nlm.nih.gov/) (currently 10.3 out of 37 million publications). All content in Rogue Scholar is available via a Creative Commons [CC-BY](https://creativecommons.org/licenses/by/4.0/) license, or in some cases with a Creative Commons [CC0](https://creativecommons.org/publicdomain/zero/1.0/) waiver.
- Scholarly content can be made available in many formats, some of which are not a good fit for full-text search. This includes research data but also formats such as PDF, which is a big challenge for preprint serves such as [bioRxiv](https://www.biorxiv.org/), but also other InvenioRDM instances such as Zenodo. Formats such as HTML and JATS XML also have challenges because the tags break text strings. All full-text content in Rogue Scholar is available in markdown format and has been used by Rogue Scholar full-text search since July 2023 [@fennerRogueScholarFulltext2023].

With full-text search in place, let's try some queries with the InvenioRDM-powered Rogue Scholar Beta. To query the full-text content, use the field `content`and put the query string `Open Access Week`in quotes to only find blog posts with the exact string, not all blog post that contain `Open `or `Access` or `Week`: [content:"Open Access Week"](https://beta.rogue-scholar.org/search?q=content%3A%22Open%20Access%20Week%22). This query today returns 139 hits from several blogs participating in Rogue Scholar.

![](Bildschirmfoto-2024-10-23-um-10.49.24.png)

You can do the same query in the [current Rogue Scholar](https://rogue-scholar.org/?query=%22Open+Access+Week%22). The results are slightly different (126 hits today), as InvenioRDM uses different technologies for full-text search ([OpenSearch](https://opensearch.org/) vs. [Typesense](https://typesense.org/)), and they can be configured in many different ways. One new functionality that InvenioRDM provides (also supported by Typesense but not implemented in the current Rogue Scholar) is faceted search. You can filter the results by language or subjects and you can sort them not only by best match, but also by publication date or time last updated. You find several posts from 2009 (the first year of International Open Access Week) by Heinz Pampel, Mike Taylor [@taylorFutalognkosaurusWasOne2009], Europe PMC [@europepmcteamWellcomeTrustCalls2009a], and myself. In 2009 I was working as medical oncologist and cancer researcher at Hannover Medical School and wrote about my researcher perspective [@fennerOpenAccessWeek2009b] on Open Access.

You can use full-text search in all kinds of ways via the user interface and InvenioRDM API. One typical use case is to search for specific text strings not available in the metadata, e.g. people, places, or unique identifiers. Searching for [Christiane Nüsslein-Volhard](https://beta.rogue-scholar.org/search?q=content%3A%22Christiane%20N%C3%BCsslein-Volhard%22) (who won the Nobel Prize in Medicine in 1995) finds a blog post I wrote in 2008 [@fennerWhichBecameConference2008a] when I attended the *International Conference of Genetics* where she spoke.

Another example would be a search for the string [Sussex Open Access Week](https://beta.rogue-scholar.org/search?q=content%3A%22Sussex%20Open%20Access%20Week%22), which brings up a blog post by Martin Eve from September 2010, where he announced that he will be speaking about Open Access [@eveSpeakingOpenAccess2010] at the University of Sussex.

Searching for a [specific paper via its DOI](https://beta.rogue-scholar.org/search?q=content%3A%2210.1371%2Fjournal.pone.0000184%22) mentioned in the full-text (not necessarily the metadata) finds a 2013 blog post from Scott Chamberlain [@chamberlainOAWeekSimple2013] explaining how you can use the Public Library of Science (PLOS) API and the R programming language for programmatic access to PLOS full text.

You can also search for specific strings within the full-text, for example [content:"Panel discussion: PIDs in different communities"](https://beta.rogue-scholar.org/communities/thor/records?q=content%3A%22Panel%20discussion%3A%20PIDs%20in%20different%20communities%22). What is special about the blog post found [@duineTHORFinalEvent2017] (the program for the final event of the grant-funded THOR Project in which I also participated) is that the project website is no longer publicly available (the grant ended seven years ago), so the DOI resolves to the copy archived by the Internet Archive, as Rogue Scholar uses their ArchiveIt service since November 2023 [@fennerStartingNovemberAll2023].

![](Bildschirmfoto-2024-10-23-um-12.01.04.png)

Together with the full-text search this week I also refined how you can use persistent identifiers to search for blog posts in the Rogue Scholar Beta. You can now search for blog post DOI ([doi:10.59350/rqp9y-vqk63](https://beta.rogue-scholar.org/search?q=doi%3A10.59350%2Frqp9y-vqk63), the oldest Rogue Scholar post from 2003), ORCID ([orcid:0000-0003-1419-2405](https://beta.rogue-scholar.org/search?q=orcid%3A0000-0003-1419-2405), my ORCID, use the ORCID of any author Rogue Scholar author), or ROR ([ror:008zgvp64](https://beta.rogue-scholar.org/search?q=ror%3A008zgvp64), PLOS, [30% of Rogue Scholar blog posts have an author with affiliation with ROR](https://api.crossref.org/members/31795/works?filter=has-ror-id:true), I worked at PLOS from 2012-2015).

Extracting the full-text content from science blog posts via their RSS feeds is specific to Rogue Scholar and a lot of work, but the functionalities mentioned in this post (full-text search, search via persistent identifier) are implemented via the InvenioRDM configuration (the [invenio.cfg](https://github.com/front-matter/invenio-rdm-starter/blob/main/invenio.cfg) file), and can be used and adapted by other InvenioRDM installations. In fact, the streamlined persistent identifier search in Rogue Scholar Beta modifies part of the Zenodo configuration.

Another functionality that the migration to InvenioRDM brings to Rogue Scholar is *communities*, which I explained in a blog post [@fennerRogueScholarLearns2024] two weeks ago. Rogue Scholar uses them to aggregate all posts from a blog together, but also started to explore *topic communities*. Open Access Week is a great topic to aggregate Rogue Scholar blog posts, and you can the community via this new shortcut: [communities:oaweek](https://beta.rogue-scholar.org/search?q=communities%3Aoaweek) (again configuration taken from Zenodo).

![](Bildschirmfoto-2024-10-23-um-13.57.39.png)

This is an improvement over Open Access Week last year, when I asked Heinz Pampel to write a blog post [@pampelOpenAccessWeek2023a] aggregating interesting blog posts talking about Open Access Week.

I think the work reported in this blog post aligns well with the theme of this year's Open Access Week: **Community over Commercialization**. Happy Open Access Week!
