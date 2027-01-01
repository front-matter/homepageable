---
title: The Front Matter blog now uses DOIs
description: Yesterday I started registering DOIs for all Front Matter blog posts. I have registered 100 blog posts by now, and will have completed the registration process for all 450 blog posts on Monday. The DOIs are registered with Crossref which Front Matter joined in August. The blog posts are registered as posted content, and this is done via the metadata in schema.org format exposed on each blog page.
date: '2021-10-14T00:00:00Z'
lastmod: '2025-01-09T23:20:06Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Metadata
keywords:
- Information Systems
doi: 10.53731/rb7xw01-97aq74v-ag7qh
rogueScholarId: 0dpfa-st427
license: CC-BY-4.0
image: Schema_org.png
---

Yesterday I started registering DOIs for all Front Matter blog posts. I have registered 100 blog posts by now, and will have completed the registration process for all 450 blog posts on Monday. The DOIs are registered with Crossref which Front Matter joined in August. The blog posts are registered as [posted content](https://www.crossref.org/documentation/content-registration/content-types-intro/posted-content-includes-preprints), and this is done via the metadata in [schema.org](https://schema.org/) format exposed on each blog page. Besides the required metadata we also register some optional metadata: currently abstract, keywords, license and author ORCID ID – which Crossref uses to automatically push the blog post metadata into the ORCID record. The main metadata missing are references, but that is much more work and something I want to address in 2022. All the required metadata are available from the blogging platform ([Ghost](https://ghost.org/) in our case), with a little bit of extra work needed for some:

- DOIs are generated from the prefix assigned to Front Matter (10.53731) combined with a suffix auto-generated from the database ID for the blog post – using the [uuid-encoder](https://github.com/salieri/uuid-encoder) javascript library to turn the ID into a shorter string in base32 format. This for example turns the ID 6125186c149d573936a81d1b into the DOI 10.53731/r9531p1-97aq74v-ag78v.
- The ORCID ID from each author is pulled from the `homepage` field in the author database.
- The keyword(s) are taken from the tags configured for the blog and used in a particular post.
- The abstract is the beginning of the full text (stripping all tags with the exception of \<b\>, \<i\>, \<em\> and \<strong\>, and limited to 250 characters).
- The license is the same for every blog post, Creative Commons Attribution 4.0 International ([CC-BY 4.0](https://creativecommons.org/licenses/by/4.0/)).

As you can see in the Crossref participating reports, this approach compares favorably with other Crossref members in terms of metadata completeness

<figure>
<img src="Bildschirmfoto-2021-10-14-um-15.34.06.png" />
<figcaption>Participation report Front Matter October 14, 2021.</figcaption>
</figure>

The current focus is on registering all existing blog posts, going forward we will put a workflow in place that automatically registers a DOI when a new blog post is published. This DOI registration will be triggered by a webhook, and I am working on a freely available [GitHub Action](https://github.com/features/actions) for this. If you have an account with Crossref or DataCite, and your blog exposes the required DOI metadata as schema.org, you will be able to use this webhook. But if you rather don't want to get into the technical details but focus on writing meaningful blog posts, [reach out to Front Matter](mailto:info@front-matter.io) and we can set up a blog for you that automatically registers a DOI for each blog post, together with some other unique features such as a full-text search.
