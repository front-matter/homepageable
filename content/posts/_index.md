---
title: Blog
description: News and articles about scholarly infrastructure, metadata, and science blogging from Front Matter.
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
      reference-section-title: References
      # Keep single posts out of the mobile menu.
      sidebar:
        exclude: true
---
