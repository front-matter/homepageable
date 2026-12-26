---
title: Open Scholarly Metrics for the Journal of Open Source Software
description: The Journal of Open Source Software (JOSS) is a developer friendly, open access journal for research software packages published as open source software. JOSS started publishing in 2016, and has published more than 1,500 articles so far. After five years and that many articles, it is time to have a closer look at how JOSS content is reused.
date: '2021-10-26T00:00:00Z'
lastmod: '2025-01-23T18:05:48Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Chart
doi: 10.53731/rbqhe51-97aq74v-ag89n
license: CC-BY-4.0
image: barchart-1.png
---

The Journal of Open Source Software ([JOSS](https://joss.theoj.org/)) is a developer friendly, open access journal for research software packages published as open source software. JOSS started publishing in 2016, and has published more than 1,500 articles so far. After five years and that many articles, it is time to have a closer look at how JOSS content is reused. Given the context of publishing open access articles about open source software, it is only natural to look at reuse using open (scholarly) metrics, taking advantage of the fact that JOSS is registering all its articles as Crossref DOIs, and Crossref keeps track of citation counts and makes them openly available in the Crossref REST API (via the [is-referenced-by-count](https://stackoverflow.com/questions/48192924/crossref-api-tracing-doi-citations) property). It is straightforward to collect this information from Crossref using a [Jupyter notebook](https://github.com/front-matter/journal-notebooks) and visualize it:

<figure>
<img src="scatterplot.png" />
<figcaption>Citations for JOSS articles as of October 26, 2021.</figcaption>
</figure>

The most obvious finding in this chart is the small number of JOSS papers with very high citation counts, including 2,094 citations for the most-cited paper published in November 2019 (Wickham et al. 2019, Welcome to the Tidyverse [@wickhamWelcomeTidyverse2019a]), and currently 19 papers with at least 19 citations – see all JOSS papers with DOI, title, publication date and citation count [here](https://github.com/front-matter/journal-notebooks/blob/main/works_10.21105_2021-10-26.csv).

While we typically are most interested in citations, there are other dimensions of reuse, summarized for example in this table:

<figure>
<img src="pbio.1001687.g002.png" />
<figcaption>Article-level metrics used by PLOS in August 2013 and their categories. From Fenner et al., 2013, <a href="https://doi.org/10.1371/journal.pbio.1001687">What Can Article-Level Metrics Do for You?</a></figcaption>
</figure>

Tracking views and downloads of scholarly articles is a significant effort as it requires a [standardized approach](https://www.projectcounter.org/), but some of the other dimensions are made easily available via the Crossref Event Data service and can be collected via a [Jupyter notebook](https://github.com/front-matter/journal-notebooks/blob/main/index.ipynb).

Here **Crossref** is the combined number of citations collected via the REST API, **DataCite** is the number of citations of JOSS articles by DataCite DOIs, typically for the software described in the JOSS article [archived via GitHub in the Zenodo software archive](https://guides.github.com/activities/citable-code/), **Twitter** is the number of tweets referencing the JOSS article, **Wikipedia** is the number of Wikipedia edits referencing the JOSS article, **Newsfeed** is the number of blog posts or news articles mentioning a JOSS article, and **Hypothesis** is the number of publicly available [Hypothesis.is](https://web.hypothes.is/) annotations mentioning a JOSS article.

<figure>
<blockquote>
<p>ResumableFunctions: C# sharp style generators for Julia. <a href="https://t.co/F0JsProaQe">https://t.co/F0JsProaQe</a></p>
<p>— JOSS Accepted Papers (\@joss_papers) <a href="https://twitter.com/joss_papers/status/925360225284165633?ref_src=twsrc%5Etfw">October 31, 2017</a></p>
</blockquote>
</figure>

<figure>
<img src="Download--5-.png" />
<figcaption>Distribution of software repo licenses</figcaption>
</figure>

Using the [Jupyter notebook](https://github.com/front-matter/journal-notebooks/blob/main/index.ipynb) there are several paths one could follow to go into more detail. Or one can expand on the work done for JOSS by Charlotte Soneson ([JOSS Submission Analysis](http://www.theoj.org/joss-analytics/joss-submission-analytics.html)) addressing very similar questions and in much more detail (sans the social media usage), for example the software licenses used for the code repositories described in the JOSS papers:

*Note: updated October 26, 2021 with a link to the JOSS analysis done by Charlotte Soneson.*

## References

1.  Wickham H, Averick M, Bryan J, et al. Welcome to the Tidyverse. *JOSS*. 2019;4(43):1686. doi:10.21105/joss.01686 [@wickhamWelcomeTidyverse2019a]
2.  Fenner M. What Can Article-Level Metrics Do for You? *PLoS Biol*. 2013;11(10):e1001687. doi:10.1371/journal.pbio.1001687 [@fennerWhatCanArticleLevel2013]
