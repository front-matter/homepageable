---
title: Rogue Scholar joins the Fediverse
description: Today I am happy to announce that the Rogue Scholar science blog archive has joined the Fediverse, the federated social network that communicates using the ActivityPub protocol. I have launched a Mastodon instance at Rogue Scholar Social that accepts Science Blog bots as accounts, publishing summaries of blog posts.
date: '2023-08-21T00:00:00Z'
lastmod: '2025-01-23T17:09:36Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
doi: 10.53731/f1mhr-wps22
license: CC-BY-4.0
image: photo-1582213782179-e0d53f98f2ca.jpg
---

Today I am happy to announce that the Rogue Scholar science blog archive has joined the [Fediverse](https://en.wikipedia.org/wiki/Fediverse), the federated social network that communicates using the [ActivityPub](https://en.wikipedia.org/wiki/ActivityPub) protocol. I have launched a Mastodon instance at [Rogue Scholar Social](%20https://rogue-scholar.social) that accepts Science Blog bots as accounts, publishing summaries of blog posts.

<figure>
<img src="Bildschirmfoto-2023-08-21-um-09.25.37.png" />
<figcaption>Local live feed at <a href="https://rogue-scholar.social/public/local">https://rogue-scholar.social/public/local</a></figcaption>
</figure>

Science blogs are typically read by going to the blog homepage with a web browser or using an RSS reader. More recently, newsletters have also become popular. These three approaches (web, feed reader, and email) combine discovery and reading of content in different ways. The discovery part can be augmented by social media, and Twitter has played a central role in this for more than 10 years. Unfortunately, Twitter (as we knew it) no longer exists, and we have to use other social media channels to discover interesting scholarly content.

In the past nine months, [Mastodon](https://mastodon.social), has emerged as the most popular alternative to Twitter for scientists [@vidal2023]. It is fundamentally different from Twitter, and other popular social media providers. It is based on a federated architecture (using the [ActivityPub](https://en.wikipedia.org/wiki/ActivityPub) protocol) and uses Open Source software ([available on GitHub](https://github.com/mastodon/mastodon)) so that everybody can install their own instance of Mastodon ([or other software using the ActivityPub protocol](https://github.com/BasixKOR/awesome-activitypub)). This flexibility and openness make using Mastodon harder to use but easier to customize to the needs of a science blog reader.

The Rogue Scholar Mastodon instance is different from most other Mastodon instances in that it is not open for new users to join. It doesn't have personal accounts, only bots for blogs that participate in the Rogue Scholar science blog archive. To create a Mastodon account for your blog, open your blog configuration in the Rogue Scholar dashboard (login via the sign in link on the [Rogue Scholar homepage](https://rogue-scholar.org/)) and enter a unique name (only lowercase letters and underscore are allowed). Account creation and posting messages for new blog posts are not automated yet, but there is nothing else for blog authors to do.

![](Bildschirmfoto-2023-08-21-um-09.59.49.png)

As a science blog reader, go to the Rogue Scholar Mastodon instance profiles directory and subscribe to one or more science blogs participating in the Rogue Scholar Mastodon service.

![](Bildschirmfoto-2023-08-21-um-11.30.16.png)

Depending on your Mastodon client (here I use [Ivory](https://tapbots.com/ivory/mac/) for Mac) you see a summary of the latest blog post in your feed. Clicking on the link (the DOI) leads you to the full-text post, but you can also like, share or boost the blog post, or post a comment.

![](Bildschirmfoto-2023-08-21-um-11.36.39-1.png)

If you have problems configuring Mastodon for your blog in Rogue Scholar, or following a Rogue Scholar blog via Mastodon, [send an email](mailto:info@front-matter.io) or [ping me on Mastodon](https://hachyderm.io/@mfenner).

The next steps in the next few weeks are:

- Refine the Rogue Scholar / Mastodon integration, including automation
- Look into features currently missing but important for science blogs such as integration with full-text search and support for more metadata. The Rogue Scholar Mastodon instance is running the latest beta version of Mastodon ([v4.2.0-beta1](https://github.com/mastodon/mastodon/releases/tag/v4.2.0-beta1)), which displays more information in the preview card (blog name, publication date, and beginning of description):

![](Bildschirmfoto-2023-08-21-um-12.01.34.png)

## References

1.  Vidal Valero, M. (2023). Thousands of scientists are cutting back on Twitter, seeding angst and uncertainty. *Nature*, *620*(7974), 482–484. <https://doi.org/10.1038/d41586-023-02554-0>
