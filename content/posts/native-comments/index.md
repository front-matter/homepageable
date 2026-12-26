---
title: Now with native comments
description: Since last year this blog is powered by the Ghost open source blogging platform. Two important and long-standing shortcomings of the platform were search and comments, which I added via integrating third-party tools (Typesense and Discourse, respectively).
date: '2022-08-17T00:00:00Z'
lastmod: '2022-08-24T18:58:38Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- News
doi: 10.53731/cgdnpqv-vxss4fm
license: CC-BY-4.0
image: Bildschirm-foto-2022-08-15-um-19.51.47.png
---

Since last year this blog is powered by the [Ghost](https://ghost.org/) open source blogging platform. Two important and long-standing shortcomings of the platform were search and comments, which I [added](https://blog.front-matter.de/posts/front-matter-officially-launches-today/) via integrating third-party tools ([Typesense](https://blog.front-matter.de/posts/full-text-search-front-matter-blog/) and [Discourse](https://www.discourse.org/), respectively).

In the last several weeks Ghost team has worked hard to add these features to the core platform, described [here](https://ghost.org/changelog/search/) and [here](https://ghost.org/changelog/native-comments/). These changes do not (yet) work well via the Ghost API, so I decided to drop my [Jamstack](https://jamstack.org/) setup with Ghost as a headless CMS backend and a [frontend](https://github.com/front-matter/bloggable) built with Next.js. Native comments and search are available now, more work is needed to register and display [DOIs for the blog posts](https://blog.front-matter.de/posts/the-front-matter-blog-now-uses-dois/), based on schema.org metadata (which need minor tweaks, e.g. include the license of the blog content), and a Github Actions [workflow](https://github.com/front-matter/bloggable/blob/main/.github/workflows/webhook.yml).

To use the new comments, you have to sign up as a Front Matter Blog member (signup links at the top and bottom of every page). Front Matter membership is free, is needed for commenting to control spam, and optionally includes a newsletter (each new blog post sent via email).

Of course, I am well aware that comments are not a technical problem, but a social problem. But building a community around the Front Matter blog is easier if commenting is easy and doesn't require signing up to an external service with unknown policies around handling personal data.
