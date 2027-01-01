---
title: The programmable blog
description: Today I am relaunching the Syldavia Gazette blog on a new blogging platform, switching from Ghost to Quarto. This allows me to use Jupyter notebooks in the blog to help generate blog posts.
date: '2023-11-14T00:00:00Z'
lastmod: '2025-01-23T16:59:11Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- News
- Rogue Scholar
keywords:
- Information Systems
doi: 10.53731/ch2e1-1cm64
rogueScholarId: a835f-3vc73
license: CC-BY-4.0
image: photo-1516414447565-b14be0adf13e.jpg
---

Today I am relaunching the [Syldavia Gazette](https://syldavia-gazette.org) blog on a new blogging platform, switching from [Ghost](https://ghost.org) to [Quarto](https://quarto.org/). This allows me to use [Jupyter notebooks](https://quarto.org/docs/reference/formats/ipynb.html) in the blog to help generate blog posts. The Syldavia Gazette (the other blog I manage besides the Front Matter blog) description says

> The Syldavia Gazette is a newsletter highlighting interesting science stories from around the web.

With the launch of the [Rogue Scholar](https://rogue-scholar.org) science blog archive and the growth of content ([10,858 posts](https://api.rogue-scholar.org/posts) as of today) the Syldavia Gazette in August switched focus to highlight Rogue Scholar blog posts [@fennerRogueScholarWeekly2023a]. This not only makes it much easier for me to find interesting science stories using the Rogue Scholar full-text search [@fennerFulltextSearchAdded2023a], but also facilitates reuse by readers, as all Rogue Scholar posts come with a DOI with rich metadata, are freely available with an open license ([CC-BY](https://creativecommons.org/licenses/by/4.0/legalcode)) as full-text, and are archived with the Internet Archive [@fennerStartingNovemberAll2023]. With the release of a dedicated API [@fennerRogueScholarHas2023a] last month, programmatic access to Rogue Scholar content has become much easier, and the relaunched Syldavia Gazette takes advantage of that.

The Syldavia Gazette currently publishes two kinds of blog posts:

- [A weekly digest](https://syldavia-gazette.org/index.html#category=digest) of all Rogue Scholar posts published in the past week is published every Wednesday afternoon.
- Overlay blog posts [@fennerGeneratingOverlayBlog2023a] about a particular topic, taking content from the Rogue Scholar archive and adding an editorial, are published every few weeks. The first overlay blog post – edited by [Heinz Pampel](https://orcid.org/0000-0003-3334-2771) and celebrating [Open Access Week](https://www.openaccessweek.org/)– was published three weeks ago [@pampelOpenAccessWeek2023a].

Both formats benefit from automation, using [Jupyter notebooks](https://jupyter.org/) and the Rogue Scholar API to either automatically generate a [weekly digest](https://syldavia-gazette.org/notebooks/weekly_digest), or to generate a draft blog post around a [specific topic](https://syldavia-gazette.org/notebooks/retraction_watch) that can then be finalized manually. The two notebooks not only automatically generate a summary (in a format similar to the [listing of posts](https://rogue-scholar.org) on the Rogue Scholar website), but also automatically generate a list of references based on the Rogue Scholar metadata. With the switch to Quarto, the notebooks can now be run directly in the blog, simplifying the process – the notebook *is* the blog post.

Depending on your preferred editor, you can write and run the notebooks in a [text editor](https://quarto.org/docs/tools/text-editors.html), [in the RStudio IDE](https://quarto.org/docs/tools/rstudio.html), or in [Jupyterlab](https://quarto.org/docs/tools/jupyter-lab.html). Notebooks can be written in the Quarto `.qmd` format or as `.ipynb` files. Besides the execution of notebooks, Quarto has other convenient features for scholarly documents, including support for [references](https://quarto.org/docs/authoring/footnotes-and-citations.html) ([working with the Zotero](https://quarto.org/docs/visual-editor/vscode/index.html#zotero-citations) Reference Manager), built-in support for DOIs and ORCID IDs, and support for a variety of output formats (including, PDF, ePub, and JATS) via [Pandoc](https://pandoc.org). If you want to use a [static site generator](https://jamstack.org/generators/) for your scholarly blog (as about [25% of Rogue Scholar](https://rogue-scholar.org/about#stats) blogs do), take a close look at Quarto.

Static site generators such as Quarto are not the best fit for everyone. For other blogs, a traditional blogging platform backed by a database and with a user-friendly web frontend might be the better option, and Wordpress is the [most popular platform](https://rogue-scholar.org/about#stats) amongst Rogue Scholar blogs, used by 38% of all blogs. Rogue Scholar supports all blogging platforms and currently is used by about 10 different platforms.

In the coming weeks and months, I will work on improving the Syldavia Gazette blog. Quarto for example currently only supports RSS feeds and not Atom or JSON feeds, which work better with additional author metadata such as the ORCID ID and/or multiple authors. And just yesterday [@voncsefalvayAutoDOIQuartoPosts2023] Chris von Csefalvay published a blog post on how to automate the integration of Rogue Scholar DOIs into a Quarto blog.

This change of the blogging platform from Ghost to Quarto involved a lot of copy-pasting, which was okay as the Syldavia Gazette currently has fewer than 20 posts. But for bigger migrations, it would be great to have a canonical data exchange format to make the process easier, a goal for the Rogue Scholar platform for 2024.
