---
title: Blog
description: The Front Matter Blog covers the intersection of science and technology since 2007.
# Of the blog, as registered; for the Schema.org metadata of the posts.
doi: 10.53731/front_matter
issn: 2749-9952
# RSS at /posts/index.xml, JSON Feed at /posts/feed.json and /posts/archive.json.
outputs: [html, rss, jsonfeed, jsonfeedarchive]
# Defaults for all posts; a post can override them. All posts cite from one
# bibliography: the Zotero library, exported with `make bibliography`.
cascade:
  - target:
      kind: page
    # Each post has its own JSON Feed, /posts/<slug>/feed.json.
    outputs: [html, jsonfeed]
    params:
      bibliography: bibliography/zotero.json
      csl: apa
      link-citations: true
      reference-section-title: References
      # Keep single posts out of the mobile menu.
      sidebar:
        exclude: true
---
