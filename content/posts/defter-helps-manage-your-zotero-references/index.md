---
title: Defter helps manage your Zotero references
description: Today I am announcing defter, a new Zotero sync and file storage server that complements Zotero Storage with a hosted Zotero library using SQLite and S3-compatible object storage.
date: '2026-11-16T08:00:00Z'
lastmod: '2026-11-16T08:00:01Z'
authors:
- name: Martin Fenner
  link: https://orcid.org/0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Commonmeta
subjects:
- Information Systems
- Scientific Computing and Data Management
- Information Systems and Management
doi: 10.53731/zhd58-b0j59
license: CC-BY-4.0
image: Bildschirmfoto-2026-11-15-um-23.09.00-1.png
bibliography: bibliography/defter-helps-manage-your-zotero-references.json
---

Today I am announcing [defter](https://crates.io/crates/defter), a new Zotero sync and file storage server that complements [Zotero Storage](https://www.zotero.org/storage) with a hosted Zotero library using SQLite and S3-compatible object storage.

[Zotero](https://www.zotero.org/) is an open source reference manager that helps to *collect, organize, annotate, cite, and share research.* I have written about Zotero [many times](https://rogue-scholar.org/communities/front_matter/records?q=zotero&l=list&p=1&s=10&sort=newest) on this blog, including an [interview with Trevor Owens](https://doi.org/10.53731/ftm7mbj-jpteh8h) [@fenner2009a] in 2009, and a [webinar on writing Zotero translators](https://doi.org/10.53731/r294649-6f79289-8cw02) [@fenner2014] with Sebastian Karcher in 2014.

In the early days of this blog I wrote frequently about reference managers, as it was a space with lots of innovation addressing the needs of researchers. In more recent years it seems that this has changed, with innovation slowing down and shifting towards [enshittification](https://en.wikipedia.org/wiki/Enshittification) for commercial products. Zotero was always there and kept moving forward, with recent versions for example adding integrations with [Unpaywall](https://unpaywall.org/) (free scholarly articles) and [Retractionwatch](https://retractionwatch.com/) (tracking retractions).

Comparing Zotero to other references helps to better understand what it does well and it what areas in can learn from other reference managers. [I did this](https://doi.org/10.53731/r294649-6f79289-8cw42) [@fenner2009b] as early as 2009:

![](Reference-Manager-Overview.png)

[Zotero Storage](https://www.zotero.org/storage) is the optional add-on service to Zotero that provides online storage space for Zotero files. It is a solid service that has been around for close to 20 years, but it needs rethinking in times when we are increasingly worrying about *Keeping information connected in a hostile information environment* ([Cameron Neylon](https://doi.org/10.5281/ZENODO.23721279) [@neylon2026] keynote at PIDFest 2026)*.* Because Zotero Storage is an optional add-on, Zotero will keep functioning when Zotero Storage would shut down or be blocked, in contrast to for example [CiteULike](https://en.wikipedia.org/wiki/CiteULike), which ceased operations in 2019. But there is no technical reason to have only a single service for online Zotero storage, and in fact there have been numerous attempts to provide alternatives over the years.

Defter is not the first attempt to provide a Zotero sync server and file storage option, but it provides some unique features:

## defter works in parallel to Zotero storage rather than as alternative.

Defter doesn't want to compete with Zotero Storage. Arching metadata and files in more places is the better archiving approach. Working in parallel provides a better user experience, and supports clients (e.g. iPads) that currently can't switch to alternative storage locations.

## defter uses simple technology that can work for universities, small organizations, and research groups

Digital Sovereignty needs simple technical solution to be as widely available as possible. Defter is open source software with an MIT license installed as a single binary of less than 1 Mb that uses SQLite as database (as does Zotero). File attachments are stored in s3 object storage, the cheapest and most widely used network storage solution.

## defter improves metadata of publications using DOIs

Defter uses [commonmeta](https://doi.org/10.53731/k0rjt-qgs07) [@fenner2026] (built into the single binary) and SQLite to fetch and store DOI metadata for publications, and uses that to improve Zotero records. This supplements the DOI lookup integration built into Zotero, mainly by reducing the number of needed API calls, and by converting DOI metadata into the native Zotero format (CSL JSON).

## defter syncs the publications in your ORCID record with Zotero My Publications

This feature automatically adds the publications from your ORCID record to Zotero. Until ORCID makes the [featured works functionality](https://support.orcid.org/hc/en-us/articles/33530872634263-Featuring-works-on-your-record) available via API, Zotero users can highlight up to 10 featured works via tags.

## defter provides a simple public profile page

defter is a server that can provide an optional public page with your publications, but also other information from your public ORCID profile (biography, web sites and social links, affiliations). This information is also available via API for integration in your personal or academic homepage (mine is [here](https://front-matter.de/mfenner/)).

![](Bildschirmfoto-2026-11-15-um-23.07.31-1.png)

defter is currently in private beta as [hosted service](https://defter.front-matter.de). Please reach out via [Slack](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA), [email](mailto:info@rogue-scholar.org), [Mastodon](https://wisskomm.social/@rogue_scholar), or [Bluesky](https://bsky.app/profile/rogue-scholar.bsky.social) if you want to join the beta or have questions about defter. You can of course also install the software for yourself and provide feedback via [issues](https://codeberg.org/front-matter/defter/issues). I am particularly interested in academic institutions interested in running defter as a service for their staff and students.

The work on the Zotero API not only helps me to better understand the Zotero sync service, but also opens up another perspective: integrate Zotero reference management into blogging software, in particular static site generators such as Hugo, where you write posts on your local computer and have direct access to the Zotero local API.
