---
title: Every Rogue Scholar blog post now also available in JATS XML format
description: 'On Monday the Rogue Scholar science blog archive added support for exporting the blog posts in various formats: markdown, ePub, and PDF. Today I am adding another export format: JATS XML, the standard format for scholarly articles. JATS is again automatically generated with the Pandoc universal document converter, with some initial tweaks of the Rogue Scholar metadata.'
date: '2024-01-10T00:00:00Z'
lastmod: '2025-01-23T16:57:49Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
- Metadata
keywords:
- Information Systems
doi: 10.53731/3w1ye-q6z42
rogueScholarId: 286js-p5270
license: CC-BY-4.0
image: bookcase_jats-1.png
---

On Monday the Rogue Scholar science blog archive added support for exporting the blog posts in various formats [@fennerEveryRogueScholar2024c]: markdown, ePub, and PDF. Today I am adding another export format: [JATS XML](https://jats.nlm.nih.gov/), the standard format for scholarly articles. JATS is again automatically generated with the [Pandoc](https://pandoc.org/) universal document converter, with some initial tweaks of the Rogue Scholar metadata.

[Rogue Scholar Search](https://rogue-scholar.org) now displays several output options for each of the currently 13,301 science blog posts:

![](Bildschirmfoto-2024-01-10-um-15.26.08.png)

Similar to the ePub and PDF formats, this is an initial version of JATS XML, expect to see improvements in the next three months.

The blog posts in markdown, ePub, PDF, and JATS XML formats are available via the [Rogue Scholar API](https://api.rogue-scholar.org/posts), either fetched from the search index (markdown), or generated on the fly (ePub, PDF, JATS XML) from the markdown format. To make automated machine access easier, I have also started to update the DOI metadata, which now include links to these full-text versions (it will take a few weeks to update all 10K+ metadata records). This will hopefully simplify the discovery of these output formats, e.g. the [Find available PDF](https://forums.zotero.org/discussion/103321/how-does-find-available-pdf-works) functionality in the reference manager Zotero.

There is a lot more work needed to improve these output formats, and all help from the Rogue Scholar community is greatly appreciated. PDF is generated with the help of the [Weasyprint](https://weasyprint.org/) open source library and currently uses the Pandoc default template and CSS. ePub and JATS XML are generated from Pandoc without additional tools, but allow a great deal of customization via Pandoc templates, CSS, and Lua or Python filters.

Pandoc JATS XML support has a special place in my heart, as I wrote a Pandoc custom writer [@fennerMarkdownJATSXML2013a] in Lua 10 years ago that helped adding JATS support to the main Pandoc application (added in [Pandoc 2.0](https://github.com/jgm/pandoc/releases/tag/2.0) October 2017).

Finally, the addition of JATS XML support again demonstrates that scholar publishing doesn't have to be complicated, expensive, or take forever.
