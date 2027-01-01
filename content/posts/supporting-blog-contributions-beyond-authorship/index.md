---
title: Supporting blog contributions beyond authorship
description: 'This week the Rogue Scholar science blog archive has launched a new feature: contributor roles. Blog posts can now have contributor roles attached to each author, and this information is shown in the Rogue Scholar and Crossref metadata.'
date: '2025-10-27T18:09:13Z'
lastmod: '2025-11-03T12:39:28Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
- Metadata
keywords:
- Information Systems
doi: 10.53731/9t6xx-kht30
rogueScholarId: nrnjw-gmg19
license: CC-BY-4.0
image: photo-1584297186739-20d617b477b7.jpg
nocite: '@salmonPreparenseParaLanzamiento2025, @belliniMeetingStarsRUniverse2023'
---

This week the [Rogue Scholar](https://rogue-scholar.org) science blog archive has launched a new feature: contributor roles. Blog posts can now have contributor roles attached to each author, and this information is shown in the Rogue Scholar and Crossref metadata.

We have discussed contributor roles for blog posts for several months, in particular with the [rOpenSci](https://ropensci.org/) team. And when the rOpenSci blog launched support for contributor roles [@salmonRecognitionBlogPost2025] two weeks ago, Rogue Scholar finally had blog post metadata with contributor roles. ropensci implemented the following roles, and they are now all picked up by Rogue Scholar:

- Editor (who edited the blog post), e.g. <https://doi.org/10.59350/510pg-zzf58>
- Translator (who translated the blog post), e.g. <https://doi.org/10.59350/b73e6-3wm19>
- Interviewee (who was interviewed for a blog post), e.g. <https://doi.org/10.59350/s8m95-ap410>

The last blog post looks like this in the Rogue Scholar frontend:

![](Bildschirmfoto-2025-10-27-um-17.48.07.png)

In the backend InvenioRDM makes a distinction between authors/creators and contributors, similar to the DataCite data model it is based on. Therefore Rogue Scholar first lists the authors (who can't have a role in DataCite), followed by the contributors (who must have a role, aka *contributorType*).

Crossref metadata support the roles *editor* and *translator*, so this information is passed on during DOI registration, as Rogue Scholar uses Crossref DOIs. Whether these roles are shown in a formatted citation depends on the citation style, and currently this is probably the exception.

At this time neither InvenioRDM (the repository platform powering Rogue Scholar) nor Crossref support multiple contributor roles. Crossref plans to add support for [CrediT](https://credit.niso.org/) contributor roles in 2026, and at this point might add support for multiple roles, which are common in CrediT.

Rogue Scholar and Crossref support other contributor roles currently not used by the ropensci blog, e.g. *reviewer*. And Rogue Scholar will support *CrediT* contributor roles as soon as they are implemented by Crossref.

## Contributor roles in blog feeds

The rOpenSci blogs (in English, Spanish, and French) use [JSON Feed](https://www.jsonfeed.org/version/1.1/) as syndication format, and that is how Rogue Scholar automatically receives content and metadata. JSON Feed supports custom extensions that start with an underscore, e.g.

          "authors": [
            {
              "name": "Maëlle Salmon",
              "url": "https://orcid.org/0000-0002-2815-0399",
              "avatar": "https://ropensci.org/img/team/maelle_salmon.jpg",
              "_roles": ["author"]
            },
            {
              "name": "Steffi LaZerte",
              "url": "https://orcid.org/0000-0002-7690-8360",
              "avatar": "https://github.com/steffilazerte.png",
              "_roles": ["editor"]
            },
            {
              "name": "Yanina Bellini Saibene",
              "url": "https://orcid.org/0000-0002-4522-7466",
              "avatar": "https://github.com/yabellini.png",
              "_roles": ["author"]
            }
          ],

For blogs using Atom feeds, the specification allows mixing in other namespaces that define custom XML elements. For contributor roles we can use the [relators vocabulary](https://id.loc.gov/vocabulary/relators.html) from the Library of Congress that defines the above three roles (edt editor, trl translator, ive interviewee, but also rev reviewer), e.g.

    <feed xmlns="http://www.w3.org/2005/Atom"
          xmlns:mrel="http://id.loc.gov/vocabulary/relators/">
      ...
      <author>
        <name>Maëlle Salmon</name>
        <uri>https://orcid.org/0000-0002-2815-0399</uri>
       </author>
       <author>
         <name>Steffi LaZerte</name>
         <uri>https://orcid.org/0000-0002-7690-8360</uri>
         <mrel:roleTerm valueURI="http://id.loc.gov/vocabulary/relators/edt">edt</mrel:roleTerm>
       </author>
       <author>
         <name>Yanina Bellini Saibene</name>
         <uri>https://orcid.org/0000-0002-4522-7466</uri>
       </author>
       ...
      </feed>

Blogs that provide a JSON API and are database-driven (e.g. WordPress, Blogger, Ghost, or Substack) can be extended if they are open source, e.g. via a WordPress plugin.

## Other uses of contributor roles

Rogue Scholar is a science blog archive, so contributor roles for other types of scholarly content, e.g. datasets or software, are out of scope. The DataCite data model currently doesn't support roles for creators, making it difficult to implement CrediT [@brandAuthorshipAttributionContribution2015], or contributor roles adapted to non-textual content types.

As a science blog archive, Rogue Scholar is not really concerned with research evaluation, and whether contributor roles might help with this work.

Please use [Slack](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA), [email](mailto:info@rogue-scholar.org), [Mastodon](https://wisskomm.social/@rogue_scholar), or [Bluesky](https://bsky.app/profile/rogue-scholar.bsky.social) if you have any questions or comments regarding Rogue Scholar contributor roles.

> [!NOTE]
> Rogue Scholar is a scholarly infrastructure that is free for all authors and readers. You can support Rogue Scholar with a one-time or recurring [donation](https://ko-fi.com/rogue_scholar) or by becoming a sponsor.
