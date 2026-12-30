---
title: Blog
description: The Front Matter Blog covers the intersection of science and technology since 2007.
# RSS at /posts/index.xml, JSON Feed at /posts/feed.json.
outputs: [html, rss, jsonfeed]
# Defaults for all posts; a post can override them. All posts cite from one
# bibliography: the Zotero library, exported with `make bibliography`.
cascade:
  - target:
      kind: page
    params:
      bibliography: bibliography/zotero.json
      csl: apa
      link-citations: true
      reference-section-title: References
      # Keep single posts out of the mobile menu.
      sidebar:
        exclude: true
---
