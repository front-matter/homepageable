---
title: Using d3.js to visualize Article-Level Metrics over time
description: PLOS Article-Level Metrics (ALM) are a great set of data (available via API and as monthly data dump) for some nice data visualizations. I have recently become a big fan of the d3.js javascript library, and have now used d3 to look at some ALM data over time.
date: '2013-03-26T00:00:00Z'
lastmod: '2022-08-17T08:27:40Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Public Library of Science
    ror: https://ror.org/008zgvp64
tags:
- Chart
doi: 10.53731/r294649-6f79289-8cw24
license: CC-BY-4.0
image: sparklines4-e1364338936408.png
---

PLOS Article-Level Metrics (ALM) are a great set of data (available via API and as [monthly data dump](https://web.archive.org/web/20170731170128/http://article-level-metrics.plos.org/plos-alm-data/)) for some nice data visualizations. I have recently become a big fan of the [d3.js](https://web.archive.org/web/20170731170128/http://d3js.org/) javascript library, and have now used d3 to look at some ALM data over time.

I like simple visualizations without too many labels or axes, and wanted to do a visualization inspired by [sparklines](https://web.archive.org/web/20170731170128/http://www.edwardtufte.com/bboard/q-and-a-fetch-msg?msg_id=0001OR) ever since we discussed this idea in our *altviz* breakout group at the [ALM workshop hackathon](https://web.archive.org/web/20170731170128/http://article-level-metrics.plos.org/alm-workshop-2012/hackathon/#altviz) in November 2012 (kudos in particular to Juan Alperin, Karthik Ram and Carl Boettiger). In the chart below every column represents the numbers for a given month, with alternating colors for the years (the article was published November 2009).

<figure>
<img src="sparklines4-e1364338936408-1.png" alt="sparklines4" />
<figcaption>CiteULike bookmarks, usage stats from PLOS website and blog posts for article <strong>Article-Level Metrics and the Evolution of Scientific Impact</strong> by month, available at <a href="https://web.archive.org/web/20170731170128/http://dx.doi.org/10.1371/journal.pbio.1000242">http://dx.doi.org/10.1371/journal.pbio.1000242</a>.</figcaption>
</figure>

You can see a pattern that is probably typical for many articles independent of the absolute numbers: most pageviews and downloads happen in the weeks after publication, as does academic bookmarking and science blogging.

The second example shows a very different pattern. This is not only the [most-downloaded](https://web.archive.org/web/20170731170128/http://alm.plos.org/sources/counter) PLOS article, but the distribution of downloads over time is very different, with the number of monthly downloads actually higher the last two years (this article was published in August 2005). We also see a few spikes in the usage stats, probably indicating events that triggered usage. Academic bookmarking was most active from 2009 to 2011 and not right after publication, although that might also have to do with the relative popularity of CiteULike over time.

<figure>
<img src="sparklines5-500x262.png" alt="sparklines5" />
<figcaption>CiteULike bookmarks, usage stats from PLOS website and blog posts for article <strong>Why Most Published Research Findings Are False</strong> by month, available at <a href="https://web.archive.org/web/20170731170128/http://dx.doi.org/10.1371/journal.pmed.0020124">http://dx.doi.org/10.1371/journal.pmed.0020124</a>.</figcaption>
</figure>

Citation data are unfortunately more difficult to get with exact publication dates (why is that so difficult?), but we can at least look at CrossRef numbers by year for the same article.

<figure>
<img src="sparklines31-e1364340861413.png" alt="sparklines3" />
<figcaption>CiteULike bookmarks, usage stats from PLOS website and blog posts for article <strong>Why Most Published Research Findings Are False</strong> by year, available at <a href="https://web.archive.org/web/20170731170128/http://dx.doi.org/10.1371/journal.pmed.0020124">http://dx.doi.org/10.1371/journal.pmed.0020124</a>.</figcaption>
</figure>

The citation numbers by year are still increasing (the last bar is for 2013), indicating that this article is still of general interest 8 years after publication. This would probably be unusual for a life sciences research article, but the article is an essay looking at common pitfalls in the statistical analysis of research data.
