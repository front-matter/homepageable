---
title: Rogue Scholar adds full-text content to all blog post web pages
description: 'Today, the Rogue Scholar science blog archive launched an important new feature: showing the full-text content (in addition to metadata) of all participating blogs on blog post pages. Rogue Scholar has always stored the full-text internally and made it available via the REST API, as the full-text is needed for archiving and full-text search.'
date: '2025-04-14T00:00:00Z'
lastmod: '2025-04-15T07:27:08Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
keywords:
- Information Systems
- Research Data Management Practices
doi: 10.53731/f6tvb-se107
rogueScholarId: jgzq8-jgy08
license: CC-BY-4.0
image: Bildschirmfoto-2025-04-14-um-16.19.00.png
nocite: '@fennerSixMisunderstandingsScholarly2014a, @fennerDataCiteCommonsExploiting2020b'
---

Today, the [Rogue Scholar science blog archive](https://rogue-scholar.org) launched an important new feature: showing the full-text content (in addition to metadata) of all participating blogs on blog post pages. Rogue Scholar has always stored the full-text internally and made it available via the REST API, as the full-text is needed for archiving and full-text search.

The display of full-text content on Rogue Scholar blog post pages gives blog authors immediate feedback on how their blog posts look outside of their blogging platform and how they will be archived. This is especially important for included images and advanced metadata such as references.

<figure>
<img src="Bildschirmfoto-2025-04-14-um-16.32.50.png" />
<figcaption>Screenshot of <a href="https://rogue-scholar.org/records/macsk-y9124">https://rogue-scholar.org/records/macsk-y9124</a></figcaption>
</figure>

The references that Rogue Scholar detects and registers with the Crossref metadata for the post are shown on the same page, giving immediate feedback.

<figure>
<img src="Bildschirmfoto-2025-04-14-um-16.33.15.png" />
<figcaption>Screenshot of <a href="https://rogue-scholar.org/records/macsk-y9124">https://rogue-scholar.org/records/macsk-y9124</a></figcaption>
</figure>

The display of images helps detect broken image links (images are not yet stored with Rogue Scholar) and wrong image sizes. It also shows best practices such as providing figure legends and alt text (both missing in this example):

<figure>
<img src="Bildschirmfoto-2025-04-14-um-16.37.59.png" />
<figcaption>Screenshot of <a href="https://rogue-scholar.org/records/5dgfh-cdh66">https://rogue-scholar.org/records/5dgfh-cdh66</a></figcaption>
</figure>

The display of the full-text also gives quick feedback on full-text search results, e.g. [for the term Xanadu](https://rogue-scholar.org/search?q=content%3Axanadu&l=list&p=1&s=10&sort=bestmatch). Future versions might also show the highlights [returned by the Opensearch](https://opensearch.org/docs/latest/search-plugins/searching-data/highlight/) search index.

This new feature requires re-indexing of all blog posts, as full-text is now stored in HTML instead of markdown format (as both RSS feeds and Rogue Scholar use HTML). About 70% of blog posts are already processed; the remaining posts will be stored as HTML full-text until the end of this week.

With nearly 150 participating blogs, not all formatting edge cases, mostly around custom CSS, could be addressed initially. I hope to resolve the outstanding issues by the end of May. Please reach out via [Slack](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA) or [email](mailto:info@rogue-scholar.org) if you find an issue with the HTML full-text.

Older content such as the first post on my personal blog [@fennerOpenAccessMay2007] from August 2007 has seen several platform migrations (four in this case), so archiving content independent of any platform-specific formatting is important. I hope that the display of the full-text helps with that goal. One positive additional outcome could be that migrating to a different blogging platform becomes easier.
