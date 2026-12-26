---
title: Open Citation Data reach critical Milestone
description: Last Friday the OpenCitations blog published a guest post by Alberto Martín-Martín that describes the coverage by COCI and other open citation data compared to subscription citation indexes. This is an important blog post, as it changes how we think about citations and open metrics.
date: '2021-11-04T00:00:00Z'
lastmod: '2025-01-23T17:52:25Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Feature
doi: 10.53731/rc3j5sn-tzg61kj-7ztra
license: CC-BY-4.0
image: Bildschirmfoto-2021-11-04-um-09.15.49.png
---

Last Friday the OpenCitations blog [published a guest post](https://opencitations.wordpress.com/2021/10/27/coverage-of-open-citation-data-approaches-parity-with-web-of-science-and-scopus/) by [Alberto Martín-Martín](mailto:albertomartin@ugr.es) that describes the coverage by [COCI](https://opencitations.net/index/coci) and other open citation data compared to subscription citation indexes. This is an important blog post, as it changes how we think about citations and open metrics.

[**COCI**](https://opencitations.net/index/coci) is the OpenCitations Index of Crossref open DOI-to-DOI citations, based on the open references made available by Crossref in the context of the Initiative for Open Citations ([I4OC](https://i4oc.org/)). As of October 2021, 88% of the 56.9 million articles with references deposited with Crossref have open references.

<figure>
<img src="Bildschirmfoto-2021-11-04-um-09.08.20.png" />
<figcaption>via https://i4oc.org/#faqs</figcaption>
</figure>

I4OC, together with Crossref members, Crossref, and OpenCitations has come a long way since it started in 2017, and I am proud that I played a small role in getting I4OC started. Please keep in mind that not all Crossref members submit references for their DOIs. Crossref has issued 128 million DOIs for scholarly content to date, including 91 million DOIs for journal articles. Also, Crossref is including these open references in its [REST API](https://www.crossref.org/documentation/retrieve-metadata/rest-api/), but is currently not making the processed references (aggregating them by cited DOI) openly available. The Crossref REST API provides the citation count as `referenced-by-count`, to see the actual references you need to either be a Crossref member participating in the [Crossref cited-by service](https://www.crossref.org/services/cited-by/), or use COCI and other open citation indexes.

With the number of open references closing in on 90%, this is now a good time to take a closer look at the coverage of these open citation data compared to other available citation indexes and compare the results to the situation in 2019. And this is exactly what Alberto Martín-Martín and colleagues have done. Their 2019 analysis was published in 2020 (Martín-Martín et al. 2020 [@martin-martinGoogleScholarMicrosoft2021]) and looked at 2,515 highly-cited English-language documents published in 2006 from 252 subject categories, and the citations to these publications found in the following services:

- [Google Scholar](https://scholar.google.com/)
- [Microsoft Academic](https://academic.microsoft.com/)
- [Scopus](https://www.scopus.com/)
- [Dimensions](https://www.digital-science.com/product/dimensions/)
- [Web of Science Core Collection (WoS)](https://clarivate.libguides.com/webofscienceplatform/woscc)
- [COCI](https://opencitations.net/index/coci)

In the 2020 publication, Google Scholar found the most citations with 88%, and COCI found the least citations with 28% (and Microsoft Academic 60%, Scopus 57%, Dimensions 54%, and WoS 52%). The new analysis done for COCI with August 2021 Crossref data for the same 2,515 papers published in 2006, and for citing papers published until 2019 shows a significant difference, with COCI now covering 50% of citations, or 53% when combined with the NIH Open Citation Collection [@hutchinsNIHOpenCitation2019], another index of open citations.

<figure>
<img src="albertos-coci-post-final-fig-1.png" />
<figcaption><em>Percentage of citations found by each database, relative to all citations (first row), and relative to the number of citations found by the other databases (subsequent rows). From the</em> <a href="https://opencitations.wordpress.com/2021/10/27/coverage-of-open-citation-data-approaches-parity-with-web-of-science-and-scopus/"><em>OpenCitations blog</em></a><em>.</em></figcaption>
</figure>

These findings change everything, as coverage by open citation indexes is now comparable to the commercial services Web of Science, Scopus and Dimensions. Microsoft announced in May that Microsoft Academic will [retire at the end of 2021](https://www.microsoft.com/en-us/research/project/academic/articles/microsoft-academic-to-expand-horizons-with-community-driven-approach/). And Google Scholar plays a special role, as it has the best coverage, but no API access (free or paid), making it basically impossible to build services on top of Google Scholar. A rather unusual decision by Google (compare to e.g. Google Maps) that can only be explained by existing license agreements with publishers.

The analysis was done using 2,515 papers published in 2006, and there are small differences between service providers depending on the subject area. As this was an analysis based on Crossref DOIs, the analysis misses citing publications not registered with Crossref, or not making their references available to Crossref. And the analysis focused on coverage, not looking at other aspects of the services provided. More work needs to happen in the coming years on these topics.

But the main conclusion is very clear: open citation indexes are comparable in terms of coverage to subscription citation services, and the decision to use a subscription service should be based on convenience rather than coverage. I can't emphasize enough the importance of this critical milestone, and I congratulate Alberto Martín-Martín and his team on doing this work.

I would not be surprised to see comments and publications in the coming weeks and months arguing with these findings. This reminds me of a discussion we had about 15 years ago comparing the reliability of Wikipedia compared to the Encyclopedia Britannica, started by a study published in *Nature* (Giles 2015, Internet encyclopaedias go head to head [@gilesInternetEncyclopaediasGo2005]). I fully expect the final outcome here to be similar.

## References

1.  Shotton D. Coverage of open citation data approaches parity with Web of Science and Scopus. OpenCitations blog. Published October 27, 2021. Accessed July 2, 2023. <https://opencitations.wordpress.com/2021/10/27/coverage-of-open-citation-data-approaches-parity-with-web-of-science-and-scopus/>
2.  Martín-Martín A, Thelwall M, Orduna-Malea E, Delgado López-Cózar E. Google Scholar, Microsoft Academic, Scopus, Dimensions, Web of Science, and OpenCitations' COCI: a multidisciplinary comparison of coverage via citations. *Scientometrics*. 2021;126(1):871-906. doi:10.1007/s11192-020-03690-4 [@martin-martinGoogleScholarMicrosoft2021]
3.  Giles J. Internet encyclopaedias go head to head. *Nature*. 2005;438(7070):900-901. doi:10.1038/438900a [@gilesInternetEncyclopaediasGo2005]
