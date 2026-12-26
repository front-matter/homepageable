---
title: CrowdoMeter – or trying to understand tweets about journal papers
description: 'Last Friday Gunther Eysenbach published a very interesting paper in the Journal of Medical Internet Research (JMIR):'
date: '2011-12-20T02:00:00Z'
lastmod: '2026-09-02T18:23:33Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Hannover Medical School
    ror: https://ror.org/00f2yqf98
tags:
- Research Blogging
doi: 10.53731/mqwrg-sz979
license: CC-BY-4.0
image: 29dc32e59e29dc5b04adb4082bf08fd9-1.png
nocite: '@eysenbachCanTweetsPredict2011'
---

Last Friday Gunther Eysenbach published a very interesting [paper](https://web.archive.org/web/20161211120529/http://dx.doi.org/doi:10.2196/jmir.2012) in the *Journal of Medical Internet Research (JMIR)*:

> Can Tweets Predict Citations? Metrics of Social Impact Based on Twitter and Correlation with Traditional Metrics of Scientific Impact

Gunther Eysenbach analyzed a total of 4208 tweets citing 286 distinct JMIR articles. 60% of the tweets were sent the day the paper was published, or the day after:

<figure>
<img src="29dc32e59e29dc5b04adb4082bf08fd9.png" />
<figcaption><strong>Figure 3.</strong> Tweetation dynamics. <em>From</em> <a href="https://web.archive.org/web/20161211120529/http://dx.doi.org/doi:10.2196/jmir.2012"><em>Eysenbach 2011</em></a><em>, distributed under the terms of the Creative Commons Attribution 2.0 License.</em></figcaption>
</figure>

There was a correlation between the number of tweets about a JMIR paper, and the number of citations in Google Scholar or Scopus (analyzed 17-29 months later). Highly tweeted papers were more likely to become highly cited, but the numbers were to small for any firm conclusions (12 out of 286 papers were highly tweeted).

This is a great study because it shows empirically what many of us felt already: Twitter is one of the fastest tools to discover newly published scholarly papers, and the number of tweets is an important measure of scholarly impact. This is an important paper for the [altmetrics](https://altmetrics.org/manifesto/) movement, even though Gunther Eysenbach in the paper says that he doesn’t like the term. In the paper he coins the term tweetations for tweets citing a paper – I personally prefer the term citation for all content linking to and discussing a scholarly work. Not surprisingly the paper has been tweeted more than 250 times in the first few days after publication, and will certainly become highly cited.

## Are altmetrics only about counting citations?

A few weeks ago Euan Adie from [altmetric.com](https://altmetric.com/) suggested to me that we do a little research project for the altmetrics session we moderate together at the [ScienceOnline2012](https://web.archive.org/web/20161211120529/http://scienceonline2012.com/) conference in January. We both felt that altmetrics could be improved by taking a closer look at the content of social media discussing scholarly works, and that using the Citation Typing Ontology ([CiTO](https://purl.org/spar/cito/)) would be a good start. CiTO is an ontology for the characterization of citations, and we agreed that crowdsourcing would be the only way we could do this with a large enough number of social media contributions, and with only a few weeks left before ScienceOnline2012. The project launched today at [http://crowdometer.org](https://web.archive.org/web/20161211120529/http://crowdometer.org/).

To get this project started in time we had to make two other simplifications: a) we use only a subset of 7 CiTO relationships (see below, *cito:usesConclusionsFrom* is new in CiTO 2.1, and was added for us by David Shotton), and b) we focus on short content (Twitter, Facebook Walls, Google+), as it would be much more difficult to crowdsource the semantic meaning of a blog post and similar longer content.

![](crowdometer1--2-.png)

The social media data for this project were all collected by Euan Adie at his altmetric.com site, and consist of 500 tweets, Facebook Wall posts and Google+ comments about scholarly papers from the month of October. In the end we used only tweets, but they made up more than 90% of the posts anyway.

Users can classify these tweets in two ways, either by browsing or searching the list of nearly 500 tweets, or by getting presented random tweets (hint: search for “I’m feeling lucky” in CrowdoMeter). You have to register via your Twitter account to classify tweets.

CrowdoMeter is doing a basic analysis of the crowdsourcing effort in [real-time](https://web.archive.org/web/20161211120529/http://crowdometer.org/ratings), allowing everyone to follow along:

![](crowdometer--1-.png)

We are still learning how to attract as many users as possible to help with this effort, but a long list of tweets about hopefully interesting papers, an uncluttered user interface, the real-time analysis and a high score list seem to be good start. We hope to have enough classifications together when we discuss this and other altmetrics projects at ScienceOnline2012 next month.
