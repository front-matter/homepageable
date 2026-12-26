---
title: Rogue Scholar improves author profiles
description: This week the Rogue Scholar author profiles that were launched in June were improved in several important ways. Author profiles are now generated fully automated from the pubic ORCID profile and therefore automatically available for all authors with an ORCID, and affiliation profile pages are now also available.
date: '2026-08-05T17:28:22Z'
authors:
- name: Martin Fenner
  link: https://orcid.org/0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
- InvenioRDM
- Commonmeta
subjects:
- Information Systems
doi: 10.53731/ahkac-qfx88
license: CC-BY-4.0
image: Bildschirmfoto-2026-08-05-um-18.30.57.png
bibliography: bibliography/rogue-scholar-improves-author-profiles.json
---

This week the [Rogue Scholar](https://rogue-scholar.org) author profiles that were [launched in June](https://doi.org/10.53731/204cn-q6m42) [@fenner2026a] were improved in several important ways. Author profiles are now generated fully automated from the pubic ORCID profile and therefore automatically available for all authors with an ORCID, and affiliation profile pages are now also available.

The ORCID annual public data file ([last released October 2025](https://doi.org/10.23640/07243.C.7931102) [@orcid2025]) contains 25,048,059 public ORCID profiles that can be imported in bulk, making them immediately available for Rogue Scholar author profiles. The profiles in ORCID XML format are converted to commonmeta JSON format, which supports person information in the [new schema 1.0](https://doi.org/10.53731/kdqkf-nf052) [@fenner2026b]. [Commonmeta-py](https://pypi.org/project/commonmeta-py/) is already included in Rogue Scholar for other reasons, and can also be used to handle ORCID profile information.

![](Bildschirmfoto-2026-08-05-um-18.19.42.png)

While this fully-automated workflow enables potentially thousands of author profiles in Rogue Scholar, there are some important limitations:

- ORCID profiles may have been updated since October 2025, so profiles need to be updated with a single built-in API call to be current,
- Biographies are not included in the summaries available in the annual data file, so again need to be fetched with the same single built-in API call, and
- while ORCID is supporting ROR organizational identifiers, many ORCID profiles still use Ringgold identifiers and haven't been updated. Another built-in API call is needed for the Ringgold -\> ROR mapping using the Wikidata SPARQL query service.

Author profiles not only summarize all blog posts by a single author (potentially across several blogs), but they are important for Rogue Scholar metadata quality for two reasons:

- blogging software treats author names as single strings and doesn't know about given or family names, which [becomes an issue](https://doi.org/10.53731/r5fw0-tdd11) [@fenner2025] when an author has multiple given and/or family names. ORCID profiles contain public information about given and family names, as well as name variants.
- for associating a blog post with an organization, we need to know the start and end date of an author's institutional affiliation. There are issues with multiple parallel affiliations, but for the majority of Rogue Scholar blog post authors, this information can be found in the ORCID public profile.

You can see both issues handled in this profile:

![](Bildschirmfoto-2026-08-05-um-19.04.04.png)

Since Rogue Scholar already wants to know about author affiliations to show them with each blog post, it is only a small step to show all blog posts from an institution via an institutional profile page.

![](Bildschirmfoto-2026-08-05-um-18.14.58.png)

Starting this week, the affiliations are linked to an institutional profile page from every blog post, just as every author with an ORCID is linked to his author page, for example Leiden University from the example above:

![](Bildschirmfoto-2026-08-05-um-18.18.19.png)

The InvenioRDM platform that powers the Rogue Scholar backend already imports the ROR vocabulary with more than 100,000 institutions. Unfortunately that doesn't include all the information shown on the institutional profile page, which basically shows the same information as the ROR registry (see above). This again is handled by commonmeta-py and the commonmeta JSON schema, which in version 1.0 describes [works, people and organizations](https://doi.org/10.53731/kdqkf-nf052) [@fenner2026b].

More work is needed to more deeply integrate the author and institution profiles with the rest of the Rogue Scholar platform, e.g. to be able to search all 25 million ORCID records in the record submission form, but the changes announced today already greatly improve the visibility of science blog posts, if the author wants that. There are of course good reasons to use your ORCID or institutional affiliation when publishing a blog post, and Rogue Scholar respects that.

Please reach out via [Slack](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA), [email](mailto:info@rogue-scholar.org), [Mastodon](https://wisskomm.social/@rogue_scholar), or [Bluesky](https://bsky.app/profile/rogue-scholar.bsky.social) if you have any questions or comments.

{{< callout type="info" >}}
Rogue Scholar is a scholarly infrastructure that is free for all authors and readers. You can support Rogue Scholar with a one-time or recurring <a href="https://ko-fi.com/rogue_scholar" rel="noreferrer">donation</a> or by becoming a sponsor.
{{< /callout >}}
