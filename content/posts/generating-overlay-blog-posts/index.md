---
title: Generating Overlay blog posts
description: On Monday the Rogue Scholar science blog archive launched a dedicated API. Today I am reporting on the first Jupyter notebook using that API to generate an overlay blog post.
date: '2023-10-11T00:00:00Z'
lastmod: '2025-01-23T17:03:35Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Feature
- Rogue Scholar
keywords:
- Information Systems
doi: 10.53731/gzrse-p5d35
rogueScholarId: e11p5-fns88
license: CC-BY-4.0
image: photo-1552425083-0117136f7d67.jpg
---

On Monday the Rogue Scholar science blog archive launched a dedicated API [@fennerRogueScholarHas2023a]. Today I am reporting on the first Jupyter notebook using that API to generate an overlay blog post.

> An **overlay journal** or **overlay ejournal** is a type of open access academic journal, almost always an online electronic journal (ejournal), that does not produce its own content, but selects from texts that are already freely available online. From [Wikipedia](https://en.wikipedia.org/wiki/Overlay_journal)

An **overlay blog post** applies the idea of an **overlay journal** to science blog posts, and the Rogue Scholar API – in combination with content that has an open license ([CC-BY](https://creativecommons.org/licenses/by/4.0/legalcode)) – makes that easy.

The Jupyter notebook that I started and [made available via GitHub](https://github.com/front-matter/rogue-scholar-notebooks) and Zenodo [@fennerFrontmatterRoguescholarnotebooksInitial2023] fetches all blog posts using a search term and some other conditions (here written in English and published after 2010). I thought a good search term to try out the concept would be **Retraction Watch**, after the announcement in September [@crossrefCrossrefAcquiresRetraction2023] that *Crossref has acquired the Retraction Watch database of expressions of concerns and retractions and has made it openly accessible to anyone who wants to use it.*

The notebook includes this note:

> [!NOTE] 💡
> We use the query `retraction watch`. We limit results to posts published since `2010` (the year Retraction Watch launched) and `en` as language. We retrieve the `title`, `authors`, `publication date`, `abstract`, `blog name`, `doi` and `url.`We sort the results in reverse chronological order (newest first).

The query for that search term returned 17 blog posts included in Rogue Scholar (out of about 9,000 posts), and manual curation narrowed that list further down to 12 posts (visualized with [Mermaid](https://mermaid.js.org/)):

![](mermaid-figure-1.png)

The notebook then generates a bibtex file of all 12 blog posts (easy as they all have DOIs) and generates a summary written in markdown using the title, author, blog name, publication date, and abstract.

## Conclusions

The notebook needs some more fine-tuning, and I plan to publish the first overlay blog post next week. But notebooks are an interesting approach to automate the generating of overlay blog posts, open to everyone as the content of the Rogue Scholar API is freely available for reuse. I particularly like using both automation and manual curation using open source tools, which is a powerful combination
