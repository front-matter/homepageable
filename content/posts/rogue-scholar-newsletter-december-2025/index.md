---
title: Rogue Scholar Newsletter December 2025
description: This is the December 2025 issue of the monthly newsletter from the Rogue Scholar science blog archive. The newsletter reports on new blogs that have joined the platform, important technical updates in Rogue Scholar infrastructure, community updates, and other news relevant to Rogue Scholar users.
date: '2026-01-08T19:55:56Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
- Newsletter
keywords:
- Information Systems
doi: 10.53731/s7y9a-es04
rogueScholarId: pkthn-kpb39
license: CC-BY-4.0
image: photo-1703702722688-3e7d62055fed.jpg
---

This is the December 2025 issue of the monthly newsletter from the Rogue Scholar [science blog archive](https://rogue-scholar.org/). The newsletter reports on new blogs that have joined the platform, important technical updates in Rogue Scholar infrastructure, community updates, and other news relevant to Rogue Scholar users.

## Blogs added to Rogue Scholar

Three blogs were added in November. Welcome! This brings the number of participating blogs to [190](https://docs.rogue-scholar.org/dashboard.html), and the number of archived posts to [48,099](https://docs.rogue-scholar.org/dashboard.html). Because of the holidays, Rogue Scholar currently has a backlog of new blog submissions that I hope to resolve within the next two weeks.

### [Data Diction](https://rogue-scholar.org/communities/data_diction/records)

Data and the stories they tell us.\
*Statistics, Probability and Uncertainty, English.*\
<https://data-diction.com/>

### [Nicola Romanò](https://rogue-scholar.org/communities/nicolaromano/)

Of data analysis, biology and random other things.\
*Computer Science Applications, English.*\
<https://www.nicolaromano.net/>

### [Gleb Ebert](https://rogue-scholar.org/communities/gl_eb/)

This is Gleb Ebert's personal website. You can learn about me and what I do here.\
*Genetics, English.*\
<https://www.gl-eb.me/blog/>

## Technical Updates

The focus of the technical work in December was on consolidating Rogue Scholar Identity and Access Management (IAM), described in detail [@fennerConsolidatingRogueScholar2025a] in a blog post on December 30. Rogue Scholar has launched a self-hosted [Keycloak](https://keycloak.org) instance at [auth.front-matter.de](https://auth.front-matter.de), and all users now have to authenticate via this instance. New accounts require an ORCID identifier, and login is supported via ORCID or one-time passwords sent to the user account email address. As part of the transition to the new service, all accounts receive a new internal user identifier once they login via Keycloak.

The submission form for new blogs has been updated to require an ORCID, and in the next few months Rogue Scholar will require an ORCID for the corresponding author of new blog posts – [33.8%](https://docs.rogue-scholar.org/dashboard.html) of all blog posts currently include at least one ORCID.

## Community Updates

As an incentive for paid Rogue Scholar membership, and in anticipation of Rogue Scholar becoming a German non-profit organization in 2026 [@fennerRogueScholarBecoming2025b], Rogue Scholar started weekly newsletters with newly published blog posts in popular subject areas in December [@fennerIncentivesRogueScholar2025b]. This monthly newsletter is now also distributed via a new mailing list that all users can [sign up for](https://listmonk.rogue-scholar.org/subscription/form) via the Rogue Scholar homepage.

Please use [Slack](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA), [email](mailto:info@rogue-scholar.org), [Mastodon](https://wisskomm.social/@rogue_scholar), or [Bluesky](https://bsky.app/profile/rogue-scholar.bsky.social) if you have any questions or comments.

> [!NOTE]
> Rogue Scholar is a scholarly infrastructure that is free for all authors and readers. You can support Rogue Scholar with a one-time or recurring [donation](https://ko-fi.com/rogue_scholar) or by becoming a sponsor.
