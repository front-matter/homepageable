---
title: The Front Matter Blog migrated to Hugo
description: The Front Matter Blog has migrated from Ghost to Hugo. All DOIs have been updated and old links redirect.
date: 2026-12-30T17:45:39+01:00
authors:
  # As in Quarto: url is the author's page, orcid the bare ORCID.
  - name: Martin Fenner
    url: https://front-matter.de/mfenner/
    orcid: 0000-0003-1419-2405
    affiliations:
      - name: Front Matter
tags: [Hugo]
keywords:
- Information Systems
doi: 10.53731/g6esn-r2018
rogueScholarId: 1b8sh-xy710
license: CC-BY-4.0
image: duck-head-drawing.jpg
imageAlt: Color drawing of the head of a fulvous whistling duck, labeled by hand Dendrocygna fulva.
imageCaption: "[Bird head drawing 575](https://www.flickr.com/photos/smithsonian/17189185436/). Robert Ridgway Papers, Smithsonian Institution Archives, [no known copyright restrictions](https://www.flickr.com/commons/usage/)."
comments:
  id: "117876632434614685"
---

This week the Front Matter Blog migrated to a new blogging platform (Ghost -> Hugo). Hugo is a better fit for a single-author blog where I want to have full control over content and metadata and don't mind working in a text editor (Zed) and the command line (Ghostty). A nice side effect is that hosting a blog with a static site generator is much cheaper (basically free vs. about 30 EUR/month for hosted Ghost Pro) and safer (hosting public static files and no database or server infrastructure).

Part of the motivation to migrate the Front Matter Blog was also to start a new dedicated blog for the Rogue Scholar science blog archive, which I have done on Monday [@fennerWelcomeRogueScholar2026]. Until now the Front Matter blog published regular updates about Rogue Scholar. Both blogs use the same publication workflow, but are otherwise separate.

Migrating 650 blog posts published since 2007 turned out to be straightforward thanks to the archival PDF with attached HTML content and embedded schema.org metadata that Rogue Scholar generates for every blog post [@fennerRogueScholarHas2026a].

The Front Matter Blog now uses [JSON Feed](https://www.jsonfeed.org/) to publish its blog posts, and Rogue Scholar was already doing that for other blogs. JSON Feed can be extended with custom extensions, and I took advantage of work by Egon Willighagen [@willighagenRogueScholarKeeps2026] to provide custom metadata for references and funding, and added affiliation metadata in similar fashion.

The main challenge, and a major motivation for the migration, was integration of references. I built a workflow that exports all references in CSL format from my local Zotero library [@collectifZotero102026], and integrates them into the Hugo markdown file very similar to how Pandoc [does it](https://pandoc.org/demo/example33/8.20-citation-syntax.html). Only that instead of requiring Pandoc, the blog uses a [citeproc](https://pkg.go.dev/github.com/front-matter/citeproc) Go library and [goldmark-citeproc](https://pkg.go.dev/github.com/front-matter/goldmark-citeproc) extension to integrate citeproc with Hugo markdown. This currently requires a patched version of Hugo, as Hugo can't load outside goldmark extensions. The new toolchain (Hugo, citeproc, goldmark-citeproc) is completely written in Go and has already allowed me to fix many outdated and broken references, and more than 75% of blog posts now have references.

As part of the migration I added seven blog posts from my old blog (before I migrated to Nature Network), thankfully archived by the Internet Archive. This includes my very first scholarly blog post from May 1, 2007 about Papers [@fennerPapersITunesYour2007].

Finally, the blog uses the [Hextra](https://github.com/imfing/hextra) theme that uses my favorite CSS library, [Tailwind CSS](https://tailwindcss.com/), and is built and deployed using [GitHub Pages](https://docs.github.com/en/pages). The above toolchain is all open source software and instead of GitHub could also use Gitlab or Codeberg for hosting.

Rogue Scholar continues to support all blogging platforms that provide an RSS Feed of full-text content with an open license, but please reach out if you are interested in adding references to a Hugo-powered scholarly blog.

*Update December 31, 2026: added paragraph about archiving seven blog posts from my first blog published in 2007.*
