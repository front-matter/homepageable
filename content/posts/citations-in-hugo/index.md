---
title: Citations in Hugo
description: A sample post that shows how citations and reference lists work in this blog.
date: 2026-12-25
authors:
  - name: Martin Fenner
    link: https://front-matter.de/mfenner/
tags: [Markdown]
bibliography: bibliography/citations-in-hugo.json
draft: true
---

This sample post shows the citation syntax. It is a draft, so it only appears with `hugo server -D`. Replace or delete it.

## Citing

A citation in parentheses is written as `[@fenner2019]` and renders as [@fenner2019]. Without the brackets, the authors become part of the sentence: @ochsner2026 describe rules for scholarly blogging.

Several works go into one citation, with optional prefixes and locators [see @fenner2013; @fenner2019, p. 2].

## Reference list

The works cited are listed at the end of the post. They come from the CSL-JSON file named by `bibliography` in the front matter, for example an export from Zotero:

```yaml
bibliography: bibliography/citations-in-hugo.json
```
