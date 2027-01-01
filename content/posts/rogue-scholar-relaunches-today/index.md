---
title: Rogue Scholar relaunches today
description: The science blog archive Rogue Scholar relaunched today with a number of exciting new features, including major new software version, new hardware, new look and feed, and new authentication.
date: '2025-07-23T00:00:00Z'
lastmod: '2025-07-23T15:48:45Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
keywords:
- Information Systems
doi: 10.53731/8dg89-gnc10
rogueScholarId: vstw7-sm625
license: CC-BY-4.0
image: photo-1597852074921-d7ed9673ba00.jpg
---

The science blog archive [Rogue Scholar](https://rogue-scholar.org) relaunched today with a number of exciting new features, including major new software version, new hardware, new look and feed, and new authentication.

## Major new software version

Version v13.0 of the InvenioRDM open source repository platform [was released today](https://inveniordm.docs.cern.ch/releases/v13/version-v13.0.0/). After running release candidate versions for a few weeks [@fennerUpgradingInvenioRDMV132025a], Rogue Scholar today was relauched with version v13.0.

![](Bildschirmfoto-2025-07-23-um-16.57.25.png)

There are numerous changes in this new version described in detail in the [release notes](https://inveniordm.docs.cern.ch/releases/v13/version-v13.0.0/), and this will facilitate additional new features and bug fixes going forward.

Many of the major changes of v13.0 happened in the backend and are only visible to administrators, including an improved administration panel or audit logs. Other improvements, e.g. subcommunities and collections, have to be enabled and will happen in the next few months.

## New hardware

Rogue Scholar is running on new hardware, which makes the service faster, easier to update, and cheaper to run. Using the Kamal deployment tool [@fennerKamalDeploysInvenioRDM2025], Rogue Scholar now runs on dedicated hardware rented from [Hetzner](https://www.hetzner.com/) and located in Germany instead of via the cloud provider [Fly.io](https://fly.io/).

## New look and few

With this relaunch I fixed several long-standing issues with Rogue Scholar blog post list views:

- Show the DOI to allow users to jump directly to the blog post instead of needing to go to the Rogue Scholar archived version first,
- Show the language (15% of Rogue Scholar posts are in languages other than English), you can also filter search results by language,
- Show optional feature images, as is common for RSS feed readers,
- Support (a subset of) HTML in titles, e.g. superscript, bold or italic.

![](Bildschirmfoto-2025-07-23-um-17.12.30.png)

## New authentication

No authentication is required to read Rogue Scholar content, and blog posts are automatically imported from participating blogs. Rogue Scholar user accounts currently have limited functionality, mainly allowing blog authors to submit blog posts to one or more topic communities, such as [R](https://rogue-scholar.org/communities/r) (the programming language), [book review](https://rogue-scholar.org/communities/bookreview), or [interviews](https://rogue-scholar.org/communities/interviews). Going forward, I will work with the Rogue Scholar community to improve what you can do with user accounts, including registering a new blog with the platform – currently still requiring an external form.

For this functionality, Rogue Scholar user accounts have to be easy to manage and secure. The built-in functionality of the InvenioRDM platform for local accounts allows users to self-manage their accounts and reset their passwords. And it allows administrators to block accounts that misbehave. Rogue Scholar has for a while supported login via ORCID accounts.

Today I have launched another authentication option, login via [passkeys](https://www.passkeys.com/), using a self-hosted [Pocket ID](https://pocket-id.org/) service. Passkeys are both easier to use and safer than usernames/passwords, and after a transition period to allow users to link their existing local accounts to ORCID and/or passkeys, Rogue Scholar will disable local accounts on September 15.

![](Bildschirmfoto-2025-07-23-um-17.33.10.png)

Please use [Slack](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA), [email](mailto:info@rogue-scholar.org), [Mastodon](https://wisskomm.social/@rogue_scholar), or [Bluesky](https://bsky.app/profile/rogue-scholar.bsky.social) if you have any questions or comments regarding this major update.
