---
title: Rogue Scholar integrates deeper with the Internet Archive
description: The science blog archive Rogue Scholar is paying for the Internet Archive Archive-It service to help archive participating blogs since October 2023. This week a deeper integration is launching, linking blog posts to the archived versions in the Rogue Scholar record sidebar, and linking the blog community to the Archive-It collection.
date: '2026-10-12T11:02:45Z'
authors:
- name: Martin Fenner
  link: https://orcid.org/0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
subjects:
- Information Systems
- Research Data Management Practices
doi: 10.53731/w68am-hdp24
license: CC-BY-4.0
image: Internet_Archive_-_5079018246.jpg
bibliography: bibliography/rogue-scholar-integrates-deeper-with-the-internet-archive.json
---

The science blog archive [Rogue Scholar](https://rogue-scholar.org) is paying for the Internet Archive [Archive-It](https://archive-it.org) service to help archive participating blogs since [October 2023](https://doi.org/10.53731/hhtx0-wb293) [@fenner2023]. This week a deeper integration is launching, linking blog posts to the archived versions in the Rogue Scholar record sidebar, and linking the blog community to the Archive-It collection.

Rogue Scholar is archiving every blog post from participating blogs as HTML and [PDF attachment](https://doi.org/10.53731/apaab-tkq88) [@fenner2026] using the PDF/A-3A archival format. The PDFs have the full-text HTML and Schema.org metadata embedded as attachments, making extraction of content and metadata much easier. The PDFs are automatically imported into the Zotero reference manager thanks to a nice intergration with Crossref and OpenAlex.

![](Bildschirmfoto-2026-10-12-um-12.50.16.png)

The Archive-It service archives websites, including blogs, as Web ARCive ([WARC](https://en.wikipedia.org/wiki/WARC_(file_format))) archives, which nicely complements the approach using archival PDFs. In the past few weeks I have worked on an [invenio](https://inveniosoftware.org/) module ([invenio-archive-it](https://pypi.org/project/invenio-archive-it/)) that integrates Rogue Scholar – or any other repository using the InvenioRDM repository platform – with Archive-it. The module provides two links:

- an **External resources** link in the sidebar of archived blog posts linking to all archived versions of that post on Archive-It,

![](Bildschirmfoto-2026-10-12-um-12.33.45.png)

- a link to the Archive-It community in on the Rogue Scholar blog community page.

![](Bildschirmfoto-2026-10-12-um-12.37.32.png)

![](Bildschirmfoto-2026-10-12-um-12.42.36.png)

Implementing this for all currently 207 participating blogs will take until the end of the year. Mainly because the process is not yet fully automated and needs some configuration work in the Archive-It web interface. But the end result is long-term archiving of participating science blogs in multiple formats and places, complementing the use of DOIs and metadata for blog posts of participating blogs.

Please reach out via [Slack](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA), [email](mailto:info@rogue-scholar.org), [Mastodon](https://wisskomm.social/@rogue_scholar), or [Bluesky](https://bsky.app/profile/rogue-scholar.bsky.social) if you have questions about the archiving blog posts.

{{< callout type="info" >}}
Rogue Scholar is a scholarly infrastructure that is free for all authors and readers. You can support Rogue Scholar with a one-time or recurring <a href="https://ko-fi.com/rogue_scholar" rel="noreferrer">donation</a> or by becoming a sponsor. Rogue Scholar is launching as a German non-profit on <a href="https://doi.org/10.53731/e52as-jt976" rel="noreferrer">December 16</a>.
{{< /callout >}}
