---
title: ScienceCard named Finalist in Mendeley/PLoS API Binary Battle
description: I&#39;m very proud to report that ScienceCard last week has been named finalist in the Mendeley/PLoS API Binary Battle. Not bad for a project that started only two months ago in a hackathon following the Science Online London conference and is done in my spare time. The winners of the contest will be named on November 30, but I&#39;m more than happy that the project has even gotten this far.
date: '2011-11-20T00:00:00Z'
lastmod: '2023-09-02T09:19:49Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Hannover Medical School
    ror: https://ror.org/00f2yqf98
tags:
- News
doi: 10.53731/r294649-6f79289-8cw62
license: CC-BY-4.0
image: sciencecard.jpg
---

I'm very proud to report that [ScienceCard](https://web.archive.org/web/20120525033358/http://sciencecard.org/) last week has been [named finalist](https://web.archive.org/web/20120525033358/http://dev.mendeley.com/api-binary-battle) in the Mendeley/PLoS API Binary Battle. Not bad for a project that started only two months ago in a hackathon following the [Science Online London](https://web.archive.org/web/20120525033358/http://www.scienceonlinelondon.org/) conference and is done in my spare time. The winners of the contest will be named on November 30, but I'm more than happy that the project has even gotten this far.

The idea of ScienceCard is threefold:

- make it as easy as possible to create a profile page with your publications
- Automatically collect citations and other metrics for these publications
- make it as easy as possible to reuse this information, e.g. in your personal blog or reference manager

Registration with ScienceCard is easy. You create an account by logging in via Twitter (using the OAuth 2 protocol for the technically inclined), and then add your account name from one or more author identifier services. I added Google Scholar today, the other options are Microsoft Academic Search, AuthorClaim and Mendeley (I'm working on Scopus Author ID). If you add an Microsoft Academic Search or AuthorClaim identifier, ScienceCard will import all your publications from these services. ScienceCard currently only understands publications with a DOI, other scholarly items could be added in the future. With Mendeley and Google Scholar you only link to these services, I'm still having trouble with the Mendeley OAuth 1 authentication and Google Scholar doesn't have an API.

ScienceCard is importing all the relevant bibliographic information using the CrossRef service. And ScienceCard is creating a [shortDOI](https://web.archive.org/web/20120525033358/http://blogs.plos.org/mfenner/2011/10/17/serving-shortdois/) for all papers. But more interestingly, ScienceCard is calculating [article-level metrics](https://web.archive.org/web/20120525033358/http://article-level-metrics.plos.org/) for all publications, and composite numbers for authors. For this ScienceCard is using the PLoS Article-Level Metrics API code, but I have added more sources, including Mendeley, Microsoft Academic Search and altmetric.com (but here only the number of blog posts citing a paper). ScienceCard links to most sources so that you can see the actual citations there, only CrossRef and altmetric.com don't offer that. A future update will show all citations directly in ScienceCard.

ScienceCard tries to display a nice profile page for each researcher, but also makes it easy to reuse the information somewhere else. Each author page is available in six different formats, simply add the extension after the (Twitter) username, e.g. [http://sciencecard.org/mfenner.json](https://web.archive.org/web/20120525033358/http://sciencecard.org/mfenner.json)

- HTML – for regular viewing
- XML – for reuse by another computer
- JSON – for reuse by another computer
- CSV – comma-separated values for import into a spreadsheet
- RIS – for reuse by a reference manager
- BIB – BibTeX, for reuse by a reference manager

![](annotum2.jpg "annotum2")

JSON is the most interesting format, because it makes it very easy to connect two different services. If you for example want to use ScienceCard data on your personal WordPress blog you can simply download my [Contact Info Options WordPress](https://web.archive.org/web/20120525033358/http://wordpress.org/extend/plugins/contact-info-options/) plugin, add your ScienceCard username in your WordPress settings, and do some hacking of the author template. The process is unfortunately different for every WordPress theme, but you can see an example WordPress profile that uses the [Annotum](https://web.archive.org/web/20120525033358/http://annotum.wordpress.com/) theme (and publishing platform) [here](https://web.archive.org/web/20120525033358/http://blogs.scienceonlinelondon.org/annotum/author/mfenner/):

This WordPress author profile is generated on the fly using ScienceCard data, and will therefore automatically update.

The ScienceCard project is still at the beginning, and there are enough ideas to move this project forward in interesting ways. I'm particularly interested in improving the user interface and display of information, adding datasets and other scholarly content, and in integrating with the ORCID unique author identifier service once the service launches in the spring of 2012. If you are interested in learning more about ScienceCard, please contact me via email or Twitter, or attend the altmetrics session at [ScienceOnline2012](https://web.archive.org/web/20120525033358/http://scienceonline2012.com/), which I will do together with Euan Adie from altmetric.com and [PLoS Impact Explorer](https://web.archive.org/web/20120525033358/http://altmetric.com/interface/plos.html), and Jason Priem from [Total Impact](https://web.archive.org/web/20120525033358/http://total-impact.org/) (two other Mendeley/PLoS API Binary Battle finalists).
