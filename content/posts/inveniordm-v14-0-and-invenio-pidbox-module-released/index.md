---
title: InvenioRDM v14.0 and invenio-pidbox module released
description: Last Friday the next major version (v14.0.0) of the InvenioRDM repository software was released after many months of work involving lots of people (listed in the blog post). The changes and upgrade instructions are documented in detail the post on the Invenio blog. The most important change for the Rogue Scholar science blog archive, and the feature that I contributed, is the support added for Crossref DOI registration.
date: '2026-08-12T12:09:07Z'
authors:
- name: Martin Fenner
  link: https://orcid.org/0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- InvenioRDM
- Commonmeta
- Rogue Scholar
subjects:
- Information Systems
- Scientific Computing and Data Management
- Information Systems and Management
doi: 10.53731/fqvcp-0bw56
license: CC-BY-4.0
image: photo-1443304895043-ef30921332c5.jpg
bibliography: bibliography/inveniordm-v14-0-and-invenio-pidbox-module-released.json
nocite: '@researchorganizationregistry2026, @fenner2024'
---

Last Friday the next major version (v14.0.0) of the InvenioRDM repository software [was released](https://doi.org/10.63517/kshzw-ay335) [@viger2026] after many months of work involving lots of people (listed in the blog post). The changes and upgrade instructions are documented in detail the post on the Invenio blog. The most important change for the [<u>Rogue Scholar</u>](https://rogue-scholar.org) science blog archive, and the feature that I contributed, is the support added for Crossref DOI registration.

Rogue Scholar was running on v14.0.0 release candidate versions the past few months, so the upgrade to v14.0.0 was easy and happened on [<u>Friday.</u>](http://friday.as) As part of the upgrade I changed the self-hosted web analytics service from [<u>Plausible Analytics</u>](https://plausible.io/) to [<u>Hitkeep</u>](https://hitkeep.com/), mainly because its technology stack (Go, DuckDB) is a better fit for Rogue Scholar than Plausible’s (Elixir, Clickhouse, Postgres).

Please reach out to me if you need help with cloud hosting and/or commercial support, e.g. because you want to start an InvenioRDM repository with Crossref DOI registration for preprints, dissertations or other textual content.

This week I released [<u>invenio-pidbox</u>](https://pypi.org/project/invenio-pidbox/), an invenio module for InvenioRDM v14 that integrates a read-only sqlite database for content that is too large for InvenioRDM vocabularies (typically yaml or json format), in my case the [<u>ORCID Public Data File 2025</u>](https://doi.org/10.23640/07243.30375589) [@orcid2025] with 25 million records. The ORCID data in compressed XML format are converted into commonmeta JSON according to the new [<u>Commonmeta v1.0 schema</u>](https://doi.org/10.53731/kdqkf-nf052) [@fenner2026a], and integrated into InvenioRDM using [<u>commonmeta-py</u>](https://pypi.org/project/commonmeta-py/) and the commonmeta-py extra [<u>commonmeta-rs</u>](https://pypi.org/project/commonmeta-rs/) with Rust bindings and sqlite support. This allows both ORCID metadata lookup as well as ORCID queries from within InvenioRDM.

![](Bildschirmfoto-2026-08-12-um-12.21.40.png)

For example in the records submission form:

![](Bildschirmfoto-2026-08-12-um-11.42.53.png)

Or the Rogue Scholar author profile:

![](Bildschirmfoto-2026-08-12-um-11.45.14.png)

Or the search for an author by name:

![](Bildschirmfoto-2026-08-12-um-11.47.35.png)

As I [<u>said before</u>](https://doi.org/10.53731/ahkac-qfx88) [@fenner2026b], ORCID metadata are used not only for author profiles, but also to handle names with multiple given or family names, and author affiliations – which need the work publication date and affiliation start and end dates.

Affiliations are an important part of author information, and storing Research Organization Registry ([<u>ROR</u>](https://ror.org)) metadata also in sqlite makes for an easier integration. InvenioRDM already supports automatic updates of ROR organization vocabularies, but only uses limited information. Invenio-pidbox knows all relevant information from ROR metadata and can show institution profiles, together with all publications from authors affiliated with that organization:

![](Bildschirmfoto-2026-08-12-um-12.08.43.png)

And allows search of an organization by name:

![](Bildschirmfoto-2026-08-12-um-12.07.53.png)

Institution profiles show basically the same information as the ROR website, plus all publications (in the case of Rogue Scholar blog posts).

The ROR API allows up to 2000 requests within a 5 min period, which is more than enough for most use cases. If you need to make more requests or want to ensure faster response times, [ROR suggests](https://ror.readme.io/docs/rest-api) to run the ROR API locally. With exactly the same data you can also run the ROR API via sqlite and the invenio-pidbox integration, and the same goes for the ORCID API (but requires more work as more data are frequently updated).

Putting all this into an invenio module instead of custom code in Rogue Scholar makes the functionality described above available to all InvenioRDM v14 instances, and I have for example installed the module with InvenioRDM Starter ([<u>demo website</u>](https://demo.front-matter.de), [<u>documentation</u>](https://starter.front-matter.de)). InvenioRDM Starter facilitates deployment and configuration of InvenioRDM, allowing you to run InvenioRDM on your local computer within 15 min. This is achieved by providing

- a prebuilt Invenio-App-RDM Docker image.
- a Docker Compose configuration file with sensible defaults and searchable documentation.

Invenio-pidbox is used in production in Rogue Scholar but still early in development, in particular needs better documentation for configuring sqlite and importing annual data files. All ORCID and ROR records are a combined 90 GB, as I store the original metadata as well as the metadata converted into commonmeta format.

Please reach out via [Slack](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA), [email](mailto:info@rogue-scholar.org), [Mastodon](https://wisskomm.social/@rogue_scholar), or [Bluesky](https://bsky.app/profile/rogue-scholar.bsky.social) if you have any questions or comments.

{{< callout type="info" >}}
Rogue Scholar is a scholarly infrastructure that is free for all authors and readers. You can support Rogue Scholar with a one-time or recurring <a href="https://ko-fi.com/rogue_scholar" rel="noreferrer">donation</a> or by becoming a sponsor.
{{< /callout >}}
