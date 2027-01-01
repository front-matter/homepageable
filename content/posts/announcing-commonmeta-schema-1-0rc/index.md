---
title: Announcing the commonmeta schema 1.0 release candidate
description: Commonmeta is a set of libraries to convert scholarly metadata into different formats via an intermediary format defined by JSON Schema. The schema is now available as a v1.0 version release candidate, with v1.0 planned to be released in September.
date: '2026-07-15T08:43:38Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Metadata
- Commonmeta
keywords:
- Information Systems
- Library Science and Information Systems
doi: 10.53731/kdqkf-nf052
rogueScholarId: fktsh-g4g95
license: CC-BY-4.0
image: three-legs.png
---

[Commonmeta](https://commonmeta.org) is a set of libraries to convert scholarly metadata into different formats via an intermediary format defined by [JSON Schema](https://json-schema.org/). The schema is now available as a v1.0 version release candidate, with v1.0 planned to be released in September.

The feature image of this post is from a presentation by [Geoffrey Bilder](https://gbilder.com/) from the early work on the Research Organization Registry ([ROR](https://ror.org/)) where we were both involved. The organizational identifier gap has since been addressed, making another important gap visible: the metadata to describe scholarly content, contributors and organizations with persistent identifies (via Crossref, DataCite, ORCID, ROR) and the ways to obtain them via APIs or downloadable annual data files, are fragmented and complicated. Commonmeta tries to address one important aspect of this gap, making these metadata easier to interoperate, e.g. when combining metadata about dissertations or preprints registered with Crossref or DataCite, or finding out more details (e.g. license or language) about the works found in an ORCID profile.

Work on commonmeta started with the bolognese [@fennerBologneseRubyLibrary2017d] Ruby library that I wrote in 2017 as DataCite Technical Director to support DOI content negotiation and later also DOI registration. In 2023 I announced commonmeta [@fennerAnnouncingCommonmeta2023] as I had refactored bolognese to be [more generic](https://github.com/front-matter/commonmeta-ruby) and rewritten in Python. When I launched the [Rogue Scholar](https://rogue-scholar.org) science blog archive in 2023, I added Crossref DOI registration functionality to commonmeta. And in the last nine months I worked on integrating Crossref DOI registration into the [InvenioRDM](https://inveniordm.docs.cern.ch/) repository platform, version 14.0 will launch in a few weeks and has Crossref DOI registration built in.

Crossref DOI registration requires submitting XML and XML validation, features supported in commonmeta, included the latest Crossref 5.5 schema announces last week [@feeneySchema55Now2026]. But commonmeta itself is described in JSON and defined via JSON Schema. JSON is not only the most common serialization format for scholarly metadata (compared to XML, JSON-LD, or older formats such as bibtex or ris), but is also much easier (and faster) to work with, including the important checks for validity and consistency. Commonmeta therefore is described with JSON Schema, but until now the schema was at version 0.x and not stable. Releasing a stable v1.0 of the schema will be an important milestone.

This version v1.0 of the commonmeta schema comes with four important changes:

1.  **Focus on collections**. Scholarly metadata are now always described as a collection (array or list) of objects. This more naturally describes the ways we work with scholarly metadata and the supported commonmeta formats, e.g. bibtex or a bibliography of formatted citations. Describing a single scholarly object (e.g. a journal article) with commonmeta is of course still possible.
2.  **Support for works, people and organizations.** Previous versions of commonmeta focussed on scholarly metadata for works. With schema 1.0, commonmeta can also describe people and organizations, typically as the first object in a collection, e.g. a list of publications by a particular person or organization. The initial support for people and organizations focusses on ORCID and ROR, allowing the conversion of ORCID or ROR records into commonmeta format and the deeper integration of people and affiliation metadata in scholarly works.
3.  **Release of commonmeta-rs**. The commonmeta v1.0 schema is supported by [commonmeta-py](https://pypi.org/project/commonmeta-py/), the Python version of the commonmeta library. Working with large collections, e.g. the 2026 Crossref public data file [@rittman2026PublicData2026] with nearly 180 million records, can be slow in Python, one reason why I launched a Go version of the commonmeta library [@fennerRogueScholarLearning2024] in April 2024. This worked well, but Go has one important limitation: there is currently no [csl processor](https://citationstyles.org/developers/#/csl-processors) to generate formatted citation using the [Citation Style Language](https://citationstyles.org/), one essential use case for commonmeta.\
    Last month I therefore launched a Rust version of commonmeta ([commonmeta-rs](https://crates.io/crates/commonmeta)) with many of the same advantages (fast, static typing, single binary), but with formatted citation support via the Typst [Hayagriva](https://crates.io/crates/hayagriva) Rust library. The commonmeta v1.0 schema is also supported by commonmeta-rs.
4.  **Release of language-neutral test fixtures**. Commonmeta implementations in multiples languages (Ruby, Python, Go, Rust) can make it challenging to keep functionality in sync. A common JSON Schema is a big help, but I also released a set of test fixtures with the expected inputs and outputs for the supported metadata formats. The JSON Schema and test fixtures are generated from a [single source](https://codeberg.org/front-matter/commonmeta-schema) and can be installed as [Python package](https://pypi.org/project/commonmeta-schema/) or [Rust crate](https://crates.io/crates/commonmeta-schema), further helping to harmonize the different language implementations.

The latest schema can be found at <https://codeberg.org/front-matter/commonmeta-schema/src/branch/main/schemas>. Please reach out via [email](mailto:info@front-matter.de), [Mastodon](https://wisskomm.social/@rogue_scholar), [Bluesky](https://bsky.app/profile/rogue-scholar.bsky.social) or [Rogue Scholar Slack](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA) if you have any questions or comments regarding the commometa v1.0 schema release candidate.
