---
title: Beyond the PDF – it is time for a workshop
description: PDF has become the standard way we consume scientific papers, but in fact is not a good format for this purpose at all.
date: '2010-10-06T00:00:00Z'
lastmod: '2022-08-19T07:52:45Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Hannover Medical School
    ror: https://ror.org/00f2yqf98
tags:
- Meeting Report
doi: 10.53731/r294649-6f79289-8cw7z
license: CC-BY-4.0
image: 3367901850_5b137da197.jpeg
---

PDF has become the standard way we consume scientific papers, but in fact is not a good format for this purpose at all. Or as [Martin Robbins](https://web.archive.org/web/20101124185433/http://www.mjrobbins.net/) [said at the recent Science Online London conference](https://web.archive.org/web/20101124185433/http://blogs.nature.com/franknorman/2010/09/10/my-science-online-london-2010-impressions): PDF is an insult to science. The problem was nicely illustrated by [Duncan Hull](https://web.archive.org/web/20101124185433/http://wwmm.ch.cam.ac.uk/blogs/murrayrust/), using a quote from [Peter Murray-Rust](https://web.archive.org/web/20101124185433/http://wwmm.ch.cam.ac.uk/blogs/murrayrust/) from a [May 2008](https://web.archive.org/web/20101124185433/http://wwmm.ch.cam.ac.uk/blogs/murrayrust/?p=1069) article:

There are of course ways journal publishers can add metadata to PDF files, e.g. using [XMP](https://web.archive.org/web/20101124185433/http://blogs.plos.org/mfenner/2008/12/22/just_doi_it/) markup. But that is only a workaround – what we really want is journal papers in a format that is all about document structure and not about looking good in print. XML is obviously that format with the [NLM-DTD](https://web.archive.org/web/20101124185433/http://www.inera.com/nlmresources.shtml) as the de facto standard for scholarly publications. Many journal publishers use that format internally, as does [PubMed Central](https://web.archive.org/web/20101124185433/http://www.ncbi.nlm.nih.gov/pmc/) for displaying full-text papers, as well as archiving projects such as [Portico](https://web.archive.org/web/20101124185433/http://www.portico.org/digital-preservation/).

But there are two problems with how NLM-DTD is used now. The first problem is that most scientific papers still are ultimately read as printouts of PDF files, even though most journals now are online only. I wrote in January that this reading behavior is starting to change ([How do you read papers? 2010 will be different](https://blog.front-matter.de/posts/how_do_you_read_papers_2010_will_be_different/)), and new article formats – such as the [Article of the Future](https://web.archive.org/web/20101124185433/http://blogs.plos.org/mfenner/2009/07/26/how_does_the_article_of_the_future_look_like/) by Cell Press – and the success of the iPad are two major reasons for that.

The second problem is that there are no good NLM-DTD tools for authors. [Lemon8-XML](https://blog.front-matter.de/posts/lemon8_xml_interview_with_mj_suhonos/) and the [Microsoft Word Article Authoring Add-In](https://blog.front-matter.de/posts/interview_with_pablo_fernicola/) are two examples that I have written about before. Publishers spend a significant amount of time and money (and using tools such as [eXtyles](https://blog.front-matter.de/posts/extyles_interview_with_elizabeth_blake_and_bruce_rosenblum/)) to convert submitted manuscripts from Microsoft Word, Open Office, or LaTeX formats into NLM-DTD. I wrote about my [paper writing dream machine](https://blog.front-matter.de/posts/my_paper_writing_dream_machine_1_0/) that would use the NLM-DTD more than two years ago. I still believe that the ideal authoring tool should be web-based, but in 2010 this should be done in HTML5 and not Adobe Flash or Microsoft Silverlight.

The two problems are obviously related. When more people are reading papers in other formats than PDF and see the advantages, it changes the idea of a scientific paper that most people have from a static document do a document that is enriched with primary research data, visualizations that use 3D and video, links to related resources, the possibility to comment, and has more than one document version. In other words, what HTML and the WWW [were invented for](https://web.archive.org/web/20101124185433/http://www.w3.org/History/19921103-hypertext/hypertext/WWW/TheProject.html) by Tim Berners-Lee when working at CERN. At this point the incentives to create better authoring tools will be much greater, and the second problem should solve itself. And HTML and related technologies have now evolved to the point where they allow the building of some very attractive authoring tools.

[Phil Bourne](https://web.archive.org/web/20101124185433/http://www.sdsc.edu/~bourne/) has written and talked a lot about this problem, including a recent editorial in PLoS Computational Biology ([What do I want from the publisher of the future?](https://web.archive.org/web/20101124185433/http://dx.doi.org/10.1371/journal.pcbi.1000787)) and a related [SciVee video](https://web.archive.org/web/20101124185433/http://www.scivee.tv/node/18299). He has also been working very hard to organize the ****Beyond the PDF**** workshop, to be held in San Diego January 19-21. The workshop [website](https://web.archive.org/web/20101124185433/https://sites.google.com/site/beyondthepdf/) went live last week and is a very good source of information. The goal of the workshop is to identify a set of requirements and to start developing open source code that accelerates moving beyond PDF for scientific papers.

I will of course do everything possible to attend this workshop, but haven't yet secured funding for the trip. What I hope to contribute to the ****Beyond the PDF**** project is a more intelligent use of citations (the following was also posted to the Beyond the PDF [discussion group](https://web.archive.org/web/20101124185433/http://groups.google.com/group/beyond-the-pdf)):

## Unique Author Identifiers

Unique author identifiers such as [ORCID](https://www.orcid.org/) not only are a big help in knowledge discovery (finding other interesting papers, datasets, etc. by the same person), but they can also help to better define the contributions of a researcher to a particular paper. This could mean a general description of the contribution (had idea for project, collected data, helped write manuscript, etc.), or could also describe a very specific contribution (researcher X did experiment Y).

## Citation styles

We already have far too many citation styles, but the styles we use\
have several important shortcomings. I suggest the following changes:

- Use the [DOI](https://www.doi.org/) instead of volume and page numbers whenever possible
- Use ****ORCID**** to link to the authors of the citations
- Use the Citation Typing Ontology ([CiTO](https://web.archive.org/web/20101124185433/http://www.crossref.org/CrossTech/2009/03/citation_typing_ontology.html)) to describe the meaning of the citation
- Use a note field to explain why the citation was used

Any authoring tool should obviously use the Citation Style Language ([CSL](https://web.archive.org/web/20101124185433/http://blogs.plos.org/mfenner/2010/09/24/citation-style-language-an-interview-with-rintze-zelle-and-ian-mulvany/)) to format citations. And the citations should be provided with a [CC Zero](https://creativecommons.org/publicdomain/zero/1.0/) or similar license to allow reuse.

## Cited by

At least as important as the citations by a particular paper are the incoming citations, the works that cite a paper. We need much better mechanisms to automate these "trackbacks", and this should go beyond other papers and also include datasets, blog posts, etc. The incoming citations are of course very helpful for discovery, and the basis for [alternative metrics](https://altmetrics.org/manifesto/).
