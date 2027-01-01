---
title: Commonmeta understands OpenAlex
description: Last week I released updated Python, and Go versions of the commonmeta library that can now read metadata from OpenAlex. OpenAlex is an open index of over 250 million scholarly works from 250k sources.
date: '2025-05-19T00:00:00Z'
lastmod: '2025-05-20T14:44:51Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Open Infrastructure
- Metadata
- Commonmeta
keywords:
- Information Systems
doi: 10.53731/sq5vs-mvv29
rogueScholarId: fzgg6-ata09
license: CC-BY-4.0
image: photo-1521920592574-49e0b121c964.jpg
---

Last week I released updated Python [@Commonmetapy2025], and Go [@martinfennerFrontmatterCommonmetaV02502025] versions of the [commonmeta](https://docs.commonmeta.org/) library that can now read metadata from [OpenAlex](https://openalex.org/). OpenAlex is an open index of over 250 million scholarly works from 250k sources. OpenAlex uses its own identifier for works, people, organizations, sources, and concepts, but also understands common identifiers for works (e.g. DOI or PMID), people (e.g. ORCID), or organizations, including funders (e.g. ROR). Commonmeta can now fetch metadata from the OpenAlex API and convert them into the commonmeta or any other supported format.

An example command-line call would look like this:

    commonmeta convert https://pubmed.ncbi.nlm.nih.gov/17160063 --from openalex

Or you could fetch a random sample of 100 preprints:

    commonmeta list --sample --type preprint -n 100 --from openalex

OpenAlex is an impressive service for the scholarly community, launched three years ago when the Microsoft Academic Graph database stopped being updated. I particularly like the following features:

- coverage of a large number of text publications, including content registered via Crossref and DataCite,
- links to legal copies of full-text versions of publications,
- enrichment of metadata with persistent identifiers, e.g. affiliation information,
- rich automated subject area classification into [4500 topics](https://docs.openalex.org/api-entities/topics).

When working on integrating OpenAlex into commonmeta, I noticed some areas where the service (still only three years old) could be improved upon:

- personal names are not treated as a combination of given and family names. This can cause problems in cases of unusual names and formatted citations, which typically split personal names into given and family names,
- Metadata enrichment should not be done with personal names, as this is very difficult and may have privacy implications. My OpenAlex [profile](https://openalex.org/authors/a5069389160) – which covers publications over 30 years in different research areas (mainly basic and clinical cancer research and scholarly infrastructure) – contains most of my publications but also publications not written by me, including several papers published before I finished high school in 1983,
- license information uses a simple schema that aligns with Creative Commons licenses, but for example doesn't consider different versions (e.g. [CC-BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.en) vs. [CC-BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en)). Commonmeta supports the [SPDX license list](https://spdx.org/licenses/) that includes all Creative Commons license versions but also many software licenses.

The initial OpenAlex support in commonmeta is the result of a wonderful pull request for the Python version. I mainly added test coverage and added the same functionality to the Go version. Please provide feedback via [email](mailto:info@front-matter.io), [Slack](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA), or [GitHub](https://github.com/front-matter) if you discover bugs or missing functionality of the OpenAlex support in commonmeta.
