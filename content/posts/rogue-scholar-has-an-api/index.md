---
title: Rogue Scholar has an API
description: The Rogue Scholar science blog archive has launched a dedicated API today, publicly available at https://api.rogue-scholar.org and complementing the website.
date: '2023-10-09T00:00:00Z'
lastmod: '2025-04-15T20:14:35Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
- Open Infrastructure
keywords:
- Information Systems
doi: 10.53731/ar11b-5ea39
rogueScholarId: rb4ke-zw774
license: CC-BY-4.0
image: photo-1555952494-efd681c7e3f9.jpg
---

The Rogue Scholar science blog archive has launched a dedicated API today, publicly available at `https://api.rogue-scholar.org` and complementing the [website](https://rogue-scholar.org).

Rogue Scholar had an API before but with two important limitations.

- **Serverless**. The API at https://rogue-scholar.org/api uses [serverless](https://www.serverless.com/) technology, which isn't a good fit for long-running resource-intense processes.
- **GitHub Actions**. GitHub Actions are used for DOI registrations. They can be triggered at specific times, but [not more than once every 5 min](https://docs.github.com/en/actions/using-workflows/events-that-trigger-workflows).

The new API overcomes these limitations once it is fully implemented by the end of the year. The version released today implements HTTP `get`requests, supports anonymous users, and provides the same information that is also available via the Rogue Scholar [website](https://rogue-scholar.org). The API is implemented as a Python [Quart application](https://quart.palletsprojects.com/en/latest/index.html) (an async Python web micro-framework heavily inspired by Flask), hosted on the [fly.io](https://fly.io) platform, and available as Open Source software via [GitHub](https://github.com/front-matter/rogue-scholar-api) , [PyPi](https://pypi.org/project/rogue-scholar-api/), and Zenodo [@fennerFrontmatterRoguescholarapiInitial2023]. More work is needed to allow users to run the API locally, as the API requires data from the database (Postgres) and search index (Typesense), which both also use Open Source software but need authentication for access. The simplest way to get started with the Rogue Scholar API is to use the [OpenAPI endpoint](https://api.rogue-scholar.org/openapi.json) with the [Swagger UI](https://api.rogue-scholar.org/docs):

<figure>
<img src="Bildschirmfoto-2023-10-09-um-16.24.07.png" />
<figcaption><a href="https://api.rogue-scholar.org/docs">Rogue Scholar API Swagger UI</a></figcaption>
</figure>

In the coming weeks, I will work on improving the Rogue Scholar API in the following important areas:

## Integration of DOI registration

This is currently done via GitHub Actions and a [Ruby gem](https://rubygems.org/gems/commonmeta-ruby) automatically converts the blog post metadata into Crossref XML needed for DOI registration. This works fine but doesn't easily scale to 100s or more DOI registrations or updates per day, and is more difficult to integrate with other workflows compared to an internal API. The goal is to switch to the DOI registrations via a background task triggered by the API and using the Python [metadata conversion library](https://pypi.org/project/commonmeta-py/) that I wrote at the beginning of the year.

## Conversion of blog posts to ePub or PDF

Converting the science blog posts archived in Rogue Scholar into ePub, PDF, or other formats using the [Pandoc](https://pandoc.org/) universal document converter would enable several interesting use cases, for example storing blog posts locally with a reference manager or generating collections by blog, author, or topic.

## Metadata conversion

The API released today continues the Rogue Scholar integration with DOI content negotiation to convert blog post metadata into different formats such as BibTeX or formatted citations. We could offer [additional metadata conversions](https://github.com/front-matter/commonmeta-py) not currently implemented by DOI content negotiation such as [Schema.org](https://schema.org/) JSON-LD.

## Data Science using science blogs

Finally, the new API enables data scientists to explore science blogs in more detail. With close to 10,000 science blog posts from 60 different blogs going as far back as 2005 and available as full-text with an open license ([CC-BY](https://creativecommons.org/licenses/by/4.0/legalcode)), many interesting questions can be explored. I will start with a Jupyter notebook that provides a more detailed analysis than the [Rogue Scholar stats page](https://rogue-scholar.org/#stats), taking as inspiration the work of the Journal of Open Source Software [@smithJOSSPublishes2000th2023]. I am particularly interested in the more than [750 blog posts that include references](https://api.crossref.org/members/31795/works?filter=has-references:true) in their metadata, as to the best of my knowledge that kind of bibliometric analysis has never been done.
