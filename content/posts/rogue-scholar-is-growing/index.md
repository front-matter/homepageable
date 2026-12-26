---
title: Rogue Scholar is growing
description: The Rogue Scholar science blog archive continues to grow. It is closing in on 50 science blogs (currently 45), 3,000 blog posts (currently 2,944, of which 2,775 have a DOI), and 250 (currently 212) blog posts with references registered with Crossref. I have set up eleven Mastodon bots for Rogue Scholar blogs after announcing the feature last week.
date: '2023-08-28T00:00:00Z'
lastmod: '2025-01-23T17:09:11Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
doi: 10.53731/hv15p-dx796
license: CC-BY-4.0
image: photo-1590415024718-798cdaab96dd.jpg
---

The [Rogue Scholar science blog archive](https://rogue-scholar.org/) continues to grow. It is closing in on 50 science blogs (currently [45](https://rogue-scholar.org/blogs)), 3,000 blog posts (currently [2,944](https://rogue-scholar.org/posts), of which [2,775](https://api.crossref.org/members/31795/works) have a DOI), and 250 (currently [212](https://api.crossref.org/members/31795/works?filter=has-references:true)) blog posts with references registered with Crossref. I have set up eleven Mastodon bots for Rogue Scholar blogs after announcing the feature [@fennerRogueScholarJoins2023] last week. We have achieved 32% of our funding goal to pay for the archiving of all current Rogue Scholar blog posts.

![](Bildschirmfoto-2023-08-28-um-10.49.56.png)

Also last week, Rogue Scholar added the first [Spanish-language blog](https://rogue-scholar.org/blogs/norbisley) and the first two blogs covering Chemistry ([here](https://rogue-scholar.org/blogs/cwagen) and [here](https://rogue-scholar.org/blogs/rzepa)).

## What's next?

We have done some preliminary work to explore the feasibility of storing blog posts as [ePub](https://en.wikipedia.org/wiki/EPUB) files. This is particularly interesting since [version 7 of the Zotero reference manager](https://forums.zotero.org/discussion/106716/available-for-beta-testing-updated-reader-with-epub-snapshot-support-and-new-annotation-types) will support storing ePub files next to metadata, and already integrates nicely with Rogue Scholar:

<figure>
<img src="Bildschirmfoto-2023-08-28-um-12.28.10.png" />
<figcaption>Zotero picks up references from a <a href="https://rogue-scholar.org/posts?page=1&amp;query=open+access">Rogue Scholar search</a>.</figcaption>
</figure>

The preliminary work on ePub looks good but requires a major architectural change in the backend, which is planned for October.

Last week Rogue Scholar started launching Mastodon bots for the participating science blogs. This service is opt-in, i.e. the blog has to give Rogue Scholar permission to launch the bot and announce new blog posts ([via email](mailto:info@front-matter.io) is the easiest way). The information about the blog provided in Mastodon is exactly the same as on the [Rogue Scholar blogs](https://rogue-scholar.org/blogs) page.

![](Bildschirmfoto-2023-08-28-um-12.33.18.png)

The information posted to the Fediverse by the bot when a new blog post is published is again very similar to what you see on the [Rogue Scholar posts](https://rogue-scholar.org/posts) page but allows direct interactions, e.g. like, boost, bookmark, or comment.

![](Bildschirmfoto-2023-08-28-um-12.44.08.png)

The Mastodon version 4.2.0 release planned for September enables searching of all public posts, and I will work on proper support for searching for the DOI of the blog post.

## What you can do with the Rogue Scholar

- If you write for a blog that you want to be included in the Rogue Scholar, sign up [here](https://rogue-scholar.org/auth/signin).
- If you like to read content via the Rogue Scholar, search for posts [here](https://rogue-scholar.org/posts), follow one or more of the blogs via Mastodon [here](https://rogue-scholar.social/directory), or follow the RSS/Atom feeds of participating blogs [here](https://rogue-scholar.org/blogs)
- If you want to support Rogue Scholar financially, donate [here](https://ko-fi.com/rogue_scholar).
- If you want to learn more about the Rogue Scholar, reach out to me via [email](mailto:info@front-matter.io), [Mastodon](https://hachyderm.io/@mfenner), or [Discord](https://discord.gg/HvbD4dNPFh).

## References

1.  Fenner, M. (2023). *Rogue Scholar joins the Fediverse*. <https://doi.org/10.53731/f1mhr-wps22>
