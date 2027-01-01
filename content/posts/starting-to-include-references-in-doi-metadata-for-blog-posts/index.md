---
title: Starting to include references in DOI metadata for blog posts
description: Two weeks ago I started registering DOIs for blog posts included in the Rogue Scholar blog archive. It is an automated process but involves a lot of manual checks. So far I have registered 231 blog posts from 20 different science blogs, and I hope to finish the DOI registrations by the end of the month.
date: '2023-06-16T00:00:00Z'
lastmod: '2025-01-23T17:20:53Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
keywords:
- Information Systems
doi: 10.53731/6mkrk-dzh02
rogueScholarId: hd47x-3be28
license: CC-BY-4.0
image: article2-1-1.png
---

Two weeks ago I started registering DOIs [@fennerStartingRegisterDOIs2023] for blog posts included in the Rogue Scholar blog archive. It is an automated process but involves a lot of manual checks. So far I have registered [231 blog posts](https://api.crossref.org/prefixes/10.59350/works) from 20 different science blogs, and I hope to finish the DOI registrations by the end of the month. Going forward these DOI registrations will happen automatically whenever one of the science blogs included in the Rogue Scholar publishes a new post. I do this by monitoring the RSS feeds of these blogs, which I also use to generate the DOI metadata.

The DOI registrations include required and recommended metadata, including

- Author ORCID ID if provided by the blog
- Abstract
- Language of the post
- License (all Rogue Scholar blogs use the [Creative Commons Attribution 4.0 license](https://creativecommons.org/licenses/by/4.0/legalcode))

Because all Rogue Scholar blog posts are archived as full-text, we can extract additional metadata and register them with Crossref. The obvious first candidate is references, and today the Rogue Scholar has started to add them to the DOI metadata it registers with Crossref. The workflow for adding references follows the same principles I also use elsewhere for the Rogue Scholar:

- No particular technical effort is required for blog authors
- Using open source software and open access content
- The process should be simple and cheap

The initial implementation uses the standard formatting for references: a section at the end of the text, starting with an HTML \<h2\>, \<h3\> or \<h4\> header and the word **References**, followed by a list of links that are either DOIs or generic URLs. This pattern is so common [@fennerReferenceListsTables2016] that Crossref colleague Geoff Bilder uses it in presentations, and it is immediately recognized by most audiences:

![](article2-1-1-1.png)

Because some blogs have additional text after their references, I strip any text (and the included links) after an additional \<h2\>, \<h3\>, \<h4\>, or \<hr\> HTML tag.

You can use the Crossref API to find Rogue Scholar DOIs with references (four blog posts as I write this) using the query <https://api.crossref.org/prefixes/10.59350/works?filter=has-references:true>

When registering references I automatically check whether they resolve (using an HTTP HEAD request), to at least prevent typos or otherwise wrong DOIs/other URLs. I am not registering additional metadata for the references (e.g. the title), as this would dramatically increase the effort for blog authors, and that information is available in the original blog post.

About 5% of the so far about 450 Rogue Scholar blog posts have references (the registration of the references with Crossref is ongoing). I hope that including the references in the DOI metadata will encourage blog authors to include more references, and I am of course open to feedback regarding the best workflows. The references in Rogue Scholar posts are of course not limited to journal articles, preprints, or conference proceedings, but can also include datasets, software (such as the software used to generate the Crossref metadata [@Commonmetaruby2024]), or anything with a URL that needs referencing.

Of course I am fully aware that including references is only part of the story. I assume that Rogue Scholar blog authors are also interested in citations of their blog posts, and thanks to the work by many organizations including Crossref and [OpenCitations](https://opencitations.net/) Open Citation data has reached a critical milestone [@fennerOpenCitationData2021]. I will update the Rogue Scholar to display these citations in the coming months.
