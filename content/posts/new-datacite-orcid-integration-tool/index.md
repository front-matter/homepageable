---
title: New DataCite / ORCID Integration Tool
description: A new service allows researchers to add research datasets – and other content with DataCite DOIs, including all figshare content – to their ORCID profile by integrating with the DataCite Metadata Store. The tool is an adaption (or fork) of the CrossRef Metadata Search developed by Karl Ward, and was developed by Gudmundur Thorisson and myself as part of work in the EU-funded ODIN project. More details can be found here.
date: '2013-05-18T00:00:00Z'
lastmod: '2023-09-07T12:55:04Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Public Library of Science
    ror: https://ror.org/008zgvp64
tags:
- News
keywords:
- Information Systems
doi: 10.53731/r294649-6f79289-8cw1y
rogueScholarId: mf40a-xtn49
funding:
- award:
    title: ORCID and DATACITE Interoperability Network
    acronym: ODIN
    number: '312788'
    uri: cordis.project:312788
  funder:
    name: European Commission
    id: https://ror.org/00k4n6c32
license: CC-BY-4.0
---

A [new service](https://web.archive.org/web/20171029102032/http://datacite.labs.orcid-eu.org/) allows researchers to add research datasets – and other content with DataCite DOIs, including all [figshare](https://web.archive.org/web/20171029102032/http://figshare.com/) content – to their [ORCID](https://web.archive.org/web/20171029102032/http://about.orcid.org/) profile by integrating with the [DataCite Metadata Store](https://search.datacite.org). The tool is an adaption (or fork) of the [CrossRef Metadata Search](https://search.crossref.org/) developed by [Karl Ward](https://web.archive.org/web/20171029102032/https://twitter.com/karlward), and was developed by [Gudmundur Thorisson](https://web.archive.org/web/20171029102032/https://twitter.com/gthorisson) and myself as part of work in the EU-funded [ODIN project](https://web.archive.org/web/20171029102032/http://odin-project.eu/). More details can be found [here](https://web.archive.org/web/20171029102032/http://odin-project.eu/2013/05/13/new-orcid-integrated-data-citation-tool/).

There are many things I like about this new DataCite/ORCID integration tool:

- it makes it easier for researchers to get credit for their research outputs.
- it shows the value of persistent identifiers for data, publications and people, and linking them together
- it shows the Creative Commons licenses for DataCite content where this info is available, facilitating reuse of content
- it demonstrates the power of open source (thanks CrossRef!), open collaboration, standard REST APIs, and lightweight programming (Sinatra/Ruby) and deployment (Vagrant, Amazon EC2, Rackspace) tools
- it shows that we don't need a single – often closed – system, but open services that build on top of each other using accepted community standards. Tools using the ORCID API can immediately reuse the new DataCite content, altmetrics provided by [ImpactStory](https://impactstory.org/) are a good example

I want to explore some of these ideas in the panel **Attribution: Managing Provenance, Ethics, and Metrics** at the combined [ORCID/Dryad Meeting](https://web.archive.org/web/20171029102032/http://orcid.org/orcid-outreach-meeting-symposium-and-codefest-may-2013) in Oxford next Thursday.

## Acknowledgments

This work was funded by the European Union's Horizon Seventh Framework programme under [grant agreement No. 312788](https://cordis.europa.eu/project/id/312788).
