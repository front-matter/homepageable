---
title: DOI Registrations for Software
description: 'We know that software is important in research, and some of us in the scholarly communications community, for example, in FORCE11, have been pushing the concept of software citation as a method to allow software developers and maintainers to get academic credit for their work: software releases are published and assigned DOIs, and software users then cite these releases when they publish research that uses the software.'
date: '2018-05-17T00:00:00Z'
lastmod: '2025-04-15T21:17:40Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: DataCite
    ror: https://ror.org/04wxnsj81
tags:
- Metadata
keywords:
- Information Systems
- Information Systems and Management
- Scientific Computing and Data Management
doi: 10.53731/r7ae36h-97aq74v-ag5pw
rogueScholarId: by39x-sqr52
license: CC-BY-4.0
image: dois-for-software.png
---

We know that software is important in research, and some of us in the scholarly communications community, for example, [in FORCE11](https://www.force11.org/group/software-citation-implementation-working-group), have been pushing the concept of software citation as a method to allow software developers and maintainers to get academic credit for their work: software releases are published and assigned DOIs, and software users then cite these releases when they publish research that uses the software.

DataCite recently examined the DOIs that have been created for software, and found that the number of new DOIs created for software is growing roughly exponentially, now reaching about 2000 software DOIs per month, with spikes of around 4000 per month in some of 2017. The data and results are shown here. The source code for the R script used to generate the data and figures is available [@fennerDOIRegistrationsSoftware2018a].

As of May 16, 2018, [58,301 DOIs](https://search.datacite.org/works?resource-type-id=software) have been registered for software. We can break down this number by repository where the software source code is hosted – most DOIs for software have been registered at Zenodo.

| CERN.ZENODO - ZENODO - Research. Shared. | 41346 |
|:---|---:|
| FIGSHARE.ARS - figshare Academic Research System | 4226 |
| PURDUE.NCIB - National Cancer Institute, Bioconductor | 2769 |
| PURDUE.EZID - Purdue University | 2463 |
| OSTI.DOE - DOE Generic | 736 |
| INIST.INRA - Institut National de Recherche Agronomique | 223 |
| OCEAN.OCEAN - Code Ocean | 206 |
| CRUI.INFNCNAF - Istituto Nazionale di Fisica Nucleare. Centro Nazionale Analisi Fotogrammi | 190 |
| CDL.UCI - UC Irvine Library | 120 |
| ETHZ.DA-RD - ETHZ Data Archive - Research Data | 88 |

### Changes over Time

How did these numbers change over time, since the he [first DataCite DOI for software](https://api.datacite.org/works?resource-type-id=software&sort=registered&order=asc&page%5Bsize%5D=1) was registered September 7th, 2011 by the Leibniz Institute of Plant Genetics and Crop Plant Research (IPK) in Germany [@colmseeCaseStudyEfficient2011]?

We can start by looking at the [Zenodo/GitHub integration](https://guides.github.com/activities/citable-code/), where users can archive a GitHub repository in the Zenodo data repository. The integration was launched in February 2014 and we can see a nice correlation with this data, and with a [May 2014 blog post](https://github.com/blog/1840-improving-github-for-science) by Arfon Smith on the GitHub blog, describing (and advertising) the integration work.

In September 2016, the FORCE11 Software Citation Principles [@smithSoftwareCitationPrinciples2016] were published, the Zenodo/GitHub integration was upgraded ((**???**)/), and in October 2016 the [GitHub Guide to Making your Code Citable](https://guides.github.com/activities/citable-code/) was updated. There appears to be a change of in the rate of growth around this time as well.

## Looking forward

We see a nice exponential growth in the number of DOIs for software, and we don't expect this to change in 2018 and beyond. The [FORCE11 Software Citation Implementation Working Group](https://www.force11.org/group/software-citation-implementation-working-group) is working on implementation and adoption of the Software Citation Principles, and for a number of use cases, e.g., citation in a journal article, DOIs play an important role. The working group also tries to address the challenges in using DOIs as identifiers for software that still exist, and what is done to resolve them, including pre-registration APIs to smooth the automated push-style deposit; better semantic linkage supported by extensions to the DataCite schema, and group/collective/microcitation DOI use.

We expect initiatives such as [Citation File Format](http://citation-file-format.github.io/citation-file-format/) and [Software Heritage](https://www.softwareheritage.org/) to have a positive impact on the number of DOIs for software. A paper on persistent identification and citation of software using DOIs by Jones et al [@jonesPersistentIdentificationCitation2017] was published in July 2017, based on earlier work from 2015 [@gentGuidelinesPersistentlyIdentifying2015], and the DataCite Metadata 4.1 schema focussing on software citation was released in September 2017 [@datacitemetadataworkinggroupDataCiteMetadataSchema2017a; @starrNewDataCiteMetadata2017].

CodeMeta [@boettigerCodemetaRosettaStone2017; @jonesCodeMetaExchangeSchema2017] is particularly relevant; this new standard for software metadata simplifies the crosswalk between the wide variety of metadata standards for software, and is increasingly integrated into DOI registration workflows, including the CaltechDATA repository since [March 2018](https://www.library.caltech.edu/news/enhanced-software-preservation-now-available-caltechdata), the DataCite DOI registration service since May 2018 [@fennerFrontendDataCiteDOI2018; @daslerDOIFabrica102018b] and is planned for the Zenodo/GitHub integration in autumn 2018. CodeMeta libraries are currently available for R (Codemetar, @boettigerRopensciCodemetarCodemetar2018), Ruby (Bolognese, @fennerBologneseRubyLibrary2017d) and Python ([CodeMetaPy](https://github.com/proycon/codemetapy)).

*This blog post was* *originally published* [@fennerDOIRegistrationsSoftware2018] *on the DataCite Blog.*
