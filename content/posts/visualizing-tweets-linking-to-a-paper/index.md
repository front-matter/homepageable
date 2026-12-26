---
title: Visualizing tweets linking to a paper
description: DNA Barcoding the Native Flowering Plants and Conifers of Wales has been one of the most popular new <em> PLoS ONE </em> papers in June. In the paper Natasha de Vere <em> et al. </em> describe a DNA barcode resource that covers the 1143 native Welsh flowering plants and conifers. My new job as technical lead for the PLoS Article Level Metrics (ALM) project involves thinking about how we can best display the ALM collected for this and other papers.
date: '2012-07-14T00:00:00Z'
lastmod: '2022-08-17T09:27:01Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Public Library of Science
    ror: https://ror.org/008zgvp64
tags:
- Chart
doi: 10.53731/r294649-6f79289-8cw2f
license: CC-BY-4.0
image: calendarPlot.png
---

[DNA Barcoding the Native Flowering Plants and Conifers of Wales](https://web.archive.org/web/20170216233248/http://dx.doi.org/10.1371/journal.pone.0037945) has been one of the most popular new *PLoS ONE* papers in June. In the paper Natasha de Vere *et al.* describe a DNA barcode resource that covers the 1143 native Welsh flowering plants and conifers.

My new job as technical lead for the [PLoS Article Level Metrics (ALM) project](https://web.archive.org/web/20170216233248/http://article-level-metrics.plos.org/) involves thinking about how we can best display the ALM collected for this and other papers. We want these ALM to tell us something important and/or interesting, and it doesn't hurt if the information is displayed in a visually appealing way. There are many different ways this can be done, but here I want to focus on **Twitter** and **CiteULike**, the only two data sources where PLoS is currently storing every single event (tweet or CiteULike bookmark) with a date. Usage data (HTML and XML views, PDF downloads) are aggregated on a monthly basis, and PLoS doesn't store the publication dates of citations.

We know from the [work of Gunter Eysenbach](https://web.archive.org/web/20170216233248/http://blogs.plos.org/mfenner/2011/12/20/crowdometer-or-trying-to-understand-tweets-about-journal-papers/) and others that most tweets linking to scholarly papers are written in the first few days after publication. It therefore makes sense to display this information on a timeline covering the first 30 days after publication, and the tweets about the de Vere paper follow the same pattern.

![](sparklines.png "sparklines")

I like the simplicity of sparklines. It would be interesting to also map the 274 Facebook **Likes, Comments,** and **Shares**, but we don't have date information for them. The same is true for the 9 Mendeley readers and groups.

Another way to display the time course of tweets (or bookmarks) is to use a calendar heat map (the paper was published on June 6).

![](calendarPlot-1.png "calendarPlot")

The chart looks a little bit empty, a calendar heat map probably works better for information with many daily data points. I would appreciate feedback on how these visualizations can be improved.

The charts were created with data from the [PLoS ALM API](https://web.archive.org/web/20170216233248/http://api.plos.org/) and the statistical computing package [R](https://web.archive.org/web/20170216233248/http://www.r-project.org/), the source code is available [here](https://web.archive.org/web/20170216233248/https://github.com/articlemetrics/plosOpenR/blob/master/sparkLines.R) and [here](https://web.archive.org/web/20170216233248/https://github.com/articlemetrics/plosOpenR/blob/master/calendarPlot.R).
