---
title: Rogue Scholar Newsletter January 2025
description: This is the first issue of a new monthly newsletter from the Rogue Scholar science blog archive. The newsletter will report on new blogs that have joined the platform, important technical updates in Rogue Scholar infrastructure, community updates, and other news relevant to Rogue Scholar users.
date: '2025-01-30T00:00:00Z'
lastmod: '2025-03-29T13:10:33Z'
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
doi: 10.53731/2vcn2-qq962
rogueScholarId: 8jqzr-s9362
license: CC-BY-4.0
image: january_2025.jpeg
nocite: '@wedelThatSaurophaganaxPaper2024'
---

This is the first issue of a new monthly newsletter from the Rogue Scholar [science blog archive](https://rogue-scholar.org). The newsletter will report on new blogs that have joined the platform, important technical updates in Rogue Scholar infrastructure, community updates, and other news relevant to Rogue Scholar users.

## Blogs added to Rogue Scholar

Seven blogs were added in January. These include two Slovenian library blogs, a first blog about pathology, another chemistry blog (bringing the total number of chemistry blogs to five), a digital humanities blog with English and German posts, the blog of the German Infra Wiss Blogs project which studies scholarly infrastructure for science blogs, and the personal blog of long-time collaborator and friend Geoff Bilder. Welcome everybody!

### [BIBLIOBLOG](https://rogue-scholar.org/communities/biblioblog)

O stvareh, ki zanimajo knjižničarje*.\
Humanities, Slovenian.*\
<https://www.biblioblog.si/>

### [André's slide box](https://rogue-scholar.org/communities/justapathologist)

The thoughts and sights of André Lametti — just a pathologist.\
*Medical and health sciences, English.*\
<https://justapa.thologi.st/>

### [Jeremy Monat, PhD](https://rogue-scholar.org/communities/bertiewooster)

Scientific software developer.\
*Chemical sciences, English.*\
<https://bertiewooster.github.io/>

### [Infra Wiss Blogs](https://rogue-scholar.org/communities/infrawissblogs)

*Computer and information sciences,* German.\
<https://infrawissblogs.org/>

### [Louche Cannon](https://rogue-scholar.org/communities/gbilder)

*Computer and information sciences, English.*\
<https://gbilder.com/>

### [DH Lab](https://rogue-scholar.org/communities/dhlab)

Leibniz-Institut für Europäische Geschichte (IEG)*.\
History and archaeology, English.*\
<https://dhlab.hypotheses.org/>

### [LISMob](https://rogue-scholar.org/communities/lismob)

Mobile library and information science.\
*Computer and information sciences, Slovenian.*\
<https://lismob.blogspot.com/>

You can search for all Rogue Scholar blogs (132 as of today) and sort the results by date joined [here](https://rogue-scholar.org/communities/search?q=&f=type%3Ablog&l=list&p=1&s=10&sort=newest).

## Technical Updates

In January, Rogue Scholar received two important technical updates: blogs can now pre-assign DOIs for their posts, and extraction of blog post references has improved.

### Pre-assigning DOIs

Some blogs (nine as of today) participating in Rogue Scholar do their own DOI registration, but for the majority of blogs, Rogue Scholar is doing this for them. The DOIs are generated from a random number and include a checksum, and participating blogs until now had to fetch the DOIs assigned to their posts from the Rogue Scholar API after publication. Starting in January, participating blogs can generate the random DOI string themselves (using a command-line utility) and include the pre-assigned DOI string in their RSS, Atom, or JSON Feed (as blog post **guid/id**). The process is explained in more detail in two recent blogs (1 [@fennerIncludingDOIsRSS2025a], 2 [@fennerPersistentIdentifiersRandom2025]) and the updated [Rogue Scholar documentation](https://docs.rogue-scholar.org/doi.html).

### Improved extraction of references

All Rogue Scholar blog posts are available as full-text documents with an open license ([CC-BY](https://creativecommons.org/licenses/by/4.0/legalcode)). Although references are not included as dedicated fields in the RSS feeds Rogue Scholar uses to automatically collect content and metadata, the full text of posts allows automatic reference extraction. Up until now the automated reference extraction depended on references with links (DOI or URL) and ignored the reference text, typically formatted in one of the many citation styles. This workflow ignored references without a link, and couldn't get detailed metadata from URL links.

Starting in January, Rogue Scholar is using an improved workflow for reference extraction if references are formatted as an HTML list or use the popular **citeproc** library to generate reference lists (e.g. all Quarto blogs). This improves the quality of reference metadata that are used in DOI registration and shown in the Rogue Scholar repository platform:

<figure>
<img src="Bildschirmfoto-2025-01-30-um-19.51.10.png" />
<figcaption>About that <em>Saurophaganax</em> paper. <a href="https://doi.org/10.59350/ffgmk-zjj78">https://doi.org/10.59350/ffgmk-zjj78</a></figcaption>
</figure>

Reference extraction is described in more detail in a recent blog post [@fennerFormattingReferencesBlog2025a] and the updated [Rogue Scholar documentation](https://docs.rogue-scholar.org/references.html).

## Community Updates

Starting with this post Rogue Scholar will send monthly updates via newsletter to report the most important changes that happened in the platform. It is highly recommended that all blogs participating in the Rogue Scholar platform – or people interested in science blogs in general – subscribe to this free newsletter. You can do that [here](https://blog.front-matter.de/subscribe) and this also gives you the ability to comment on blog posts (newsletter or otherwise).

If you have more detailed questions, especially when you just joined Rogue Scholar with your blog, you can as of this week [join the new Rogue Scholar Slack community](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA). This feedback channel is faster than email and allows for group discussions, as multiple bloggers often have the same questions, especially when they just joined.

These two community updates were explained in more detail in a blog post earlier this week [@fennerStartingRogueScholar2025a]. Comments or questions via [email](mailto:info@rogue-scholar.org), [Mastodon](https://wisskomm.social/@rogue_scholar), or [Bluesky](https://bsky.app/profile/rogue-scholar.bsky.social) are of course also always welcomed.

> [!NOTE]
> Rogue Scholar is a scholarly infrastructure that is free for all authors and readers. You can support Rogue Scholar with a one-time or recurring [donation](https://ko-fi.com/rogue_scholar).
