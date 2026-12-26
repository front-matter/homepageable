---
title: Creating charts with Datawrapper
description: Figures are an important part of any scientific document. While the kind of figure commonly used obviously varies between disciplines, charts are an important part of many publications.
date: '2013-07-19T00:00:00Z'
lastmod: '2022-08-19T08:38:43Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Public Library of Science
    ror: https://ror.org/008zgvp64
tags:
- Chart
doi: 10.53731/r294649-6f79289-8cw15
license: CC-BY-4.0
nocite: '@darcyCanRelationshipDoctors2009, @moherPreferredReportingItems2009'
---

Figures are an important part of any scientific document. While the kind of figure commonly used obviously varies between disciplines, charts are an important part of many publications. There are two problems in how charts are currently used:

- the data used to draw the chart are not available or difficult to obtain
- charts are drawn as static images with no interactivity, e.g. to see the values of individual data points

Ross Mounce and others did a ****Figures → Data**** project at the recent [hack4ac](http://hacka4ac.com/) to extract data from figures, described in a [blog post](http://rossmounce.co.uk/2013/07/09/hack4ac-recap/). The experience was painful, even though they started with a *really* simple chart.

While we should of course [publish all data associated with a paper](http://datadryad.org/), the smarter strategy to overcome the two limitations above would be to embed the data used for a chart directly into the document. We have many tools that can accomplish this, and I have given an example using R in an [earlier blog post](https://blog.front-matter.de/posts/what-is-scholarly-markdown/). The problem is the sometimes steep learning curve.

One approach is to build an easy-to use online tool, and [Datawrapper](http://datawrapper.de/) is exactly that:

> An open source tool helping anyone to create simple, correct and embeddable charts in minutes.

Datawrapper uses the ****d3.js**** and ****Highcharts**** Javascript libraries for data visualizations, and the service is easy to use. It took me for example about 15 min to generate the chart below. The data used for the chart are embedded (click ****Get the data****) and you can hover over the chart to see the actual numbers by month.

<div class="iframe">

<div id="__svelte-dw" class="dw-chart chart vis-height-fit theme-datawrapper-data vis-d3-lines">

<div id="header" class="dw-chart-header">

# <span class="block-inner">Monthly Article Views Over Time</span>

<span class="block-inner">Monthly HTML views from the PLOS website for two PLOS Medicine articles published July 21, 2009. The striking difference in usage between "Preferred Reporting Items for Systematic Reviews and Meta-Analyses: The PRISMA Statement" (https://doi.org/10.1371/journal.pmed.1000097) and "Can the Relationship between Doctors and Drug Companies Ever Be a Healthy One?" (https://doi.org/<a href="https://doi.org/10.1371/journal.pmed.1000075" class="id-link" target="_blank" rel="nofollow noopener noreferrer" data-ref="linksrc=article_id_link&amp;article_id=10.1371/journal.pmed.1000075&amp;id_type=DOI" data-ga-category="full_text" data-ga-action="DOI" style="font-family: system-ui, -apple-system, &quot;Segoe UI&quot;, Roboto, Oxygen, Ubuntu, Cantarell, &quot;Fira Sans&quot;, &quot;Droid Sans&quot;, &quot;Helvetica Neue&quot;, sans-serif; font-size: inherit; box-sizing: inherit; color: rgb(32, 84, 147); outline: 0px;">10.1371/journal.pmed.1000075</a>) becomes apparent only 18 months after publication.\
</span>

</div>

<div id="chart" class="dw-chart-body" aria-hidden="false">

</div>

<div id="footer" class="dw-chart-footer">

<div class="footer-left">

<span class="footer-block byline-block"> <span class="block-inner"><span class="byline-caption">Chart:</span> Martin Fenner </span> </span><span class="separator separator-before-source"></span> <span class="footer-block source-block"> <span class="block-inner"><span class="source-caption">Source:</span> <a href="http://www.plosmedicine.org/" class="source" target="_blank" rel="noopener noreferrer">PLOS</a></span> </span><span class="separator separator-before-get-the-data"></span> <span class="footer-block get-the-data-block"> <span class="block-inner"><a href="data" class="dw-data-link" aria-label="Get the data: Monthly Article Views Over Time" target="_self">Get the data</a></span> </span>

</div>

<div class="footer-center">

</div>

<div class="footer-right">

</div>

</div>

<div class="dw-after-body">

</div>

</div>

</div>

Most journal articles see the highest usage immediately after publication, and the light purple line shows this pattern for Darcy et al. (2009). The dark purple line for Moher et al. (2009) – published on the same day – on the other hand shows a highly unusual usage pattern, as the usage actually increases over time, starting about 1 1/2 years after publication. The article is a guideline for reporting systematic reviews and meta-analyses, and is now viewed more often than directly after publication four years ago.

Datawrapper does three things: it makes it easy to generate charts, it allows you to embed them directly into your webpage (using an `<iframe>` tag), and it is Open Source software (MIT license, Github repo [here](https://github.com/datawrapper/datawrapper)) so that you can help improve the code and host this service on your own. DataWrapper was written in Javascript and PHP by a group of German journalists, and the main focus is data journalism where the service has become really [popular](http://blog.datawrapper.de/2013/datawrapper-crosses-mark-of-10-million-visits/) with more than 3.5 million views of embedded charts in May 2013 alone.

Datawrapper is a perfect tool for science blogs and websites with scientific content, but it can also enhance the charts in scientific articles. We need a few additional chart types, error bars and more flexible labeling. And we might want to add a license picker, making it easy to add a Creative Commons license so that it is clear how the chart can be reused. Datawrapper is intended for online use, but the service can also save the charts as PNG or PDF. We would want to add saving to SVG (already used for online rendering) for easier embedding into the XML and ePub versions of articles.

## References

D'Arcy, E., & Moynihan, R. (2009). Can the relationship between doctors and drug companies ever be a healthy one? *PLoS Medicine*, *6*(7), e1000075. Retrieved from <http://doi.org/10.1371/journal.pmed.1000075>

Moher, D., Liberati, A., Tetzlaff, J., & Altman, D. G. (2009). Preferred reporting items for systematic reviews and meta-analyses: The pRISMA statement. *PLoS Medicine*, *6*(7), e1000097. Retrieved from <http://doi.org/10.1371/journal.pmed.1000097>

------------------------------------------------------------------------
