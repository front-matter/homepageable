---
title: Blog
description: News and articles about scholarly infrastructure, metadata, and science blogging from Front Matter.
# RSS at /posts/index.xml, JSON Feed at /posts/feed.json.
outputs: [html, rss, jsonfeed]
# Defaults for all posts; a post can override them. The citation settings only
# apply to posts with a `bibliography`.
cascade:
  - target:
      kind: page
    params:
      csl: apa
      reference-section-title: References
      # Keep single posts out of the mobile menu.
      sidebar:
        exclude: true
---
