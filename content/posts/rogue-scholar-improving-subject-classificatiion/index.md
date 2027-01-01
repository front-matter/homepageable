---
title: Rogue Scholar is improving subject classification
description: The Rogue Scholar science blog archive started work on improving the subject classification of blog posts, using an open approach to subject classification developed by CWTS and OpenAlex.
date: '2025-11-26T12:54:18Z'
lastmod: '2025-11-27T00:14:32Z'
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
doi: 10.53731/8gwcz-gv749
rogueScholarId: 7j6p4-7ky11
license: CC-BY-4.0
image: photo-1529488260486-8695a04beaee.jpg
---

The [Rogue Scholar](https://rogue-scholar.org) science blog archive started work on improving the subject classification of blog posts, using an open approach to subject classification [@vaneckOpenApproachClassifying2024] developed by CWTS and OpenAlex.

Based on my previous work [@fennerMakingMostOut2020b] on the importance of subject classification for scholarly works at DataCite, Rogue Scholar launched OECD Fields of Science subject area support for every blog post [@fennerRogueScholarStarts2025d] in February of this year. While this was a good start, there were three significant shortcomings:

- Subject area classification was at the blog level, not individual posts,
- With 48 subject areas, the OECD Fields of Science are too broad for some important use cases,
- Crossref metadata don't (yet) support subject area metadata for individual works.

When submitting a blog to be archived by Rogue Scholar, one of only a few questions I ask blog authors is for the subject area of their blog. While this approach is straightforward, it might be too broad for some use cases, for example, recommending similar posts. There are for example almost 20,000 social science and almost 5,000 computer and information science blog posts in Rogue Scholar.

Using a more granular subject area classification applied to each publication is a major challenge, as can be seen in the major curation effort needed to classify the biomedical literature into Medical Subject Headings ([MeSH](https://www.ncbi.nlm.nih.gov/mesh/)) at PubMed.

For Rogue Scholar, I always envisioned a semi-automated approach based on machine learning and human curation of edge cases. Having the full-text of all blog posts available in machine-readable form makes this possible, but picking the right subject area classification and building a classification workflow from scratch are still major challenges.

The ideal subject area classification is more granular than OECD, covers all scholarly disciplines, is widely used (and documented), and openly available. My main candidate five years ago when I did the subject area work for DataCite was the [Australian and New Zealand Standard Research Classification (ANZSRC) Fields of Research](https://www.abs.gov.au/Ausstats/abs@.nsf/Latestproducts/6BB427AB9696C225CA2574180004463E?opendocument). The CWTS/OpenAlex classification announced last year with about 4500 topics categorized into subfields and fields similar to the OECD Fields of Science is a very attractive alternative, especially since OpenAlex uses it, makes an open API available, and more importantly [makes the pre-trained model available for download](https://huggingface.co/OpenAlex/bert-base-multilingual-cased-finetuned-openalex-topic-classification-title-abstract) with an Apache 2.0 open source license. This makes it straightforward to run the classifier on Rogue Scholar infrastructure and not depend on external APIs with associated costs and rate-limits.

<figure>
<img src="3849275338_dec5fa17a1_k.jpg" />
<figcaption><a href="https://flic.kr/p/6S9xsb">flickr photo by Eva Amsen</a></figcaption>
</figure>

Like many interesting collaborations, a conversation with Nees Jan van Eck from CWTS at a Dagstuhl seminar on [Open Scholarly Information Systems](https://www.dagstuhl.de/en/seminars/seminar-calendar/seminar-details/25381) in September was the trigger for me to finally start the work on using machine learning to classify Rogue Scholar blog posts into subject areas. Two months later I now have a classifier running with the CWTS/OpenAlex model provided via Hugging Face, and integrated into the Rogue Scholar infrastructure.

The next step is validating the classifications and fine-tuning the model. I have to decide if the classifications are correct, which matching score to use as a threshold, and whether providing the full-text is better than using the abstract (OpenAlex uses title and abstract). Some of the additional questions are:

- Does the classifier work well for non-English content?
- Does the classifier sometimes match several topics, e.g. for interdisciplinary research?
- What is the percentage of blog posts not classified correctly and what are their characteristics?

For community validation I wrote an integration into the Rogue Scholar Slack (join via [this link](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA)) using the workflow automation service [n8n](https://n8n.io), also self-hosted on Rogue Scholar infrastructure.

![](Bildschirmfoto-2025-11-26-um-13.19.44.png)

![](Bildschirmfoto-2025-11-26-um-13.24.22.png)

Obviously I don't have the domain knowledge to validate many of the classifications, so I depend on the Rogue Scholar community to help me. I am storing the classifications with each blog post, including an *openalex_validated* boolean field to indicate when the proposed classification was validated (accepted/rejected) by a human.

Once the classifications look good, I can integrate them into the InvenioRDM repository backend that powers Rogue Scholar. Luckily the software is flexible enough to handle any subject area classification via custom vocabularies. As this might also be of interest to other repositories running the InvenioRDM software, I also built an integration into the Inveniosoftware Discord server, testing the classification with a few Zenodo records:

![](Bildschirmfoto-2025-11-26-um-13.37.03.png)

Finally, if this works, it might provide an interesting model for Crossref to provide subject area classification in the metadata schema, something the recently launched Crossref Metadata Advisory Group [@feeneyMetadataAdvisoryGroup2025a] is thinking about.

Please use [Slack](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA), [email](mailto:info@rogue-scholar.org), [Mastodon](https://wisskomm.social/@rogue_scholar), or [Bluesky](https://bsky.app/profile/rogue-scholar.bsky.social) if you have any questions or comments regarding this work, and join the Rogue Scholar Slack if you want to provide feedback on concrete classifications.

> [!NOTE]
> Rogue Scholar is a scholarly infrastructure that is free for all authors and readers. You can support Rogue Scholar with a one-time or recurring [donation](https://ko-fi.com/rogue_scholar), by becoming a sponsor, or soon by becoming a member.
