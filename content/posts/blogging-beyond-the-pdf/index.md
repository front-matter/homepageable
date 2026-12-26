---
title: Blogging Beyond the PDF
description: Four weeks ago I wrote about the Beyond the PDF workshop that is planned for January in San Diego. The goal of the workshop is to identify a set of requirements, and a group of willing participants to develop open source code to accelerate scientific knowledge sharing. The Google Group for the workshop has already seen a lot of interesting discussions.
date: '2010-12-05T00:00:00Z'
lastmod: '2022-08-01T06:33:36Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Hannover Medical School
    ror: https://ror.org/00f2yqf98
tags:
- Meeting Report
doi: 10.53731/r294649-6f79289-8cw7p
license: CC-BY-4.0
---

Four weeks ago I [wrote about](https://web.archive.org/web/20120611081800/http://blogs.plos.org/mfenner/2010/11/06/beyond-the-pdf-it-is-time-for-a-workshop/) the [Beyond the PDF](https://web.archive.org/web/20120611081800/https://sites.google.com/site/beyondthepdf/) workshop that is planned for January in San Diego. The goal of the workshop is to identify a set of requirements, and a group of willing participants to develop open source code to accelerate scientific knowledge sharing. The [Google Group](https://web.archive.org/web/20120611081800/http://groups.google.com/group/beyond-the-pdf?pli=1) for the workshop has already seen a lot of interesting discussions. I have since had more time to think about my contribution and decided to propose the following:

Evaluate the blogging software ****WordPress**** as a platform to author, review and publish scientific manuscripts. Extend the ****WordPress**** functionality for authors and citations.

## Blogging Beyond the PDF

Wordpress is a very interesting candidate for this because of the following features:

1.  WordPress is Open Source and can be easily modified and extended by Themes, Plugins, etc.
2.  WordPress is used by millions of users, a market much larger than the scientific software market. Many requirements for a scientific writing platform are not specific for scientific software.
3.  WordPress treats article writing as a workflow that includes collaborative writing, version control, and a document status.

Of course I'm not the first to think about WordPress in this context, the [Code4Lib journal](https://web.archive.org/web/20120611081800/http://journal.code4lib.org/) and [Knowledge Blog](https://web.archive.org/web/20120611081800/http://knowledgeblog.org/) are just two examples. To get started, I installed WordPress and a number of interesting Plugins at a new [Blogging Beyond the PDF](https://web.archive.org/web/20120611081800/http://blogs.xartrials.org/) website. Phil Bourne has kindly provided material from a recent PLoS Computational Biology [paper](https://web.archive.org/web/20120611081800/http://dx.doi.org/10.1371/journal.pcbi.1000976) for the workshop. I formatted a first version of this paper using WordPress and the result can be seen [here](https://web.archive.org/web/20120611081800/http://blogs.xartrials.org/2010/12/05/the-mycobacterium-tuberculosis-drugome-and-its-polypharmacological-implications-2/). There are a lot of rough edges (several tables and most references are still missing), but to me this looks good enough considering this is the result of maybe 10 hours of the work. In the next six weeks I will continue to work on this example manuscript to get a better idea of the strengths and weaknesses of the WordPress platform. I also hope to learn more from the experience of others. My first impressions are below.

## Authors

The [Co-Authors Plus](https://web.archive.org/web/20120611081800/http://wordpress.org/extend/plugins/co-authors-plus/) Plugin enables multiple authors per article. Each author can be linked to an author page for displaying biographical info. WordPress could be extended to include additional info such as institution or past publications. Linking the WordPress user account to the unique author identifier [ORCID](https://web.archive.org/web/20120611081800/http://www.orcid.org/), and describing the role of the author in the paper (e.g. conceived and designed the experiments or analyzed the data) would be particularly interesting. Plugins such as [Edit Flow](https://web.archive.org/web/20120611081800/http://www.editflow.org/) can extend the workflow by adding custom status messages (e.g. resubmission), reviewer comments, and email notifications.

## Figures

Wordpress has good functionality to add figures to articles, including the option to add a caption or resize the figure. In addition, there is a good number of Plugins that help with the resizing, other manipulations and display of images.

## Tables

Wordpress doesn't do tables, but several Plugins add that functionality, including [WP-Table Reloaded](https://web.archive.org/web/20120611081800/http://tobias.baethge.com/wordpress-plugins/wp-table-reloaded-english/). This Plugin adds some very interesting functions, including the option to export table data as CSV or XLS files. This makes it much easier to reuse these data, something that I [find very useful](https://web.archive.org/web/20120611081800/http://blogs.plos.org/mfenner/2010/09/30/why-cant-i-reuse-these-tables-and-figures/).

## Citations

The [WP-Footnotes](https://web.archive.org/web/20120611081800/http://www.elvery.net/drzax/wordpress-footnotes-plugin) Plugin is one of several plugins that adds footnotes to articles. Several Plugins integrate with reference managers such as CiteULike, but the functionality is still very limited compared to how most reference managers are integrated with Microsoft Word or LaTeX.
