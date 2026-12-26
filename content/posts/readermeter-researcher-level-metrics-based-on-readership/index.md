---
title: 'ReaderMeter: researcher-level metrics based on readership'
description: In a blog post last week, Dario Taraborelli officially announced ReaderMeter. ReaderMeter takes the usage data from reference managers (starting with Mendeley) to analyze the impact of publications by a particular author.
date: '2010-10-03T00:00:00Z'
lastmod: '2022-08-19T07:54:05Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Hannover Medical School
    ror: https://ror.org/00f2yqf98
tags:
- News
doi: 10.53731/r294649-6f79289-8cw8g
license: CC-BY-4.0
---

In a [blog post last week](https://web.archive.org/web/20101016090754/http://www.academicproductivity.com/2010/readermeter-crowdsourcing-research-impact/), Dario Taraborelli officially announced [ReaderMeter](https://web.archive.org/web/20101016090754/http://readermeter.org/). ReaderMeter takes the usage data from reference managers (starting with [Mendeley](https://www.mendeley.com/)) to analyze the impact of publications by a particular author.

ReaderMeter is a welcome addition to other metrics of researcher impact, most of which are citation-based. And ReaderMeter was hacked together in a few nights, so the service should improve over time. Dario mentions some of the current limitations in his blog post:

- ****Usage data only from Mendeley****. We don't know whether the reading patterns of users from other reference managers (e.g. CiteULike, Zotero, Endnote Web and Refworks) differ. Dario is working on adding more services.
- ****Author disambiguation****. This is a critical component, and the [ORCID](https://blog.front-matter.de/posts/orcid-as-unique-author-identifier-what-is-it-good-for-and-should-we-worry-or-be-happy/) initiative is probably the best tool to overcome this limitation, especially when data from several reference managers have to be integrated.
- ****Article disambiguation****. Multiple copies of the same reference are common in reference manager databases. The [DOI](https://doi.org/) can solve this problem for those publications that have a DOI, but consequent use of the DOI by journals, citation databases and reference managers has yet to become standard practice.

ReaderMeter is visually pleasing and fun to use. And the data are also provided in JSON format, which allows integration into other web pages, e.g. the researcher's home page.
