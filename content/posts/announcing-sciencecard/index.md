---
title: Announcing ScienceCard
description: Metrics for scholarly works are used for evaluation and discovery. The Journal Impact Factor is widely used, but is not the best tool to look at the metrics of an individual article. In the past few years we finally started to have the technology to do article-level metrics (citations, downloads, etc.) and PLoS has pushed this concept since at least 2009.
date: '2011-09-28T00:00:00Z'
lastmod: '2022-08-17T10:38:44Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Hannover Medical School
    ror: https://ror.org/00f2yqf98
tags:
- News
doi: 10.53731/r294649-6f79289-8cw6a
license: CC-BY-4.0
image: sciencecard-500x345.jpeg
---

Metrics for scholarly works are used for evaluation and discovery. The Journal Impact Factor is widely used, but is not the best tool to look at the metrics of an individual article. In the past few years we finally started to have the technology to do article-level metrics (citations, downloads, etc.) and PLoS has [pushed this concept](https://web.archive.org/web/20120610140041/http://article-level-metrics.plos.org/) since at least 2009. I first heard about the PLoS Article-Level Metrics project in a presentation given by Pete Binfield in July 2009, and a month later I [interviewed him](https://web.archive.org/web/20120610140041/http://blogs.plos.org/mfenner/2009/08/15/plos_one_interview_with_peter_binfield/) about this project.

Article-level metrics are a major step forward from journal-level metrics, but I always wanted to extend this concept to authors. Three events in the past few weeks worked nicely together and made me start an author-level metrics project myself: [programming contest by Mendeley and PLoS](https://web.archive.org/web/20120610140041/http://dev.mendeley.com/api-binary-battle) with a September 30 deadline, a hackfest following the [Science Online London Conference](https://web.archive.org/web/20120610140041/http://www.scienceonlinelondon.org/) in early September, and two conferences (in [Helsinki](https://web.archive.org/web/20120610140041/http://irisc-workshop.org/irisc2011-helsinki/) and [Geneva](https://web.archive.org/web/20120610140041/http://www.orcid.org/civicrm/event/info?id=2&reset=1)) in mid-September discussing the value of unique author identifiers for researchers.

I've taken the [Open Source Article-Level Metrics API Server](https://web.archive.org/web/20120610140041/http://code.google.com/p/alt-metrics/) from PLoS and added a few important features: metrics by author, additional metrics from Mendeley and Microsoft Academic Search, and a web-based interface that less authors register via their Twitter account. The result is [ScienceCard](https://web.archive.org/web/20120610140041/http://sciencecard.org/), a website I launched this weekend and today entered for the Mendeley/PLoS Binary Battle contest. ScienceCard currently uses [Microsoft Academic Search](https://web.archive.org/web/20120610140041/http://code.google.com/p/alt-metrics/) to find all papers of a particular author, the next version will allow users to retrieve info about their personal papers from Mendeley.

Working on ScienceCard has already taught me a lot about the problems we face when doing metrics for scholarly works. Most problems are social and not technical. Digital object identifiers (DOIs) for example have been the standard identifier for journal articles for ten years, but many places (including PubMed, Microsoft Academic Search and Mendeley) want users to use their own identifiers for journal articles. This makes it unnecessarily difficult to find articles and collect metrics. Identifiers for authors are even more complicated. ScienceCard will of course use [ORCID](https://web.archive.org/web/20120610140041/http://orcid.org/) identifiers when they become available in 2012, and I hope that I can make the transition to ORCID easier for ScienceCard users.

Let me know what you think.
