---
title: Commonmeta grows up
description: The Commonmeta standard for scholarly metadata continues towards version 1.0 with some important changes in version v0.14, released this week. And metadata for all DOIs from Crossref and DataCite can now be retrieved in commonmeta format via a new web service.
date: '2024-04-29T00:00:00Z'
lastmod: '2024-05-12T08:41:14Z'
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
doi: 10.53731/zkrxq-mj859
rogueScholarId: xpmvk-p2z53
license: CC-BY-4.0
image: photo-1476966464598-edd2da7b056c.jpg
---

The [Commonmeta](https://commonmeta.org) standard for scholarly metadata continues towards version 1.0 with some important changes in version v0.14, released this week. And metadata for all DOIs from Crossref and DataCite can now be retrieved in commonmeta format via a new web service.

The major changes in the [commonmeta v0.14 JSON schema](https://docs.commonmeta.org/schema) are the following:

- all property names are now consistently in CamelCase (e.g. *geoLocations* instead of *geo_locations*),
- the schema now validates both single scholarly works as well as lists of scholarly works,
- definitions for *person* and *organization* that are used for *contributors* and *publisher*,
- dropping *sizes* and *formats*, which are covered by the more comprehensive *files*, supported in the Crossref and Schema.org formats,
- many harmonizations, e.g. consolidating *titleType* and *descriptionType* into *type*.

Support for schema v0.14 has been implemented in the [commonmeta](https://github.com/front-matter/commonmeta) Go package, and will be added to the [commonmeta-py](https://pypi.org/project/commonmeta-py/) Python library later this week, and to the [commonmeta-ruby](https://rubygems.org/gems/commonmeta-ruby) gem in May.

Also this week a web service at <https://commonmeta.org> has launched that supports metadata conversion via content negotiation, working similarly to the [DOI content](https://citation.crosscite.org/docs.html) negotiation offered by Crossref and DataCite. The service was built with the new commonmeta Go library, and currently supports metadata conversion from the Crossref or DataCite metadata formats into commonmeta. For example:

    curl -LH "Accept: application/vnd.commonmeta+json" https://commonmeta.org/10.1126/science.169.3946.635

    curl -LH "Accept: application/vnd.commonmeta+json" https://commonmeta.org/10.5524/100005

Link-based content negotiation in the format implemented by Crossref is also supported, e.g. to access the service via a web browser:

    curl https://commonmeta.org/10.1126/science.169.3946.635/transform/application/vnd.commonmeta+json

The service will grow as the Go library adds support to more formats, but the commonmeta output can already used as input for the commonmeta libraries written in Go, Python, or Ruby, or to develop commonmeta support in other languages.
