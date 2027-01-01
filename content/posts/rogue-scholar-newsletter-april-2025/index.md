---
title: Rogue Scholar Newsletter April 2025
description: This is the April issue of the monthly newsletter from the Rogue Scholar science blog archive. The newsletter reports on new blogs that have joined the platform, important technical updates in Rogue Scholar infrastructure, community updates, and other news relevant to Rogue Scholar users.
date: '2025-04-30T00:00:00Z'
lastmod: '2025-04-30T19:24:19Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
keywords:
- Information Systems
doi: 10.53731/70w29-6n384
rogueScholarId: mq810-3e949
license: CC-BY-4.0
image: photo-1610893876081-1e7c076a30c3.jpg
---

This is the April issue of the monthly newsletter from the Rogue Scholar [science blog archive](https://rogue-scholar.org/). The newsletter reports on new blogs that have joined the platform, important technical updates in Rogue Scholar infrastructure, community updates, and other news relevant to Rogue Scholar users.

## Blogs added to Rogue Scholar

Nine blogs from six different subject areas were added in April. Welcome everybody! More information about some of the blogs added will follow in the coming weeks.

### [Open Access News](https://rogue-scholar.org/communities/oan)

*Social science, English.*\
<https://legacy.earlham.edu/~peters/fos/fosblog.html>

### [Crossref Blog](https://rogue-scholar.org/communities/crossref)

*Computer and information sciences, English.*\
<https://www.crossref.org/blog/>

### [Open Bioinformatics Foundation](https://rogue-scholar.org/communities/obf)

*Biological sciences, English.*\
<https://www.open-bio.org/>

### [Research Organization Registry (ROR)](https://rogue-scholar.org/communities/ror)

*Computer and information sciences, English.*\
<https://ror.org/blog/>

### [Netzwerk Fluchtforschung](https://rogue-scholar.org/communities/fluchtforschung)

*Social science, German.*\
<https://fluchtforschung.net/de/blog/>

### [kfitz](https://rogue-scholar.org/communities/kfitz)

*Humanities, English.*\
<https://kfitz.info/>

### [Jachère Journal](https://rogue-scholar.org/communities/jache)

*Other humanities, English.*\
<https://jache.re/>

### [Appalachianhistorian.org](https://rogue-scholar.org/communities/appalachianhistorian)

*History and archaeology, English.*\
<https://appalachianhistorian.org/>

### [Bauhinia Genome](https://rogue-scholar.org/communities/bauhiniagenome)

*Biological sciences, English.*\
<http://bauhiniagenome.hk/>

## Technical Updates

Since April 15, Rogue Scholar has shown the full-text of all blog posts in the web interface [@fennerRogueScholarAdds2025], after making the full-text available via API since the service's launch.

![](Bildschirmfoto-2025-04-30-um-18.55.54.png)

The full-text continues to be included in Rogue Scholar full-text search, allowing readers to find terms not in the metadata, e.g. [National Miners Union](https://rogue-scholar.org/search?q=content%3A%22National%20Miners%20Union%22&l=list&p=1&s=10&sort=bestmatch) in this example from a post published today.

On April 14, I enabled Rogue Scholar web analytics using the Plausible Analytics platform. The platform collects no personally identifiable information and the data are available via a [public dashboard](https://plausible.io/rogue-scholar.org):

<figure>
<img src="Bildschirmfoto-2025-04-30-um-21.09.27.png" />
<figcaption>Public Plausible Analytics dashboard</figcaption>
</figure>

It is too early to take a deeper dive into the data, including how the traffic to Rogue Scholar compares to the traffic to participating blogs. Both this blog and the [Upstream blog](https://upstream.force11.org) also use the Plausible Analytics platform, so in a few months that comparison can take place.

DOI registration has become easier for WordPress blogs, as the DOI is now automatically generated from the blog identifier and the **post_id** [@fennerDOIRegistrationWorkflow], e.g. <https://doi.org/10.59350/fluchtforschung.14743> for the post with the **post_id** <https://fluchtforschung.net/?p=14743>. This makes it easier for blogs to display the DOI for each post, as the information is available before publication. This functionality is available to new WordPress blogs and early adopters now, and becomes the standard setting for Wordpress blogs on May 15.

Blogs using static site generators (Hugo, Jekyll, Quarto, etc.) have similar functionality since January. Going forward I will add the same pre-registration functionality to the blogging platforms currently missing, e.g. Blogger or Substack.

### Community Update

The [Rogue Scholar Advisory Board](https://rogue-scholar.org/board) met virtually on April 16. A summary of the discussions and advice will be posted as a blog post in the coming weeks.

The small but growing Rogue Scholar Slack community continues to have interesting conversations that are difficult or impossible over social media or email.

Please use [Slack](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA), [email](mailto:info@rogue-scholar.org), [Mastodon](https://wisskomm.social/@rogue_scholar), or [Bluesky](https://bsky.app/profile/rogue-scholar.bsky.social) if you have any questions or comments regarding this monthly newsletter.

> [!NOTE]
> Rogue Scholar is a scholarly infrastructure that is free for all authors and readers. You can support Rogue Scholar with a one-time or recurring [donation](https://ko-fi.com/rogue_scholar) or by becoming a sponsor.
