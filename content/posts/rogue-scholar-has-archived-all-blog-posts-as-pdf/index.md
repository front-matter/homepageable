---
title: Rogue Scholar has archived all blog posts as PDF
description: The Rogue Scholar science blog archive has now archived all its currently 55,730 blog posts as PDF files. These PDF files use the archival PDF/A-3A format and include the full-text HTML blog post with metadata embedded as Schema.org attachment, and their PDF URLs are included in the Crossref metadata.
date: '2026-09-07T13:24:49Z'
authors:
- name: Martin Fenner
  link: https://orcid.org/0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
- Commonmeta
- InvenioRDM
subjects:
- Information Systems
doi: 10.53731/apaab-tkq88
license: CC-BY-4.0
image: 3367901850_3875429813.jpg
bibliography: bibliography/rogue-scholar-has-archived-all-blog-posts-as-pdf.json
nocite: '@fenner2010'
---

The [Rogue Scholar science blog archive](https://rogue-scholar.org) has now archived all its currently 55,730 blog posts as PDF files. These PDF files use the archival PDF/A-3A format and include the full-text HTML blog post with metadata embedded as Schema.org attachment, and their PDF URLs are included in the Crossref metadata.

Blog posts are published as web pages in HTML format and often authored in Markdown format. So why PDF? I [have been struggling with PDF for a long time](https://doi.org/10.53731/fy8ppqw-wctn03p) [@fenner2008], as it is a horrible authoring format, made famous by Peter Murray-Rust:

> PDF is a hamburger, and we're trying to turn it back into a cow.

At the same time PDF is an excellent archiving format. The [reference manager Papers](https://doi.org/10.53731/fy8ppqw-wctn03p) [@fenner2008] pioneered the idea of managing reference metadata together with PDF attachments, and [other reference managers](https://doi.org/10.53731/r294649-6f79289-8cw42) [@fenner2009] did something similar. This reference manager – PDF integration was further enhanced when more scholarly content became available as Open Access and reference manager Zotero added a **Find Available PDF** integration.

At the same time [PDF/A](https://en.wikipedia.org/wiki/PDF/A) became an official ISO standard for long-term preservation of PDF documents, making it an archiving option for digital repositories such as Rogue Scholar and complementing web-archiving standards such as [WARC](https://archive-it.org/blog/the-stack-warc-file/) developed by the Internet Archive, which [Rogue Scholar uses since October 2023](https://doi.org/10.53731/hhtx0-wb293) [@fenner2023].

PDF/A comes in several flavors and Rogue Scholar uses PDF/A-3A that allows attachments of files in any format, in this case the full-text HTML with embedded schema.org metadata. These metadata are embedded similar how this is done on web pages crawled by Google and others, but is added from the blog post metadata on PDF generation. This makes extraction of metadata and full-text HTML from PDF files much easier and faster and doesn't require machine learning tools such as [GROBID](https://github.com/grobidOrg/grobid). The latest versions of the [commonmeta-py](https://pypi.org/project/commonmeta-py/) library can open these PDF files and extract the full-text and metadata, and for example convert to other formats.

The link to the PDF file is included in the metadata of every Rogue Scholar DOI, enabling downstream workflows to automatically fetch the PDF (all blog posts in Rogue Scholar are open access with a CC-BY license). One of the important use cases is of course reference managers, and the Zotero browser integration will now automatically not only fetch metadata from Rogue Scholar, but also the full-text PDF:

![](Bildschirmfoto-2026-09-07-um-15.23.22.png)

Another interesting use case of these archival PDF files is blog platform migration, e.g. from WordPress to [Eleventy](https://www.11ty.dev/), or from Blogger to [Quarto](https://quarto.org/). While import scripts from other popular platforms exist, this generic archiving format should make it easier to migrate to any blogging platform. More work is of course needed to write import filters for specific platforms, but this is a big step forward.

Finally, the archival PDFs should make it easier to upload full-text content and metadata to other repository platforms, and the obvious starting point is other repositories also using the InvenioRDM platform.

Please reach out via [Slack](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA), [email](mailto:info@rogue-scholar.org), [Mastodon](https://wisskomm.social/@rogue_scholar), or [Bluesky](https://bsky.app/profile/rogue-scholar.bsky.social) if you have any questions or comments

{{< callout type="info" >}}
Rogue Scholar is a scholarly infrastructure that is free for all authors and readers. You can support Rogue Scholar with a one-time or recurring <a href="https://ko-fi.com/rogue_scholar" rel="noreferrer">donation</a> or by becoming a sponsor.
{{< /callout >}}
