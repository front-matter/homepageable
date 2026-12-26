---
title: 'New in Rogue Scholar: filter posts by language'
description: 'The Rogue Scholar science blog archive received a small update today with the following changes: optionally filter blog posts by language, added support for all OECD fields of science and technology, and searching by DOI.'
date: '2023-09-04T00:00:00Z'
lastmod: '2025-01-23T17:08:36Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
doi: 10.53731/ggtnh-1as93
license: CC-BY-4.0
image: photo-1601520525445-1039c1fa232b.jpg
---

The [Rogue Scholar science blog archive](https://rogue-scholar.org) received a small update today with the following changes: optionally filter blog posts by language, added support for all OECD fields of science and technology, and searching by DOI. And it passed another big milestone: more than 5,000 ([5,483](https://rogue-scholar.org/de/posts) today) blog posts are now archived.

## Filter blog posts by language

Rogue Scholar supports science blog posts in any language and the user interface supports English, Spanish, German, French, Portuguese, and Italian. Ninety percent of the archived blog posts are in English, the rest in German or Spanish. With the new filter you can limit search results to your preferred language, e.g. German:

![](Bildschirmfoto-2023-09-04-um-15.10.17.png)

This new feature hopefully makes it easier to find content in languages other than English and encourages more non-English science blogs to join Rogue Scholar.

## Support for all OECD fields

Subject area classification is one important way to find interesting blogs and blog posts. Rogue Scholar started out with the six top-level categories of the widely used [OECD Fields of Science and Technology](https://www.oecd.org/science/inno/38235147.pdf). This week I am adding all 43 second-level categories for a little bit more fine-grained detail. This makes it possible to identify two blogs included in the Rogue Scholar as chemistry blogs and two other blogs as writing about languages and literature.

![](Bildschirmfoto-2023-09-04-um-15.28.10.png)

This is the first iteration of improved OECD fields of science support. Not all categories are already translated into all six supported languages, and the classification into a specific category is sometimes not easy. If you are responsible for a blog on Rogue Scholar, you can change the subject category in your admin dashboard. Future versions of this functionality will support multiple fields of science per blog, and support the (automated) classification of individual posts using machine learning.

## Searching by DOI

The full-text index was updated to support searching by DOI, either as identifier for a blog post or in the references. Searching for the Force11 Software Citation Principles (10.7717/peerj-cs.86 [@smithSoftwareCitationPrinciples2016]) for example returns 14 results from six different blogs:

![](Bildschirmfoto-2023-09-04-um-15.30.49.png)

This functionality will be further enhanced in the future by integrating with the Crossref [Cited-By](https://www.crossref.org/services/cited-by/) service to find citations of Rogue Scholar blog posts elsewhere.

## References

1.  Smith, A. M., Katz, D. S., Niemeyer, K. E., & FORCE11 Software Citation Working Group. (2016). Software citation principles. *PeerJ Computer Science*, *2*, e86. <https://doi.org/10.7717/peerj-cs.86>
