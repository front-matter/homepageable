---
title: Every Rogue Scholar blog post now available in Markdown, ePub, and PDF formats
description: 'The Rogue Scholar science blog archive starts 2024 with an important release: all blog posts (more than 13,000) are now available for download in Markdown, ePub, and PDF formats. This builds on work completed in December to store the full text of every Rogue Scholar blog post in Markdown format in the Rogue Scholar backend. Combined with the metadata in YAML format, these posts can now be downloaded via the Rogue Scholar API, e.g.'
date: '2024-01-08T00:00:00Z'
lastmod: '2025-01-23T16:59:53Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
- Open Infrastructure
keywords:
- Information Systems
doi: 10.53731/1dfxr-hs665
rogueScholarId: sbftv-2zf91
license: CC-BY-4.0
image: bookcase.png
---

The [Rogue Scholar science blog archive](https://rogue-scholar.org) starts 2024 with an important release: all blog posts (more than 13,000) are now available for download in Markdown, ePub, and PDF formats. This builds on work completed in December [@fennerArchivingIndividualScience2023] to store the full text of every Rogue Scholar blog post in Markdown format in the Rogue Scholar backend. Combined with the metadata in [YAML format](https://jekyllrb.com/docs/front-matter/), these posts can now be downloaded via the Rogue Scholar API, e.g. <https://api.rogue-scholar.org/posts/10.53731/5vvnh-tnm55?format=markdown>.

This format is compatible with all static site generators used by Rogue Scholar blogs, including [Hugo](https://gohugo.io/), [Jekyll](https://jekyllrb.com/), and [Quarto](https://quarto.org/). And it can be used to import blog posts into blogs powered by a database, including [Wordpress](https://wordpress.org/) and [Ghost](https://ghost.org/). This addresses an important Rogue Scholar use case: making it easier to migrate from one blogging platform to another. More work is needed to update the [Rogue Scholar documentation](https://docs.rogue-scholar.org/), and to enable downloading content and metadata in bulk, i.e. all posts from a blog.

The availability of content and metadata in easily downloadable form enables another important use case, described by Ross Mounce in November [@mounceResilienceAnotherAdvantage2023]:

> **Resilience: another advantage of openly-licensed content**\
> As I allude to in the title of this post. The key differentiators here in open access systems, that make open access more resilient to downtime overall are a) availability on multiple independent platforms and b) open licencing that makes it legally easier to host content in multiple places.

This nicely complements the integration with the Internet Archive that Rogue Scholar started in November [@fennerArchivingRogueScholar2023a], archiving all posts from blogs participating in Rogue Scholar via the [Archive-It service](https://archive-it.org/home/rogue-scholar). The Rogue Scholar API makes it easy to programmatically download content and metadata from scholarly blog posts, and all content is available with an open license ([CC-BY](https://creativecommons.org/licenses/by/4.0/legalcode)) that enables unrestricted reuse.

One limitation of the Markdown format is that for most users it is not the preferred format to read content. Markdown is typically used to safely render content on the web, but for reading scholarly content stored on their computers, most users prefer PDF. That is why Rogue Scholar also offers blog posts converted to PDF format, using the [Pandoc](https://pandoc.org/) universal document converter. An important use case is storing important blog posts in a reference manager. Storing the metadata has always been supported by Rogue Scholar, but now you can also easily attach the full text in PDF format and for example add annotations.

<figure>
<img src="Bildschirmfoto-2024-01-08-um-11.40.09.png" />
<figcaption>Reading Rogue Scholar posts in Zotero</figcaption>
</figure>

Automated PDF generation is not trivial, and the initial implementation still has issues. Some PDFs are not generated properly, and the default layout can be improved. One major challenge is the images attached to blog posts - they are still stored with the respective blogs.

More fundamentally PDF has two important major limitations: it is an output format and can't be used to convert to other formats, and it doesn't easily adapt to smaller screen sizes. [ePub](https://en.wikipedia.org/wiki/EPUB) overcomes both these limitations and therefore Rogue Scholar also provides an ePub version of every blog post, again using Pandoc. As with PDF, there is a lot of work to do to improve the look and feel of the ePub output, and to fix bugs. Look for many small improvements in the coming three months – and please provide feedback via comments and issues at the [Rogue Scholar API open source repository](https://github.com/front-matter/rogue-scholar-api). The popular open source reference manager Zotero is adding ePub support in its upcoming version 7, available in [Zotero 7 Beta since May 2023](https://forums.zotero.org/discussion/105094/announcing-the-zotero-7-beta), and thus ePub can also be used to store the full-text content of Rogue Scholar blog posts.

<figure>
<img src="Bildschirmfoto-2024-01-08-um-12.06.06.png" />
<figcaption>Reading Rogue Scholar posts in Zotero (ePub version)</figcaption>
</figure>

Blog posts in ePub format have been discussed on this blog before. In February 2011 [@fennerEPubWordPressPlugin2011a] I released a Wordpress plugin that turns blog posts into ePub files. Has the time for ePub finally arrived or will PDF remain the preferred format for (shorter) scholarly documents? Or should Rogue Scholar support other output formats, e.g. Journal Article Tag Suite ([JATS](https://pandoc.org/jats.html)), the standard format for scholarly articles?
