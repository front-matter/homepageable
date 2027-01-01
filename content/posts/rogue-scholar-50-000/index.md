---
title: Rogue Scholar has now archived 50,000 science blog posts
description: 'The science blog archive Rogue Scholar last week achieved an important milestone: archiving 50,000 science blog posts, will searchable full-text, rich metadata, and DOIs.'
date: '2026-06-02T07:33:54Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
keywords:
- Information Systems
doi: 10.53731/vbfpd-vg206
rogueScholarId: z7r21-qdr06
license: CC-BY-4.0
image: photo-1688049852292-4d1bff897476.jpg
---

The science blog archive [Rogue Scholar](https://rogue-scholar.org) last week achieved an important milestone: archiving 50,000 science blog posts, will searchable full-text, rich metadata, and DOIs.

Rogue Scholar started to archive science blog posts in April 2023 [@fennerRogueScholarNow2023a], started archiving all content with the Internet Archive Archive-It service in October 2023 [@fennerStartingNovemberAll2023], started an Advisory Board in February 2024 [@fennerIntroducingRogueScholar2024], migrated to the InvenioRDM repository platform in September 2024 [@fennerRogueScholarMigrates2024], launched a citation tracking service in August 2025 [@fennerRogueScholarCitation2025], and started to classify all blog posts with the OpenAlex subject classification in January 2026 [@fennerRogueScholarImproving2026c].

These science blog posts are from [192](https://rogue-scholar.org/communities/search?q=&f=type%3Ablog&l=list&p=1&s=10&sort=newest) participating blogs, with rich metadata (ORCID and ROR, references, etc.), and currently about 180 new posts every month:

![](Bildschirmfoto-2026-06-02-um-08.54.29.png)

Rogue Scholar is open to scholarly content from all subject areas, but the archived content is still not a representative sample of science blogging. A future analysis will look into this in more detail, but for now I will just look at the publication date of archived posts. The years 2006-2009 have the most archived posts, with 4,515 posts archived in 2008:

![](Bildschirmfoto-2026-06-02-um-08.59.43.png)

The largest science blog archive is [Open Access News](https://rogue-scholar.org/communities/oan) by Peter Suber and colleagues, with 16,463 posts published between 2003 and 2010. Eighty-four percent of blog posts are written in English, other popular languages are German, Spanish and French.

The Rogue Scholar infrastructure runs on open source software, mainly the InvenioRDM repository software with lots of customizations, and an [open source Python library](https://codeberg.org/front-matter/rogue-scholar-api) to parse blog posts into a format that can be archived. Rogue Scholar is hosted by the German cloud provider Hetzner, and the operation cost is about 4000 € per year, with the main costs besides the data center being Crossref DOI registration and archiving with the Internet Archive Archive-It service – and of course endless hours of unpaid work.

Going forward I see these main areas of work:

- **Complete the transition to the InvenioRDM repository platform**. Crossref DOI registration will be part of InvenioRDM v14 released in July as a major contribution from Front Matter, and the parsing of blog posts will be migrated to a new invenio module until the end of 2026.
- **Launch the Rogue Scholar non-profit membership organization**. First announced in November 2025 [@fennerRogueScholarBecoming2025b], but so far not enough progress in 2026. Membership will help recover the operating costs, and is essential for Rogue Scholar governance.
- **Continue building out the Rogue Scholar community**. The Slack forum is currently the main venue for this community, but might migrate to an open source platform such as [Zulip](https://zulip.com/) going forward.

Reaching this important milestone is reason to celebrate. I look forward to a bright future for Rogue Scholar.

Please reach out with questions or comments via [Slack](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA), [email](mailto:info@rogue-scholar.org), [Mastodon](https://wisskomm.social/@rogue_scholar), or [Bluesky](https://bsky.app/profile/rogue-scholar.bsky.social).

> [!NOTE]
> Rogue Scholar is a scholarly infrastructure that is free for all authors and readers. You can support Rogue Scholar with a one-time or recurring [donation](https://ko-fi.com/rogue_scholar) or by becoming a sponsor.
