---
title: Simplifying Rogue Scholar Infrastructure
description: 'From the start last year one important goal for the Rogue Scholar science blog archive was to make it easy to use for blog authors and readers. Today I want to focus on another aspect: keep it simple to run Rogue Scholar infrastructure. To address that goal I started development work last week to further simplify one important aspect of Rogue Scholar infrastructure: metadata conversion.'
date: '2024-04-08T00:00:00Z'
lastmod: '2025-01-23T16:49:36Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
- Open Infrastructure
doi: 10.53731/ne1kh-9mn38
license: CC-BY-4.0
image: photo-1496262967815-132206202600.jpg
nocite: '@fennerTrackingReferencesRogue2024'
---

From the start last year one important goal for the [Rogue Scholar](https://rogue-scholar.org) science blog archive was to make it easy to use for blog authors and readers. Today I want to focus on another aspect: keep it simple to run Rogue Scholar infrastructure. To address that goal I started development work last week to further simplify one important aspect of Rogue Scholar infrastructure: metadata conversion.

[Commonmeta](https://commonmeta.org) is the metadata format that Rogue Scholar uses internally to generate Crossref metadata for DOI registration and to display Rogue Scholar blog posts in several popular metadata formats (BibTex, RIS, Schema.org, formatted citations, etc.). Last September I updated [@fennerReleasingCommonmetapyV082023] the commonmeta-py library to provide a command-line interface and enable Crossref DOI registration. In October I launched the Rogue Scholar Python API [@fennerRogueScholarHas2023a] to provide these metadata conversions to Rogue Scholar, including Crossref DOI registrations, using the commonmeta-py library. In the last few months, I have continuously improved commonmeta-py, e.g. by better [metadata detection](Fenner,%20M.%20(2024,%20March%2027).%20Tracking%20references%20of%20Rogue%20Scholar%20blog%20posts.%20Front%20Matter.%20https://doi.org/10.53731/j77gv-54g66) of Rogue Scholar references:

- Detect references to content with DOIs, e.g. journal article landing pages (e.g. [https://app.pan.pl/article/item/app011052023.html](https://commonmeta.org/10.4202/app.01105.2023/transform/application/vnd.commonmeta+json))
- Extract metadata for references to web pages (e.g. [https://blog.scholarled.org/on-the-meaning-of-scholar-led](https://commonmeta.org/blog.scholarled.org/on-the-meaning-of-scholar-led/transform/application/vnd.commonmeta+json))
- Extract basic metadata for references to PDF files (e.g. [https://docentes.fct.unl.pt/sites/default/files/omateus/files/tschopp_mateus_2016\_-\_case_3700\_-\_diplodocus_type.pdf](https://commonmeta.org/docentes.fct.unl.pt/sites/default/files/omateus/files/tschopp_mateus_2016_-_case_3700_-_diplodocus_type.pdf/transform/application/vnd.commonmeta+json))

Last week I started work on [commonmeta-go](https://github.com/commonmeta/commonmeta-go), an implementation of the commonmeta metadata conversion written in the Go language. I plan to make the first public release by June. Many critical components of scholar infrastructure are written in Go, and this library will allow me to streamline the Rogue Scholar metadata conversion and DOI registration by bringing commonmeta functionality closer to the Rogue Scholar database instead of maintaining a dedicated Python API for this functionality.

Please [reach out to me](mailto:info@front-matter.io) if you are interested in the details of my thinking, e.g. why I picked Go and not another language, why not Javascript, Python, or Ruby (the other commonmeta implementation [@fennerAnnouncingCommonmetaruby2023]), or how this work will integrate with the other parts of the Rogue Scholar technology stack, e.g. database (Postgres), search index ([Typesense](https://typesense.org/)), and content conversion ([Pandoc](https://pandoc.org)).

Writing commonmeta-go is a significant investment in time but will help me develop and maintain Rogue Scholar in the long run. I also see the need for simplified scholarly metadata conversion beyond science blogs and Rogue Scholar, see the current discussion of Diamond Open Access e.g. in Rogue Scholar blog posts (Gutknecht 2024 [@gutknechtGatesFoundationBye2024], Rafols 2024 [@rafolsUNESCOOpenScience2024], Mounce 2023 [@mounceHowManyLearned2023]). This work on commonmeta-go will make scholarly infrastructure easier, cheaper, and more fun to use and maintain.
