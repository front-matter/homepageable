---
title: Rogue Scholar is improving subject classification (Version 3)
description: The Rogue Scholar science blog archive has improved the subject classification of blog posts, using an open approach to subject classification developed by CWTS and OpenAlex, and combining this with the widely used OECD Fields of Science.
date: '2026-01-29T09:02:53Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
doi: 10.53731/76vm1-yme44
license: CC-BY-4.0
image: photo-1710828777420-7e415632d428.jpg
nocite: '@re3datateamReviewingSubjectClassification2021'
---

The [Rogue Scholar](https://rogue-scholar.org/) science blog archive has improved the subject classification of blog posts, using an open approach to subject classification [@vaneckOpenApproachClassifying2024] developed by CWTS and OpenAlex, and combining this with the widely used OECD Fields of Science.

> [!NOTE] 💡
> This is ****version 3**** of this blog post with significant changes to the previous version. ****Version 2**** is available at <https://doi.org/10.53731/4pr0j-7pq24>.

## Use cases

Classification of scholarly works into defined subject areas is important for two groups of use cases:

- **Understanding**. Fathom the kind of research topics that are covered in science blogs.
- **Discovery**. Find similar publications to the one you just read via Rogue Scholar.

A good example of the first use case is a study recently published [@ochsner2025_jdoc] by Catharina Ochser and colleagues about scholarly blogs in Germany, and one of the main outcomes was the disciplinary distribution of these blogs:

<figure>
<img src="jd-02-2025-0053001.png" />
<figcaption><strong>Fig. 1</strong> Overlap of disciplines.</figcaption>
</figure>

The majority of the blogs they found were in the humanities and social sciences. One important reason for this is [de.hypotheses](https://de.hypotheses.org/), the German-language version of the large blog portal Hypotheses, offering hosting and other services to humanities and social sciences blogs.

Five years ago in the Make Data Count project [@fennerMakingMostOut2020b], we were interested in the subject classification of research data, as usage of datasets is highly dependent on community size and community standards. One big problem was that the standardized subject classification of datasets was mostly lacking, so we started making this easier for DataCite members: push for the OECD Fields of Science [@oecdFrascatiManual20152015] as the standard subject area vocabulary that can be mapped from other vocabularies, and show the OECD Fields of Science as a facet in the search results of DataCite Search.

The second use case is primarily driven by readers. After reading an interesting science blog post, they might want to read more posts with similar content. Or they have an idea about the content they are looking for, but it is poorly described using keywords. Blogging platforms have long provided this functionality, but have been limited to a single blog and have used old technology, rather than semantic search [@tayWhyEmbeddingVector2025].

## Limitations

Rogue Scholar launched OECD Fields of Science subject area support for every blog post [@fennerRogueScholarStarts2025d] in February of this year. While this was a good start, there were three significant shortcomings:

- Subject area classification was at the blog level, not for individual posts,
- With 48 subject areas, the OECD Fields of Science are too broad for some important use cases,
- Crossref metadata don't support subject area metadata.

When submitting a blog to be archived by Rogue Scholar, one of only a few questions I ask blog authors is for the subject area of their blog using the OECD Fields of Science list. Similar to the subject classification of journals rather than journal articles (which, unfortunately is more often done), this approach has limitations, in particular for multidisciplinary blogs/journals. One prominent example in Rogue Scholar is the *SVPOW* blog, which has been writing about sauropods since October 2007, but also frequently publishes about Open Access [@taylorSSPDebateOpen2024].

The six top-level and 42 second-level subject areas in the OECD Fields of Science are good enough for many high-level questions, such as R&D spending or doctoral students per country and/or over time. But for more fine-grained questions, more granularity in the subject classification is needed. There are for example almost 20,000 social science and almost 5,000 computer and information science blog posts in Rogue Scholar, which give a very broad picture.

Using a more granular subject area classification applied to each publication is a major challenge, as can for example be seen in the major curation effort needed to classify the biomedical literature into Medical Subject Headings ([MeSH](https://www.ncbi.nlm.nih.gov/mesh/)) at PubMed.

The third major limitation is that publishers can't easily distribute subject classification information, as Crossref metadata can't hold that information. DataCite is better in this regard, but unfortunately subject area metadata is still only included in a small fraction of DataCite DOIs.

## Ideas

For Rogue Scholar, I always envisioned a semi-automated approach based on machine learning and human curation of edge cases. Having the full-text of all blog posts available in machine-readable form makes this possible, but picking the right subject area classification and building a classification workflow from scratch are still major challenges.

The ideal subject area classification is more granular than OECD, covers all scholarly disciplines, is widely used (and documented), and openly available. My main candidate five years ago, when I did the subject area work for DataCite, was the [Australian and New Zealand Standard Research Classification (ANZSRC) Fields of Research](https://www.abs.gov.au/Ausstats/abs@.nsf/Latestproducts/6BB427AB9696C225CA2574180004463E?opendocument) with more than 1000 subject areas, and used for example by the repository Figshare. The German Research Foundation (DFG) Subject Areas used by the Registry of Research Data Repositories ([re3data](https://www.re3data.org/)), on the other hand, have some limitations, primarily that they were developed for a different use case - panels for grant evaluation.

The CWTS/OpenAlex classification announced in January 2024 [@vaneckOpenApproachClassifying2024] with about 4500 topics categorized into subfields and fields that map to the All Science Journal Classification ([ASJC](https://service.elsevier.com/app/answers/detail/a_id/12007/supporthub/scopus/)) is a very attractive alternative, especially since OpenAlex uses it, makes an open API available, and more importantly [makes the pre-trained model available for download](https://huggingface.co/OpenAlex/bert-base-multilingual-cased-finetuned-openalex-topic-classification-title-abstract) with an Apache 2.0 open source license. This makes it straightforward to run the classifier on Rogue Scholar infrastructure and not depend on external APIs with associated costs and rate-limits.

In January 2025, OpenAlex [published a blog post](https://blog.openalex.org/openalex-and-nora-collaborate-to-connect-publications-to-the-oecd-ford-taxonomy/) describing the mapping of OpenAlex subfields to the OECD Fields of Science, providing a bridge to the widely used OECD classification.

<figure>
<img src="3849275338_dec5fa17a1_k.jpg" />
<figcaption><a href="https://flic.kr/p/6S9xsb">flickr photo by Eva Amsen</a></figcaption>
</figure>

Like many interesting collaborations, a conversation with Nees Jan van Eck from CWTS at a Dagstuhl seminar on [Open Scholarly Information Systems](https://www.dagstuhl.de/en/seminars/seminar-calendar/seminar-details/25381) in September was the trigger for me to finally start the work on using machine learning to classify Rogue Scholar blog posts into subject areas.

## Implementation

Two months later I now have a classifier running with the CWTS/OpenAlex model provided via Hugging Face, and integrated into the Rogue Scholar infrastructure.

The InvenioRDM repository platform that powers Rogue Scholar has built-in subject classification with the OECD Fields of Science since v6.o released in August 2021 [@nielsenInvenioRDMReachesMajor2021], but this can easily be extended with custom vocabularies. Rogue Scholar now has these four hierarchical OpenAlex vocabularies built in:

<figure>
<img src="subject_areas.png" />
<figcaption><a href="https://help.openalex.org/hc/en-us/articles/24736129405719-Topics">OpenAlex subject areas</a></figcaption>
</figure>

Any InvenioRDM instance can install [these vocabularies in yaml format](https://github.com/front-matter/rogue-scholar/tree/main/app_data/vocabularies) and make them available in the record editor and API, and I will also include them in the [InvenioRDM Starter](https://github.com/front-matter/invenio-rdm-starter) pre-built Docker image.

I have used the subfields (that map to ASJC) to classify all participating blogs, and updated the Rogue Scholar submission form to use the OpenAlex subfields instead of the OECD Fields of Science. Please fill out the [form](https://tally.so/r/nPvNK0) (also linked from the footer of every Rogue Scholar page) if you don't agree with the suggested subfield (multiple subfields are not yet supported).

Rogue Scholar has created [communities for each of the 252 subfields](https://rogue-scholar.org/me/communities?q=&f=type%3Asubject&l=list&p=1&s=10&sort=newest), and has reused existing OECD subject communities where it makes sense. It will take a few weeks before all blog posts are properly sorted into these new OpenAlex subfield communities.

![](sorting-hat.gif)

The OpenAlex classifier is now running in the Rogue Scholar infrastructure and has started classifying using the blog post title and abstract (as the model was trained with this information). After classifying a few hundred blog posts, I found a score of at least **0.25** to be a good cutoff. With lower scores the number of false-positives was too high, whereas with higher scores (e.g. **0.40**) the number of false-negatives was too high. More systematic testing of cutoff scores will follow in a few months, but it is clear that more than half of the classified posts currently have a score that is too low, and false-positives have to be removed. An example of the latter is a post about the Barcelona Declaration on Open Research Information [@hauschkeBarcelonaDeclarationOpen2025] that was classified as topic [Optics and Image Analysis](https://openalex.org/topics/t14320) with a score of **0.40**.

What I found so far is that non-English language posts classify well ([14% are in other languages](https://docs.rogue-scholar.org/dashboard.html)), and that posts that can't be classified are often not *sciency* enough, e.g. they talk about an upcoming webinar or general tools or techniques.

The OpenAlex subfield(s) are then mapped to OECD Fields of Science using the [mapping from OpenAlex](https://blog.openalex.org/openalex-and-nora-collaborate-to-connect-publications-to-the-oecd-ford-taxonomy/) to link Rogue Scholar blog posts to systems using that subject classification.

The subfield of the blog and the topic of the post, together with the corresponding topic subfield(s) and OECD Fields of Science (FOS) are shown in the sidebar of the Rogue Scholar post – again it will take a few weeks to generate this information for all posts.

<figure>
<img src="Bildschirmfoto-2026-01-29-um-09.45.31.png" />
<figcaption>Keywords and subjects for <a href="https://rogue-scholar.org/records/jghjv-61d13">datasafe: Implementing a Dark Archive with InvenioRDM</a></figcaption>
</figure>

The post is also added to the corresponding subfield communities, in the example above [Information Systems](https://rogue-scholar.org/communities/1710) and [Conservation](https://rogue-scholar.org/communities/1206). The community ID corresponds to the OpenAlex subfield ID ([here 1206](https://openalex.org/subfields/1206)), and OpenAlex IDs can also be used in Rogue Scholar Search:

<figure>
<img src="Bildschirmfoto-2026-01-29-um-09.54.25.png" />
<figcaption>Search by <a href="https://rogue-scholar.org/search?q=subfield%3A1206&amp;l=list&amp;p=1&amp;s=10&amp;sort=newest">OpenAlex Subfield</a></figcaption>
</figure>

Similarly you can click on the OECD FOS or Topic in the sidebar to trigger a Rogue Scholar Search by that OECD FOS or OpenAlex Topic, respectively. In the latest version, search results are automatically sorted by publication date rather than best match.

<figure>
<img src="Bildschirmfoto-2026-01-29-um-09.51.30.png" />
<figcaption>Search by <a href="https://rogue-scholar.org/search?q=fos%3A1.2&amp;l=list&amp;p=1&amp;s=10&amp;sort=newest">OECD FOS</a></figcaption>
</figure>

## Next steps

As I mentioned before, the next few months will be spent updating the subject classification data, improving the automatic subject classification, and generally respond to user feedback. I am also happy to share this work – both the OpenAlex subject vocabularies and self-hosted machine learning model – with other InvenioRDM instances.

For community validation I wrote an integration into the Rogue Scholar Slack (join via [this link](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA)) using the workflow automation service [n8n](https://n8n.io/), also self-hosted on Rogue Scholar infrastructure.

![](Bildschirmfoto-2025-11-26-um-13.19.44.png)

![](Bildschirmfoto-2025-11-26-um-13.24.22.png)

As this might also be of interest to other repositories running the InvenioRDM software, I also built a similar integration into the Inveniosoftware Discord server, testing the classification with a few Zenodo records:

![](Bildschirmfoto-2025-11-26-um-13.37.03.png)

As I am using the same metadata and classifier model as OpenAlex, I can compare their classifications – all Rogue Scholar posts should be archived in OpenAlex. The example post **Reinvestigating the reported transition state structure of a concerted triple H-tunneling mechanism** was classified into topic [Chemical Reactions and Isotopes](https://explore.openalex.org/topics/t13561) by both [OpenAlex](https://openalex.org/works?page=1&filter=ids.openalex:w7106274180) and [Rogue Scholar](https://rogue-scholar.org/records/rz8cf-4pp02). Also interesting is a systematic comparison of abstracts and full-text for classifier input, preliminary testing didn't show much difference, and the model was trained with abstracts.

Finally, this approach (OpenAlex subfield and topic classification and pre-trained model made available with an open license) can also work for other Crossref members interested in subject classification, and might convince Crossref to add subject area classification to the metadata schema, something the recently launched Crossref Metadata Advisory Group [@feeneyMetadataAdvisoryGroup2025a] is thinking about.

In 2026 Rogue Scholar will use this new infrastructure to address important use cases around **Understanding** and **Discovery**.

Please use [Slack](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA), [email](mailto:info@rogue-scholar.org), [Mastodon](https://wisskomm.social/@rogue_scholar), or [Bluesky](https://bsky.app/profile/rogue-scholar.bsky.social) if you have any questions or comments regarding this work, and join the Rogue Scholar Slack if you want to provide feedback on concrete classifications.

> [!NOTE]
> Rogue Scholar is a scholarly infrastructure that is free for all authors and readers. You can support Rogue Scholar with a one-time or recurring [donation](https://ko-fi.com/rogue_scholar), by becoming a sponsor, or soon by becoming a member.
