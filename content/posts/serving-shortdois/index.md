---
title: Serving shortDOIs
description: The shortDOI service was launched by the International DOI Foundation (IDF) in May 2010. The service creates short versions of the often long DOIs, e.g. <strong> <strong> 10/dvq </strong> </strong> instead of <strong> <strong> 10.1093/hmg/ddp202 </strong> </strong> – written as URL this would be http://doi.org/dvq instead of http://doi.org/10.1093/hmg/ddp202.
date: '2011-10-17T00:00:00Z'
lastmod: '2022-08-17T10:34:30Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Hannover Medical School
    ror: https://ror.org/00f2yqf98
tags:
- Feature
doi: 10.53731/r294649-6f79289-8cw67
license: CC-BY-4.0
---

The shortDOI service was launched by the International DOI Foundation (IDF) in May 2010. The service creates short versions of the often long DOIs, e.g. ****10/dvq**** instead of ****10.1093/hmg/ddp202**** – written as URL this would be [http://doi.org/dvq](https://web.archive.org/web/20120531234808/http://doi.org/dvq) instead of http://doi.org/10.1093/hmg/ddp202 [@johnsonGenomewideAssociationMetaanalysis2009]. shortDOIs started as a [CrossRef Labs project](https://web.archive.org/web/20120531234808/http://labs.crossref.org/site/toi_dois.html) in 2009 and were originally named TOI DOI – TOI stands for tiny object identifier. For a good introduction I recommend [Eric Hellman's blog post](https://web.archive.org/web/20120531234808/http://go-to-hellman.blogspot.com/2010/05/long-handle-on-shortened-digital-object.html) written in May 2010 when the shortDOI service was launched.

![The long and the short of it](2093290327_0803f40005.jpeg)

shortDOIs provide exactly the same service as normal DOIs, i.e. they redirect the user to the digital resource. They are convenient, particularly for email and Twitter where space is limited. Links to journal articles created by URL shorteners such as bit.ly or goo.gl look similar, but require two redirects (first to dx.doi.org, then to the journal article). But URL shorteners provide additional services to users, e.g. customized links and usage statistics.

As far as I can tell shortDOIs have not become popular since the service started more than a year ago. One important reason is certainly that publishers are not really using them for their journal articles. I don't think many users will go through the [extra steps creating a shortDOI](https://web.archive.org/web/20120531234808/http://shortdoi.org/) just to use a DOI with Twitter – the Twitter URL shortener t.co will do this automatically for them. Michael Kuhn has created a [bookmarklet](https://web.archive.org/web/20120531234808/http://blog.mckuhn.de/2011/02/bookmarklet-for-shortdoiorg.html) that makes it a little bit easier to create shortDOIs. If we want shortDOIs to ever become popular, then we should ask journal publishers, bibliographic databases, reference managers and other places that currently use DOIs to enable them.

Starting yesterday [ScienceCard](https://web.archive.org/web/20120531234808/http://sciencecard.org/) is using shortDOIs instead of DOIs, and is also using the shortDOI to link to individual articles on ScienceCard, e.g. [http://sciencecard.org/articles/dvq](https://web.archive.org/web/20120531234808/http://sciencecard.org/articles/dvq). Yesterday I've created about 750 shortDOIs for ScienceCard, and this probably already makes ScienceCard one of the larger shortDOI users. I will decide in the coming months whether shortDOIs have improved the ScienceCard service. A nice feature would for example be the announcement of newly published papers via Twitter.
