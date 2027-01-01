---
title: Rogue Scholar references learn new tricks
description: This week the references included in currently 1,123 Rogue Scholar blog posts have become much more powerful, as they now include the full set of scholarly metadata. These metadata are displayed in the Rogue Scholar web pages and can be fetched via an open API.
date: '2024-04-10T00:00:00Z'
lastmod: '2025-08-16T08:50:08Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
- Metadata
keywords:
- Information Systems
doi: 10.53731/mgmcc-yvt53
rogueScholarId: zrb55-qf615
license: CC-BY-4.0
image: photo-1509791413599-93ba127a66b7.jpg
nocite: '@fennerMysteriesReferenceLists2016, @fennerPlanetaryDefenseHealthy2023a'
---

This week the references included in currently [1,123](https://api.crossref.org/members/31795/works?filter=has-references:true) Rogue Scholar blog posts have become much more powerful, as they now include the full set of scholarly metadata. These metadata are displayed in the Rogue Scholar web pages and can be fetched via an open API.

One of my favorite personal blog posts – about the 10th anniversary of PLOS ONE, reference lists, and the X-Files TV series written in 2016 – nicely demonstrates this new functionality. On the [Rogue Scholar landing page for this post](https://rogue-scholar.org/posts/10.53731/r79z0kh-97aq74v-ag5hb), the 15 references are displayed in a format very similar to Rogue Scholar listings, including abstract and authors. The reference links out to the article or other resource, in the case of Rogue Scholar blog posts the link goes to the Rogue Scholar page for that post.

![](Bildschirmfoto-2024-04-10-um-17.31.28.png)

This functionality is powered by a new database of all Rogue Scholar references in the Commonmeta [@fennerNewVersionCommonmetapy2024d] metadata format, hosted at [commonmeta.org](https://commonmeta.org) and available via the DOI or regular URL, e.g.

- <https://commonmeta.org/10.53731/r79z0kh-97aq74v-ag5hb/transform/application/json> for this post or,
- <https://commonmeta.org/aeon.co/videos/the-strange-journey-of-the-parthenon-marbles-to-the-british-museum/transform/application/json> for a video about the history of the Parthenon marbles from Athens (referenced [here](https://rogue-scholar.org/posts/10.53731/fearkb7-7wz03w9)).

The *transform/application/json* part of the link triggers content negotiation ([using the same link-based format as Crossref](https://citation.crosscite.org/docs.html)), in this case commonmeta JSON. Without that part the link forwards to the resource, e.g. <https://commonmeta.org/10.53731/r79z0kh-97aq74v-ag5hb> to the post on the Front Matter blog.

As Rogue Scholar references now include standard metadata, Rogue Scholar will be able to export them in other formats in the future, e.g. formatted for a particular citation style, or made available for bulk download [@fennerCommonmetapyNowSupports2024] to a reference manager.

All references are registered with Crossref and thus support the Initiative for Open Citations ([I4OC](https://i4oc.org/)). I hope that showing them on Rogue Scholar pages encourages science blog authors to include more references with their blog posts (currently [7%](https://www.crossref.org/members/prep/31795) of Rogue Scholar blog posts). Adding references to Rogue Scholar posts is easy, just add a *References* section with a list of DOI or URL links, the formatting or included metadata don't matter.
