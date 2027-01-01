---
title: Formatting references in blog posts
description: References are an essential element of scholarly publications.
date: '2025-01-22T00:00:00Z'
lastmod: '2025-01-23T16:26:11Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Metadata
- Rogue Scholar
keywords:
- Information Systems
doi: 10.53731/2j1hr-5xc16
rogueScholarId: tpww1-tbn52
license: CC-BY-4.0
image: 0_2--1-.jpeg
nocite: '@zaunerSexChromosomeMadness2025, @willighagenFAIRBlogtoblogCitations2024, @marcumDrinkingFirehoseWriteMore2024a, @fennerCommonmetapyNowSupports2024'
---

References are an essential element of scholarly publications. This week the [Rogue Scholar science blog archive](https.//rogue-scholar.org) has improved the display of the references of the blog posts it archives, showing them in the [APA citation style](https://apastyle.apa.org/) if they use a DOI:

<figure>
<img src="Bildschirmfoto-2025-01-22-um-14.00.00.png" />
<figcaption><strong>Sex chromosome madness in the iconic echidna.</strong> <a href="https://doi.org/10.59350/9509z-ns663">https://doi.org/10.59350/9509z-ns663</a></figcaption>
</figure>

This of course also works for references of Rogue Scholar blog posts:

<figure>
<img src="Bildschirmfoto-2025-01-22-um-13.58.13.png" />
<figcaption><strong>FAIR blog-to-blog citations.</strong> <a href="https://doi.org/10.59350/er1mn-m5q69">https://doi.org/10.59350/er1mn-m5q69</a></figcaption>
</figure>

While formal references in science blog posts are not as common as in some other content types, Rogue Scholar has archived [896 blog posts with references](https://api.crossref.org/members/31795/works?filter=has-references%3Atrue&order=desc&sort=published) as of today, and some of them include more than 30 references:

<figure>
<img src="Bildschirmfoto-2025-01-22-um-14.03.01.png" />
<figcaption><strong>Drinking from the Firehose? Write More and Publish Less.</strong> <a href="https://doi.org/10.54900/r8zwg-62003">https://doi.org/10.54900/r8zwg-62003</a></figcaption>
</figure>

The APA style is not only one of the most widely used and documented citation styles, but it also correctly shows DOIs, following the Crossref DOI Display Guidelines [@CrossrefDisplayGuidelines2019]:

> When displaying DOIs, it's important to follow these display guidelines. Crossref DOIs should:\
> \- always be displayed as a full URL link in the form [https://doi.org/10.xx](https://doi.org/10.xxxx/xxxxx)\
> \- not be preceded by doi: or DOI:\
> \- not use *dx* in the domain name part of DOI links\
> \- and we recommend HTTPS (rather than HTTP).

The APA style also supports many different content types, including specific formatting for datasets and software (which require a version number and content type):

<figure>
<img src="Bildschirmfoto-2025-01-22-um-14.23.24.png" />
<figcaption><strong>Commonmeta-py now supports metadata lists.</strong> <a href="https://doi.org/10.53731/b8j4w-zpk40">https://doi.org/10.53731/b8j4w-zpk40</a></figcaption>
</figure>

One could argue that the critical element in a reference is the (machine-readable) DOI or other persistent identifier. Still, the formatted reference string provides important information to the human reader for scanning reference lists.

What is left to do for Rogue Scholar is properly format references in APA style that cite web resources with a URL. This is much more difficult to automate, as even basic metadata such as title, author, and publication date are more difficult to retrieve or don't exist. The commonmeta-py Python library [@Commonmetapy2025] that I currently use to fetch and format DOI metadata has basic support for retrieving schema.org and HTML meta tag metadata embedded into web pages, but more work is needed. The basic assumption is that generating references for blog authors should be easy and requires only a list of DOIs or URLs in a section called **References** at the end of a blog post.

Another question is the persistence of URL references. If I read a scholarly blog post five or ten years after publication, I not only hope the blog post is still available – a major reason I launched the Rogue Scholar science blog archive – but that the most important references are also still available, with content at least similar to what the blog post author was referencing – the never-ending topic of link rot and content drift [@klein2014].

Finally, there is more work needed to make it easy for blog authors to include scholarly references. Very few blogging platforms provide this functionality natively or via an extension.

I hope that the improved display of references in the Rogue Scholar platform announced today encourages blog authors to include formal references in their posts.
