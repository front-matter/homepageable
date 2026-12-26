---
title: How to use Citation Typing Ontology (CiTO) in your blog posts
description: One of the annoyances with bibliographies as we use them for scholarly papers is that is usually unclear why a particular paper was cited. It is often possible for readers to gather this information by looking at the citation in the context of the surrounding text, but this is very difficult to automate.
date: '2011-02-14T00:00:00Z'
lastmod: '2022-08-17T12:55:11Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Hannover Medical School
    ror: https://ror.org/00f2yqf98
tags:
- Science Hack
doi: 10.53731/r294649-6f79289-8cw73
license: CC-BY-4.0
image: cito-500x433-1.jpeg
---

One of the annoyances with bibliographies as we use them for scholarly papers is that is usually unclear why a particular paper was cited. It is often possible for readers to gather this information by looking at the citation in the context of the surrounding text, but this is very difficult to automate. A highly cited paper might contain a method that everybody uses, might be a review, or it might contain information that everybody disagrees with. David Shotton has thought a lot about this problem and has come up with [CiTO](https://web.archive.org/web/20120611093455/http://dx.doi.org/10.1186/2041-1480-1-S1-S6), the Citation Typing Ontology:

> CiTO, the Citation Typing Ontology, is an ontology for describing the nature of reference citations in scientific research articles and other scholarly works, both to other such publications and also to Web information resources, and for publishing these descriptions on the Semantic Web.

Using CiTO obviously means extra work for the author, so for widespread use it is very important that CiTO is as easy to use as possible. The first step would be to reduce the number of possible relationships to a manageable number, e.g. not more than ten (CiTO defines more than 20 relationships). Following a dinner discussion at the [Beyond the PDF](https://web.archive.org/web/20120611093455/http://blogs.plos.org/mfenner/2010/11/06/beyond-the-pdf-it-is-time-for-a-workshop/) workshop, David Shotton kindly provided 10 popular CiTO relationships to Alex Wade from Microsoft Research and me. I made three little changes to the list: added "cites" as the default generic relationship, dropped "shares authors with", as this can be done better with [unique author identifiers](https://web.archive.org/web/20120611093455/http://blogs.plos.org/mfenner/2010/09/07/orcid-as-unique-author-identifier-what-is-it-good-for-and-should-we-worry-or-be-happy/), and added "disagrees with" to have at least one relationship that expresses disagreement.

In the next step I added these relationships to my [Link to Link](https://web.archive.org/web/20120611093455/http://blogs.plos.org/mfenner/2011/01/11/having-fun-with-citations-at-scienceonline2011/) WordPress plugin, and I released the updated version (1.1) today. Using CiTO is an option that can be turned off, but the plugin makes it very easy to use CiTO relationships when inserting references into a blog post.

The CiTO relationship is stored in the ****rel**** attribute of the link that is created – currently as free-form text, but this can be changed to the ****cito:DisagreesWith**** format. This information can easily be extracted by computers, or made available in the bibliography to readers. The Reference Manager CiteULike is [also supporting CiTO](https://web.archive.org/web/20120611093455/http://opencitations.wordpress.com/2010/10/21/use-of-cito-in-citeulike/), but we need many more CiTO tools for authors.
