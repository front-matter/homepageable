---
title: Documentation, documentation, documentation
description: Writing software is more than writing code – good documentation is one essential aspect. A lot of the tools and libraries that make writing documentation easier use markdown as a file format, combined with metadata in yaml format and optionally some additional functionality, e.g. mdx – which combines markdown with jsx for JSX-based projects such as React.
date: '2023-12-07T00:00:00Z'
lastmod: '2025-01-23T17:00:35Z'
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
doi: 10.53731/fgyjr-hg721
rogueScholarId: enefr-z0q29
license: CC-BY-4.0
image: photo-1583521214690-73421a1829a9.jpg
---

Writing software is more than writing code – good documentation is one essential aspect. A lot of the tools and libraries that make writing documentation easier use `markdown` as a file format, combined with metadata in `yaml` format and optionally some additional functionality, e.g. `mdx` – which combines markdown with `jsx` for JSX-based projects such as React.

If you think this sounds like the open-source tooling developed for blogs, you are right, as technical and scientific writing overlap. Some popular libraries for documentation, e.g. [MkDocs](https://www.mkdocs.org/) (Python) or [Docusaurus](https://docusaurus.io/) (Javascript) could be tweaked and used for blogging, and [Quarto](https://quarto.org) launched last year as *an open-source scientific and technical publishing system.*

Given my investment in building [tools and services](https://rogue-scholar.org) around science blogging, it should not come as a surprise that I am consolidating the tooling for the documentation of my open-source software projects. Three weeks ago I relaunched one of my two blogs [@fennerProgrammableBlog2023a] using Quarto. This week I am relaunching the following documentation sites also using the Quarto:

- [Commonmeta](https://commonmeta.org) - a metadata standard for scholarly metadata
- [Commonmeta-py](https://python.commonmeta.org) - a Python implementation of commonmeta
- [Commonmeta-ruby](https://ruby.commonmeta.org) - a Ruby implementation of commonmeta
- [Rogue Scholar](https://docs.rogue-scholar.org) - an archive for scholarly blog posts

Previously, the documentation for these libraries and services used `MkDocs` and `Nextra` ([using React, Next.js, and MDX](https://nextra.site/)) with markdown files and YAML front matter. The [commonmeta-py](https://python.commonmeta.org) documentation also included several Jupyter notebooks, which are nicely supported by Quarto out of the box:

<figure>
<img src="Bildschirmfoto-2023-12-07-um-18.57.38.png" />
<figcaption><a href="https://python.commonmeta.org/writers/bibtex_writer">commonmeta-py documentation for the BibTex Writer</a></figcaption>
</figure>

There is still a lot of work to do to improve the documentation – always the hardest part. I wrote a [new page](https://docs.rogue-scholar.org/wordpress) about using Rogue Scholar with a Wordpress blog and plan to document my experience with other popular blogging platforms. The [commonmeta-ruby](https://ruby.commonmeta.org) documentation is still rudimentary, and I have started to experiment with Jupyter notebooks written in Ruby. The [OpenAPI documentation](https://api.rogue-scholar.org/docs) of the Rogue Scholar API is not integrated into the Quarto Rogue Scholar documentation yet, and I am evaluating [Quartodoc](https://github.com/machow/quartodoc) to automate the documentation of Python methods and classes similar to what [Sphinx](https://www.sphinx-doc.org/en/master/) is providing.

One feature that Quarto has in common with other open-source documentation systems is that the source code, including the markdown files, is hosted in a public code repository, so questions, comments, or suggested changes are easy:

<figure>
<img src="Bildschirmfoto-2023-12-07-um-18.52.19.png" />
<figcaption><a href="https://docs.rogue-scholar.org/wordpress">Rogue Scholar Documentation for Wordpress</a></figcaption>
</figure>

Please use this functionality if you want to help improve the documentation, or if you find functionalities that should be documented better.
