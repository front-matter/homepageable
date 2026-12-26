---
title: Meet me at PIDFest in Leiden this week
description: This week I will be traveling to Leiden in the Netherlands (26.-29. October) to attend PIDFest 2026. I will present a poster on Commonmeta, the metadata standard for scholarly metadata that I have developed over the last three years.
date: '2026-10-26T08:00:00Z'
lastmod: '2026-10-26T07:59:59Z'
authors:
- name: Martin Fenner
  link: https://orcid.org/0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Commonmeta
- Metadata
subjects:
- Information Systems
doi: 10.53731/k0rjt-qgs07
license: CC-BY-4.0
image: Bildschirmfoto-2026-10-26-um-07.13.58.png
bibliography: bibliography/meet-me-at-pidfest-in-leiden-this-week.json
---

This week I will be traveling to Leiden in the Netherlands (26.-29. October) to attend [PIDFest 2026](https://www.pidfest.org/). I will present a poster on [Commonmeta](https://commonmeta.org), the metadata standard for scholarly metadata that I have worked on over the last nine years.

{{< callout type="info" emoji="💡" >}}
Commonmeta is a metadata standard for scholarly metadata that is:

- based on work on the bolognese library, used for metadata conversion in production at DataCite,
- implemented in Python, Rust and other languages,
- validated by a v1.0 JSON schema with conformance fixtures,
- handling scholarly metadata at scale via a SQLite backend,
- real world usage for Crossref DOI registration, citation tracking and content negotiation.
{{< /callout >}}

**Commonmeta** started out as [bolognese](https://doi.org/10.5438/N138-Z3MK) [@fenner2017], a Ruby library for the conversion of metadata in 2017. I had developed bolognese when I was the DataCite Technical Director, and the library became the foundation for DOI [content negotiation](https://citation.doi.org/docs.html) to return DOI metadata in [schema.org JSON-LD](https://schema.org) and other formats. And bolognese (in contrast to Crossref) enabled DataCite members to register DOI metadata in JSON rather than XML format.

In 2021 I left DataCite to work with the [InvenioRDM](https://doi.org/10.53731/r8c26t1-97aq74v-ag66m) [@fenner2021] repository platform, and in January 2023 [announced Rogue Scholar](https://doi.org/10.53731/cbvm43q-qdk3s1s) [@fenner2023a], an archive for scholarly blogs that in September 2024 [migrated to the InvenioRDM platform](https://doi.org/10.53731/sdazp-kzn55) [@fenner2024b]. InvenioRDM is open source software with a Python backend and React Frontend, and as metadata format conversion is central for both InvenioRDM and Rogue Scholar, I converted the bolognese Ruby gem to a Python library and [released commonmeta-py](https://doi.org/10.53731/cp7apdj-jk5f471) [@fenner2023b] in March 2023.

In contrast to bolognese commonmeta-py doesn't use DataCite JSON as the canonical metadata format, but uses the generic commonmeta format. This made metadata conversion more flexible as I no longer had to work around some of the limitations of the DataCite schema such as references. The commonmeta JSON schema has evolved a lot since 2023 and in September 2026 I finally released a stable version [1.0 version](https://doi.org/10.53731/kdqkf-nf052) [@fenner2026a].

In parallel I developed commonmeta libraries in other languages. First [commonmeta-ruby](https://doi.org/10.53731/fawv321-14359c4) [@fenner2023c] in March 2023, based on the original bolognese code, then a [commonmeta Go library](https://doi.org/10.53731/azg9q-3vn50) [@fenner2024a] in April 2024, which Rogue Scholar used for DOI registrations until September 2025, and finally [commonmeta-rs](https://crates.io/crates/commonmeta) written in Rust. Maintaining commonmeta in multiple languages is of course hard, so the focus is on the Python and Rust versions.

Rust has similar advantages to Go in that commonmeta can be installed as single binary and is faster than Python or Ruby (which is important when converting thousands or millions of metadata records). The big advantage of Rust over Go is that there is a mature [library to generate formatted citations](https://crates.io/crates/hayagriva) using the [Citation Style Language](https://citationstyles.org/). The other advantage is that it is much easier to integrate with Python, which I have started to do with [commonmeta-rs](https://pypi.org/project/commonmeta-rs/) for functionality described below. The commonmeta-schema has been released both as [Python package](https://pypi.org/project/commonmeta-schema/) and [Rust crate](https://crates.io/crates/commonmeta-schema) to keep the schema and conformance fixtures aligned.

[InvenioRDM v14 released in August](https://doi.org/10.63517/kshzw-ay335) [@viger2026] added Crossref DOI registration as a major new feature, and this is implemented via commonmeta-py integration used in Rogue Scholar since September 2025. Also in August 2026 the Rogue Scholar science blog archive integrated with a SQLite database of all Crossref, DataCite, ORCID and ROR metadata (300 million records) hosted on the same server via the commonmeta-rs Python bindings to enable ORCID and ROR metadata lookup for DOI registration and [citation tracking](https://doi.org/10.53731/1jbsg-kqm79) [@fenner2026b].

The commonmeta schema 1.0 version made one important change to previous versions: it is now a JSON schema for a list of entities that are either a work, person, organization or container (e.g. journal or repository): mixed collections. This allows commonmeta to describe and convert to various metadata formats, e.g. a publication with its references, and person profile with affiliations and works. This addresses one important use case that was so far only addressed by few scholarly metadata schemata ([schema.org](https://schema.org) is one of the few exceptions).

The commonmeta Rust version integrates a SQLite backend to store metadata at scale – the combined annual data files of Crossref, DataCite, ORCID ([released last week](https://doi.org/10.23640/07243.34697766) [@orcid2026]) and the latest ROR data, and converts all their metadata to commonmeta JSON. The [dragoman Rust crate](https://crates.io/crates/dragoman) first released in June provides a web server to serve these combined scholarly metadata, my instance is hosted at <https://commonmeta.org>.

![](Bildschirmfoto-2026-10-26-um-07.13.58-1.png)

This instance addresses the following important persistent identifier (PID) use cases:

1.  redirection (similar to what the DOI proxy at doi.org does) <https://commonmeta.org/10.1371/journal.pcbi.1000204>
2.  redirection of other persistent identifiers, e.g. PMID or ORCID <https://commonmeta.org/0000-0001-5934-7525>
3.  content negotation, e.g. metadata for this Crossref DOI in schema.org JSON-LD <https://commonmeta.org/10.1038/171737a0?format=schemaorg>
4.  doi registration, e.g. Crossref metadata as DataCite XML <https://commonmeta.org/10.1038/s41597-022-01710-x?format=datacite_xml>
5.  descriptive metadata, e.g. public information from this ORCID record [https://commonmeta.org/0000-0002-0068-716X?noredirect](https://commonmeta.org/0000-0002-8635-8390?noredirect)
6.  metadata at scale, e.g 173K datasets and other works for this ORCID record <https://commonmeta.org/0000-0002-8635-8390?noredirect>
7.  aggregated metadata, e.g. publications registered with Crossref and DataCite with authors from one university: <https://commonmeta.org/02n415q13?noredirect>
8.  citations of a DataCite DOI found in Crossref or DataCite metadata <https://commonmeta.org/10.25490/a97f-egyk?noredirect>

These and more examples can be shared in dragoman (e.g. at <https://commonmeta.org>) as bookmarks, exported as browser bookmark file, commonmeta JSON, or QR code (which I will use with my poster):

<figure>
<img src="bookmarks-qr.png" />
<figcaption><em>Commonmeta bookmarks used in my demo at PIDFest</em></figcaption>
</figure>

Commonmeta would not be possible if many things didn't happen, including [open scholarly infrastructures](https://doi.org/10.59350/b7mtv-gpn88) [@bilder2015] with open metadata [(including references](https://i4oc.org/)) share via annual data files, open source software developed by the scholarly community, including [InvenioRDM](https://inveniordm.docs.cern.ch/) and [Citation Style Language](https://citationstyles.org/), and many people I interacted with over the past more than 10 years.

Using openly available data files, SQLite and a single open source Rust binary also means that there can be more than a handful of services that enable this kind of metadata exploration. You only need a fast and large (2 TB) hard drive and a good network connection. And there is often more needed than the service provided at <https://commonmeta.org>, e.g.

- advanced search and filtering,
- analytical queries,
- disambiguation and matching, e.g. references.

But thanks to open scholarly infrastructure you can address these questions in different places with different approaches, e.g. using DuckDB instead of SQLite for analytical queries, and initiatives such as [COMET](https://doi.org/10.59350/z9n09-6aa44) [@kramer2026] for disambiguation and matching, and [Orion-DB](https://doi.org/10.59350/exzjg-tbn68) [@neylon2026] for analytical queries.

This becomes very important for two reasons: collecting scholarly metadata at scale using REST APIs is increasingly becoming painful and slow with AI agents massively overloading scholarly infrastructures. We need more resilient and distributed infrastructures to handle these challenges.

<figure>
<img src="dependency.png" />
<figcaption><strong>Dependency</strong> <a href="https://xkcd.com/2347/">https://xkcd.com/2347/</a></figcaption>
</figure>

Please reach out via [Slack](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA), [email](mailto:info@rogue-scholar.org), [Mastodon](https://wisskomm.social/@rogue_scholar), or [Bluesky](https://bsky.app/profile/rogue-scholar.bsky.social) if you have questions about commonmeta. Or speak to me in person if you attend PIDFest this week.
