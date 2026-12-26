---
title: Rogue Scholar links records via ORCID and DOI
description: The Rogue Scholar science blog archive has supported ORCID and DOI identifiers for linking to authors and blog posts since its launch. Starting this week, these two identifiers can also be used to navigate within the Rogue Scholar archive.
date: '2025-08-18T00:00:00Z'
lastmod: '2025-08-18T09:00:15Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
- Metadata
doi: 10.53731/yjq4w-5yr32
license: CC-BY-4.0
image: photo-1694596747902-626600534e80.jpg
nocite: '@fennerRogueScholarCitation2025'
---

The [Rogue Scholar](https://rogue-scholar.org) science blog archive has supported ORCID and DOI identifiers for linking to authors and blog posts since its launch. Starting this week, these two identifiers can also be used to navigate within the Rogue Scholar archive.

<figure>
<img src="Bildschirmfoto-2025-08-17-um-10.12.21.png" />
<figcaption><a href="https://docs.rogue-scholar.org/dashboard.html">Rogue Scholar Dashboard</a></figcaption>
</figure>

## ORCID

> ORCID, which stands for [**Open Researcher and Contributor ID**](https://support.orcid.org/hc/en-us/articles/360006973993-What-is-ORCID-), is a free, unique, persistent identifier (PID) for individuals to use as they engage in research, scholarship, and innovation activities.\
> [ORCID for Researchers](https://info.orcid.org/researchers/)

One third ([32.71%](https://rogue-scholar.org/search?q=&f=author_identifiers%3Aorcid&l=list&p=1&s=10&sort=newest)) of science blog posts in Rogue Scholar are linked to the ORCID of at least one of their authors. Searching Rogue Scholar by ORCID returns a list of all blog posts authored by that person, e.g. [using my ORCID](https://rogue-scholar.org/search?q=orcid%3A0000-0003-1419-2405&l=list&p=1&s=10&sort=newest):

![](Bildschirmfoto-2025-08-17-um-10.19.12.png)

Starting this week, clicking on an author name with an ORCID icon in Rogue Scholar will return all records (co-)authored by that author:

![](Bildschirmfoto-2025-08-17-um-10.29.41.png)

This feature works in both search results and single record views. For authors without an ORCID (e.g. organizational authors), Rogue Scholar continues to return a search result by name, which is the built-in behavior of the InvenioRDM repository platform. Clicking on the ORCID icon continues to link to the ORCID profile page for that author.

## DOI

All blog posts in Rogue Scholar have a Digital Object Identifier ([DOI](https://www.doi.org/)) assigned to them to uniquely identify the blog post and include relevant metadata. These metadata can optionally include references (currently [5.04%](https://rogue-scholar.org/search?q=&f=references%3Adoi&f=references%3Aurl&f=references%3A&l=list&p=1&s=10&sort=newest) of Rogue Scholar posts) that again can use DOIs. Citations of Rogue Scholar posts (currently 1387 citations of [763](https://rogue-scholar.org/search?q=&f=citations%3Adoi&l=list&p=1&s=10&sort=newest) blog posts) using their DOI are also shown in the Rogue Scholar record.

Starting this week, clicking on the title of a DOI reference or citation in the Rogue Scholar record returns all records using that DOI as identifier, reference, or citation, with the Rogue Scholar record on top of the list.

<figure>
<img src="Bildschirmfoto-2025-08-17-um-10.47.20.png" />
<figcaption>References and citations in a <a href="https://rogue-scholar.org/records/4yd2n-c8v08">Rogue Scholar record</a></figcaption>
</figure>

Clicking on the title of the citation returns a search result with the cited Rogue Scholar post and also the citing post. Clicking on the DOI link continues to link to the scholarly work with that DOI.

<figure>
<img src="Bildschirmfoto-2025-08-17-um-10.50.56-1.png" />
<figcaption><a href="https://rogue-scholar.org/search?q=doi%3A10.59350%2Frzepa.28639%5E5%20references%3A10.59350%2Frzepa.28639%20citations%3A10.59350%2Frzepa.28639&amp;l=list&amp;p=1&amp;s=10&amp;sort=bestmatch">Searching for a citation</a></figcaption>
</figure>

This also works in the case of references or citations that are not Rogue Scholar posts (most of them):

<figure>
<img src="Bildschirmfoto-2025-08-17-um-11.03.58.png" />
<figcaption>References in another <a href="https://rogue-scholar.org/records/x584a-ev872">Rogue Scholar record</a></figcaption>
</figure>

Clicking on the title of reference \#6 returns a search result with all Rogue Scholar records referencing or citing that DOI:

<figure>
<img src="Bildschirmfoto-2025-08-17-um-11.08.55-1.png" />
<figcaption><a href="https://rogue-scholar.org/search?q=doi%3A10.1007%2Fs11192-021-04097-5%5E5%20references%3A10.1007%2Fs11192-021-04097-5%20citations%3A10.1007%2Fs11192-021-04097-5&amp;l=list&amp;p=1&amp;s=10&amp;sort=bestmatch">Searching for a reference</a></figcaption>
</figure>

The first search result is the record where I clicked the link. The second search result is another Rogue Scholar blog post referencing the same *Scientometrics* paper.

Implementing DOI linking within Rogue Scholar poses an interesting user interface challenge. I decided to always return search results instead of directly linking to the Rogue Scholar record. By including references and citations in the search results, Rogue Scholar will always return at least one result, but may show more Rogue Scholar records referencing the same blog post or other scholarly work.

This additional functionality around Rogue Scholar references hopefully encourages more Rogue Scholar bloggers to include formal references with their posts. My goal for 2026 is to have 10% Rogue Scholar posts include references (currently [5.04%](https://rogue-scholar.org/search?q=&f=references%3Adoi&f=references%3Aurl&f=references%3A&l=list&p=1&s=10&sort=newest)). Including formal references in blog posts is [straightforward](https://docs.rogue-scholar.org/references.html), but so far has not been a best practice. Some Rogue Scholar blogs already have high percentages of posts with references, including *Research Group Information Management @ Humboldt-Universität zu Berlin* (40 posts, [75%](https://rogue-scholar.org/communities/infomgnt/records?q=&f=references%3Adoi&l=list&p=1&s=10&sort=newest)), *Henry Rzepa's Blog* (518 posts, [61%](https://rogue-scholar.org/communities/rzepa/records?q=&f=references%3Adoi&l=list&p=1&s=10&sort=newest)), or *chem-bla-ics* (499 posts, [39%](https://rogue-scholar.org/communities/chem_bla_ics/records?q=&l=list&p=1&s=10&sort=newest)), and this blog (590 posts, [33%](https://rogue-scholar.org/communities/front_matter/records?q=&f=references%3Adoi&l=list&p=1&s=10&sort=newest)).

Please use [Slack](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA), [email](mailto:info@rogue-scholar.org), [Mastodon](https://wisskomm.social/@rogue_scholar), or [Bluesky](https://bsky.app/profile/rogue-scholar.bsky.social) if you have any questions or comments regarding Rogue Scholar ORCID or DOI linking.

## References

Fenner, M. (2025, August 4). Rogue Scholar citation tracking launches to production. *Front Matter*. <https://doi.org/10.53731/zyg15-qv911>
