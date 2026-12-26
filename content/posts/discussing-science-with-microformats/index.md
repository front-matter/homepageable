---
title: Discussing science with microformats
description: The best and quickest discussions of a scientific paper now sometimes happen in science blogs rather than in the peer-reviewed literature. Whereas we have a number of scholarly databases that track citations between papers, we don’t have the same tools for science blogs.
date: '2011-03-15T00:00:00Z'
lastmod: '2026-06-14T07:44:11Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Hannover Medical School
    ror: https://ror.org/00f2yqf98
tags:
- Feature
doi: 10.53731/r294649-6f79289-8cw70
license: CC-BY-4.0
---

The best and quickest discussions of a scientific paper now sometimes happen in science blogs rather than in the peer-reviewed literature. Whereas we have a number of scholarly databases that track citations between papers, we don’t have the same tools for science blogs. Following all science blogs manually has simply become impossible (unless your first name is [Bora](https://web.archive.org/web/20120525235200/http://coturnix.org/)). This makes it difficult to find all blog posts about a particular paper - either for proper discussion [@fennerSupplementaryInformationShould2010a] of an article or for doing automated article-level metrics [@fennerPLoSOneInterview2009].

## Aggregation

Aggregation can help solve this problem. [ResearchBlogging](https://web.archive.org/web/20120525235200/http://www.researchblogging.org/) aggregates blog posts about peer-reviewed research. [ScienceSeeker](https://web.archive.org/web/20120525235200/http://scienceseeker.org/) aggregates all science blog posts (currently aggregating over 400 blogs) and was [announced](https://web.archive.org/web/20120525235200/http://scienceblogging.org/2011/01/15/introducing-scienceseeker/) in February. [Nature Blogs](https://web.archive.org/web/20120525235200/http://blogs.nature.com/) also aggregates science blogs but doesn’t seem to be up-to-date.

## Microformats

Microformats are an alternative – but of course complimentary – strategy. Microformats are small snippets of HTML that represent commonly published things. A good example is [Rel-License](https://web.archive.org/web/20120525235200/http://microformats.org/wiki/rel-license), a microformat indicating licensed content:

    <a href="http://creativecommons.org/licenses/by/2.0/">cc by 2.0</a>

In February Google [launched](https://web.archive.org/web/20120525235200/http://microformats.org/2011/02/24/google-launches-microformat-powered-recipe-search) a new Recipe view feature based on the [hRecipe](https://web.archive.org/web/20120525235200/http://microformats.org/wiki/hrecipe) microformat, demonstrating how microformats can help discover content. There is currently no [standard microformat for scholarly citations](https://web.archive.org/web/20120525235200/http://blogs.ch.cam.ac.uk/pmr/2011/03/14/scholarly-html-%E2%80%93-major-progress/). The simplest format would again use the **rel** tag – together with the Citation Typing Ontology ([CiTO](https://web.archive.org/web/20120525235200/http://blogs.plos.org/mfenner/2011/02/14/how-to-use-citation-typing-ontology-cito-in-your-blog-posts/)):

    <a href="http://dx.doi.org/10.1126/science.1197258">this paper</a>

There are more than 20 [@shottonCiTOCitationTyping2010a] CiTO tags for describing what we think about a particular paper or science blog post – many science bloggers would probably have used *cito:critiques* for the above paper. I suggest *cito:discusses* as the standard CiTO relationship for most papers and blog posts. You can add this tag manually, or use a tool such as the [Link to Link](https://web.archive.org/web/20120525235200/http://wordpress.org/extend/plugins/link-to-link/) WordPress plugin (I added *cito:discusses* to version 1.1.2).

## References

1.  Fenner M. Supplementary Information: should I stay or should I go? Published online August 27, 2010. doi:10.53731/r294649-6f79289-8cw59 [@fennerSupplementaryInformationShould2010a]
2.  Fenner M. PLoS One: Interview with Peter Binfield. Published online August 15, 2009. doi:10.53731/r294649-6f79289-8cw36 [@fennerPLoSOneInterview2009]
3.  Shotton D. CiTO, the Citation Typing Ontology. *J Biomed Sem*. 2010;1(Suppl 1):S6. doi:10.1186/2041-1480-1-S1-S6 [@shottonCiTOCitationTyping2010a]
