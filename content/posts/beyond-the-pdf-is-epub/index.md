---
title: Beyond the PDF … is ePub
description: 'Having breakfast at the end of a conference is a good way to recap what was discussed and can help to generate new ideas. Two years ago at ScienceOnline09 a conversation with Cameron Neylon that followed up on the session Reputation, authority and incentives. Or: How to get rid of the Impact Factor (moderated by Björn Brembs and Pete Binfield) was started my interest in unique author identifiers for researchers.'
date: '2011-01-23T00:00:00Z'
lastmod: '2022-08-19T08:48:48Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Hannover Medical School
    ror: https://ror.org/00f2yqf98
tags:
- Meeting Report
doi: 10.53731/r294649-6f79289-8cw78
license: CC-BY-4.0
image: 5376544624_9914bebffa.jpeg
---

Having breakfast at the end of a conference is a good way to recap what was discussed and can help to generate new ideas. Two years ago at [ScienceOnline09](https://web.archive.org/web/20120628140912/http://scienceonline09.com/) a conversation with Cameron Neylon that followed up on the session [Reputation, authority and incentives. Or: How to get rid of the Impact Factor](https://web.archive.org/web/20120628140912/http://precedings.nature.com/documents/2801/version/1/html) (moderated by Björn Brembs and Pete Binfield) was started my interest in unique author identifiers for researchers. An [interview with Geoff Bilder](https://blog.front-matter.de/posts/nterview_with_geoffrey_bilder/) about author identifiers and the CrossRef Contributor ID project followed a month later – still one of my favorite blog posts. I have since become deeply involved with author identifiers and have joined the Board of the Open Researcher & Contributor ID ([ORCID](https://web.archive.org/web/20120628140912/http://www.orcid.org/)) initiative last September.

Wednesday to Friday I attended the [Beyond the PDF](https://web.archive.org/web/20120628140912/https://sites.google.com/site/beyondthepdf/) workshop in San Diego to discuss how we can do better in scholarly publishing. The limitations of the PDF format were just one topic, the main themes were annotation, data, provenance, new models, writing and reviewing and impact. This is my presentation:

We had two very productive breakout sessions about writing and reading tools, and we agreed that we should [build something that makes it much easier to describe and distribute our research data](https://web.archive.org/web/20120628140912/https://sites.google.com/site/beyondthepdf/home/program-draft/notes-from-the-breakout). Most people in the group took a very pragmatic approach and want to build simple tools appropriate for small research groups in the next few months. We thought that graduate students would be good early adopters, and we already have three principal investigators willing to test these tools in their labs.

<figure>
<img src="BTPDFdiagram-500x373.jpg" title="BTPDFdiagram" />
<figcaption><em><em>Our first prototype, as drawn by Peter Murray Rust</em></em></figcaption>
</figure>

Peter Sefton demonstrated his [Fascinator](https://web.archive.org/web/20120628140912/http://fascinator-demo.com/portal/default/search) tool that already has a lot of the required functionality. But it was the breakfast discussion before departing – again with Cameron Neylon, but this time also including Peter Murray Rust, Peter Sefton and Ana Nelson – that helped me to put all my thoughts into place.

> ePub should become the standard document format for authoring, distributing and reading scholarly content.

The [ePub format](https://web.archive.org/web/20120628140912/http://www.idpf.org/) uses a collection of files held together in a zip archive. Content is displayed using a combination of XHTML and CSS – not different from web pages – and the ePub can also contain other files. Journal publishers use XML internally, and it is therefore easy to distribute journal articles in ePub format – [some of them](https://web.archive.org/web/20120628140912/http://www.hindawi.com/epub.html) are already doing this routinely. ePub has several advantages over PDF, including:

- ePub can be used for all steps in the creation of a scholarly document, including data collection, authoring, annotating and peer review. There is no need for time-consuming and expensive format conversions. Currently most manuscripts are submitted in Microsoft Word or LateX formats, and then converted first to XML and then to HTML and PDF. Metadata such as author identifiers, digital object identifiers and semantic information can be added early on and don't get lost in a format conversion.
- ePub makes it easy to include supplementary material, e.g. video and other multimedia content, the datasets used in the publication (particularly the data used for tables and figures), all cited references in BibTeX format, etc.
- ePub is much better suited for reading on mobile devices, as the format allows reflowing of content. Most articles today are printed from the PDF and then read, but this behavior is [rapidly changing](https://web.archive.org/web/20120628140912/http://blogs.plos.org/mfenner/2010/01/10/how_do_you_read_papers_2010_will_be_different/).

ePub is relatively new, and not many applications for scientists already support this format. We want lab equipment that stores its data in ePub, lab notebooks that write all files from an experiment into an ePub file, reference managers that store and display papers in ePub format, authoring tools that import all these ePub files and thus make it much easier to write, annotate and submit a manuscript, and journal submission systems that take ePub files. I have [written a lot about WordPress](https://web.archive.org/web/20120628140912/http://blogs.plos.org/mfenner/2010/12/28/wordpress-for-reference-management/) recently and this is of course a platform that would play nicely with ePub. At least two WordPress plugins [support ePub](https://web.archive.org/web/20120628140912/http://wordpress.org/extend/plugins/tags/epub), and it should be possible to modify them to the requirements of the scholarly paper.

![](epub-500x199.jpg "epub")

Almost as important as the document format is the distribution mechanism of these ePub files. We need a system that makes it easy to collaborate on a document, and that includes version control. The simplest solution would of course be centralized and web-based, but I'm not sure that this is a realistic scenario. We talked a lot about [Dropbox](https://web.archive.org/web/20120628140912/http://www.dropbox.com/) during the meeting, but a solution using git (and [github](https://web.archive.org/web/20120628140912/https://github.com/)), Amazon [Simple Storage Service](https://web.archive.org/web/20120628140912/http://aws.amazon.com/s3/), [Windows Live SkyDrive](https://web.archive.org/web/20120628140912/http://explore.live.com/windows-live-skydrive) or the repository software ePrints or DSpace is also possible. As an ePub document can contain all required documents, the submission of a manuscript to a journal or institutional repository could become as simple as uploading a single file, and all the peer review (including reviewer comments and revisions) could be done with that file. Submissions of datasets to databases such as [Dryad](https://web.archive.org/web/20120628140912/http://datadryad.org/about) could of course also be done using ePub files. A versioned distribution system should also make it easier to automatically get information about corrections or retractions (e.g. using the [CrossMark](https://web.archive.org/web/20120628140912/http://www.crossref.org/crossmark.html) system that will launch in 2011) and to receive regular updates of article-level metrics, including new citations of the article or dataset.

Several of us attending the meeting will continue the discussion in the coming weeks, and I hope I can convince them of the advantages of ePub. It shouldn't take us more than a month or two to produce a nice ePub of the [sample PLoS Computational Biology article](https://web.archive.org/web/20120628140912/http://dx.doi.org/10.1371/journal.pcbi.1000976) provided for the Beyond the PDF workshop. The next ****Science Online London Conference**** will be September 2-3 at the British Library. This is a good opportunity to discuss the progress of this project, ideally including reports about new ePub tools for scientists, more journals using ePub for their articles, and practical feedback from the first users.
