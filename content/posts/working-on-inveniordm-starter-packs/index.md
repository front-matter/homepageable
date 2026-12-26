---
title: Working on InvenioRDM Starter Packs
description: 'InvenioRDM is an open source repository management platform developed by more than 25 organizations coordinated by CERN and originally developed for Zenodo. InvenioRDM Starter, first announced in June 2024, provides a simple option to get started with InvenioRDM: a prebuilt Docker image and a Docker compose file with reasonable defaults. First released with InvenioRDM v12, it has again been updated to work with InvenioRDM v14.'
date: '2026-11-26T16:08:00Z'
authors:
- name: Martin Fenner
  link: https://orcid.org/0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- InvenioRDM
subjects:
- Information Systems
doi: 10.53731/xsm86-jq449
license: CC-BY-4.0
image: Bildschirmfoto-2026-11-26-um-15.46.02.png
bibliography: bibliography/working-on-inveniordm-starter-packs.json
---

[InvenioRDM](https://inveniordm.docs.cern.ch/) is an open source repository management platform developed by more than 25 organizations coordinated by [CERN](https://home.cern/) and originally developed for [Zenodo](https://zenodo.org). InvenioRDM Starter, [first announced](https://doi.org/10.53731/jxecm-0me48) [@fenner2024] in June 2024, provides a simple option to get started with InvenioRDM: a prebuilt Docker image and a Docker compose file with reasonable defaults. First released with InvenioRDM v12, it has again been updated to work with [InvenioRDM v14](https://doi.org/10.63517/kshzw-ay335) [@viger2026].

InvenioRDM Starter Packs are the next major step for InvenioRDM Starter: they provide the data and configuration to fill a fresh InvenioRDM instance with data, making it easy to explore and test the repository platform with real data instead of dummy data generated for testing, or manually entering lots of data to get started.

The first two starter packs will be an archive of the Journal of Open Source Software (JOSS), and a university bibliography for Hannover Medical School (MHH).

## Journal of Open Source Software

The [Journal of Open Source Software](https://joss.theoj.org/) is a developer friendly, open access journal for research software packages. It has published about 3800 papers describing open source software so far, and comes with rich metadata including references, ORCID and ROR identifiers, and will full-text and software available under open licenses.

The **joss** InvenioRDM Starter Pack includes all these data and metadata and will make it easy to make them available as an InvenioRDM community at <https://demo.front-matter.de/communities/joss>:

![](Bildschirmfoto-2026-11-26-um-15.46.02-1.png)

Examples include the foundational article **Welcome to the Tidyverse** at <https://demo.front-matter.de/records/mdt8z-qqp07> by Hadley Wickham et al., cited more the 20K times:

![](Bildschirmfoto-2026-11-26-um-16.13.00.png)

All articles are enriched with the subject classification und funding metadata provided by OpenAlex:

![](Bildschirmfoto-2026-11-26-um-16.17.44.png)

## Hannover Medical School

Hannover Medical School is the first independent medical university in Germany and started in 1961. The institutional bibliography in the **mhh** starter pack consists of about 80K publications with Crossref or DataCite DOIs, enriched with affiliation metadata by OpenAlex and filtered by the Hannover Medical School [ROR](http://ror.org/00f2yqf98). The InvenioRDM community is available at <https://demo.front-matter.de/communities/mhh>:

![](Bildschirmfoto-2026-11-26-um-16.22.06.png)

Twenty-three percent of these publications have an open license, 66% are published in English, and 20% in German. The university exists since 1961, reflected in the publication year search facet:

![](Bildschirmfoto-2026-11-26-um-16.27.09.png)

Most publications are journal articles, but there are also 6,907 book chapters, 2,859 conference papers, and 656 preprints.

## Summary and next steps

InvenioRDM Starter packs it easy to jump right into exploring metadata and content with the InvenioRDM repository platform. To generate starter packs an instance of InvenioRDM v14 plus the [invenio-pidbox](https://pypi.org/project/invenio-pidbox/) module available via the Python Package Index PyPi are needed. **invenio-pidbox** installs the most recently available downloadable data files from Crossref, DataCite, ORCID, ROR and OpenAlex and then extracts the metadata needed for the starter pack, defined by a persistent identifier such as ISSN [2475-9066](https://portal.issn.org/resource/ISSN/2475-9066) for JOSS or <http://ror.org/00f2yqf98> for MHH. Once the Starter packs are refined, they will be distributed as sqlite file, making it easy to install them in InvenioRDM. Some additional work is needed to enrich the metadata, e.g. downloading PDF and code ZIP files for JOSS and adding them as file attachments to InvenioRDM. This process is also automated but the 70 GB of file attachments make them impractical for distribution via Starter Pack.

Expect five InvenioRDM starter packs ready for download in January besides the two starter packs mentioned above these will be:

- science blog archive with full-text PDFs identified by the blog (journal) DOI,
- funder and grants identified by the funder ROR and grant DOIs,
- data repository identified by the DataCite client id.

In the meantime you can explore the InvenioRDM Starter website at <https://demo.front-matter.de>, or suggest other starter packs or features via [Slack](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA), [email](mailto:info@rogue-scholar.org), [Mastodon](https://wisskomm.social/@rogue_scholar), or [Bluesky](https://bsky.app/profile/rogue-scholar.bsky.social).
