---
title: Crowdsourcing the analysis of scholarly tweets
description: In December Euan Adie and I started the CrowdoMeter project, an analysis of the semantic content of tweets linking to scholarly papers. Because classifying almost 500 tweets is a lot of work, we turned this into a crowdsourcing project. We got help from 36 people, who did 953 classifications, and we discussed the preliminary results (available here) at the ScienceOnline2012 conference.
date: '2012-02-19T00:00:00Z'
lastmod: '2022-08-17T09:33:08Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Hannover Medical School
    ror: https://ror.org/00f2yqf98
tags:
- Chart
doi: 10.53731/r294649-6f79289-8cw2p
license: CC-BY-4.0
image: authors.png
---

In December Euan Adie and I [started the CrowdoMeter projec](https://web.archive.org/web/20161027000313/http://blogs.plos.org/mfenner/2011/12/20/crowdometer-or-trying-to-understand-tweets-about-journal-papers/)t, an analysis of the semantic content of tweets linking to scholarly papers. Because classifying almost 500 tweets is a lot of work, we turned this into a crowdsourcing project. We got help from 36 people, who did 953 classifications, and we discussed the preliminary results (available [here](https://web.archive.org/web/20161027000313/http://crowdometer.org/ratings)) at the [ScienceOnline2012](https://web.archive.org/web/20161027000313/http://scienceonline2012.com/) conference.

There is no reason to stop the crowdsourcing here, so we have [uploaded the result set](https://web.archive.org/web/20161027000313/http://hdl.handle.net/10779/01c28ce592291e7e294ed328208a5869) to [figshare](https://web.archive.org/web/20161027000313/http://blogs.plos.org/mfenner/2012/02/16/figshare-interview-with-mark-hahnel/) and invite everybody to help us with the data analysis. For this purpose I have created a [public repository](https://web.archive.org/web/20161027000313/https://github.com/mfenner/crowdometer) on Github which contains not only the source code for the CrowdoMeter website, but also all data – the same dataset made available on figshare. I have written a [first R script](https://web.archive.org/web/20161027000313/https://github.com/mfenner/crowdometer/blob/crowdometer/public/assets/shares_author.R) that produces the following pie chart:

The figure doesn't look all that exciting, but there is some calculation involved. There are different numbers of classifications per tweet and sometimes there is disagreement: true means at least 50% of classifications were true. It would be great if we find people willing to help with data analysis, preferably using [R](https://web.archive.org/web/20161027000313/http://rstudio.org/) and contributing their scripts to the Github repository. Please send me an email or contact me [via Twitter](https://web.archive.org/web/20161027000313/http://twitter.com/#!/mfenner) if you need write access to the repository.
