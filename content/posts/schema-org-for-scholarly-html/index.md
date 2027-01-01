---
title: Schema.org for Scholarly HTML?
description: Last Thursday the search engines Google, Bing and Yahoo announced schema.org, a new initiative for structured data markup on the web. Websites that use this schema to markup their data (more than 100 data types are supported) will make it easier for the three largest web search engines to find their content. Schema.org uses microdata, not microformats or RDFa, according to the FAQ this was a pragmatic decision.
date: '2011-06-07T00:00:00Z'
lastmod: '2022-08-17T10:51:15Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Medizinische Hochschule Hannover
    ror: https://ror.org/00f2yqf98
tags:
- News
keywords:
- Information Systems
doi: 10.53731/r294649-6f79289-8cw6r
rogueScholarId: cpxw3-bzw96
license: CC-BY-4.0
image: schema-500x456.jpeg
---

Last Thursday the search engines Google, Bing and Yahoo [announced](https://web.archive.org/web/20120525041638/http://googleblog.blogspot.com/2011/06/introducing-schemaorg-search-engines.html) [schema.org](https://web.archive.org/web/20120525041638/http://schema.org/), a new initiative for structured data markup on the web. Websites that use this schema to markup their data (more than 100 data types are supported) will make it easier for the three largest web search engines to find their content. Schema.org uses microdata, not microformats or RDFa, according to the [FAQ](https://web.archive.org/web/20120525041638/http://schema.org/docs/faq.html#15) this was a pragmatic decision.

Schema.org also defines the [ScholarlyArticle](https://web.archive.org/web/20120525041638/http://schema.org/ScholarlyArticle), but unfortunately this data type doesn't add any properties beyond those of the parent [Article](https://web.archive.org/web/20120525041638/http://schema.org/Article) (e.g. the Digital Object Identifier). The [Person](https://web.archive.org/web/20120525041638/http://www.schema.org/Person) data type is also interesting (and uses a professor as an example), but for example doesn't include an ****isAuthor**** relationship.

It will be interesting to see whether future versions of the schema.org standard will have better support for scholarly content, and how well this microformat can be integrated into our efforts to create [Scholarly HTML](https://web.archive.org/web/20120525041638/http://scholarlyhtml.org/). And how quickly scholarly publishers and other providers of scholarly content will adopt this new standard., which in its current form already is a big improvement over plain HTML.

*Update (6/7/11): Google today [announced](https://web.archive.org/web/20120525041638/http://insidesearch.blogspot.com/2011/06/authorship-markup-and-web-search.html) support for authorship markup, either via the schema.org format or using the ****rel**** attribute.*
