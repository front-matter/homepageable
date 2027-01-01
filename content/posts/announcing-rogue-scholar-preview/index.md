---
title: Announcing Rogue Scholar Preview
description: 'Today the Rogue Scholar science blog archive launched a new feature: Rogue Scholar Preview. This new functionality enables the import of new science blogs into the preview version of the production service, located at https://preview.rogue-scholar.org. This allows users to see how their blog posts will look like in the Rogue Scholar service, and to resolve issues if necessary.'
date: '2024-02-12T00:00:00Z'
lastmod: '2025-01-09T19:59:04Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
keywords:
- Information Systems
- Information Systems and Management
- Scientific Computing and Data Management
doi: 10.53731/xwxf3-92j40
rogueScholarId: agzcs-xa132
license: CC-BY-4.0
image: photo-1426604966848-d7adac402bff.jpg
---

Today the Rogue Scholar science blog archive launched a new feature: **Rogue Scholar Preview**. This new functionality enables the import of new science blogs into the preview version of the production service, located at <https://preview.rogue-scholar.org>. This allows users to see how their blog posts will look like in the Rogue Scholar service, and to resolve issues if necessary. Until approved, blogs in preview status don't show up in the production service, don't have DOIs registered for their content, are not archived via Internet Archive, and can easily be removed from Rogue Scholar.

To enable this functionality, work on the Rogue Scholar backend was needed to support some of the key functionalities of the Rogue Scholar service for posts without DOIs and a long-term archiving strategy – for example PDF downloads of full-text content and generation of formatted citations.

Two science blogs are currently included in Rogue Scholar Preview. All posts have a *Pending* tag, no DOI, but otherwise look similar to regular Rogue Scholar posts:

![](Bildschirmfoto-2024-02-12-um-12.52.27.png)

There are only three minor suggestions in this example: the author ORCID ID could be added, the tag *Blog* doesn't really make sense for posts imported into Rogue Scholar (this can be fixed in the Rogue Scholar API), and a feature image would be nice. But overall the 10 posts (the default number for the preview import) look good, and I expect the blog ([Science in the Open](https://preview.rogue-scholar.org/blogs/cameronneylon)) to soon show up in the Rogue Scholar production service.

Major issues with adding blogs to Rogue Scholar are rare, and are listed in the Rogue Scholar signup form:

<figure>
<img src="Bildschirmfoto-2024-02-12-um-13.06.58.png" />
<figcaption>Rogue Scholar signup form</figcaption>
</figure>

One common issue is accessing blog posts beyond the most recent (e.g. the last 10) posts. Some blogging platforms have APIs, or pagination in their Atom/RSS feeds, and it is easy to add this functionality for open source blogging platforms such as Hugo or Jekyll.

Minor issues are more common and typically revolve around authorship:

- multiple authors of posts are not supported in the RSS feed format (and the blogging platform doesn't support Atom feeds),
- the blog post authors are different from the author(s) used by the blogging platform. Sometimes this happens with group blogs, especially with Wordpress (which requires a plugin to [enable multiple co-authors](https://docs.rogue-scholar.org/wordpress)).

The new Rogue Scholar Preview service further simplifies full-text search, DOI registration, and archiving for science blogs and demonstrates that scholarly infrastructure doesn't need to be complicated, expensive, and boring.
