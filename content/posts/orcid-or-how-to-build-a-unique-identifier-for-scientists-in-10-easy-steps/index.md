---
title: ORCID or how to build a unique identifier for scientists in 10 easy steps
description: ORCID stands for <em> <em> Open Researcher and Contributor ID </em> </em> and was announced in early December.
date: '2010-01-03T00:00:00Z'
lastmod: '2022-07-31T07:58:42Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Hannover Medical School
    ror: https://ror.org/00f2yqf98
tags:
- Feature
doi: 10.53731/r294649-6f79289-8cw3k
license: CC-BY-4.0
---

[ORCID](https://web.archive.org/web/20151003022831/http://www.orcid.org/) stands for Open Researcher and Contributor ID and was [announced](https://web.archive.org/web/20151003022831/http://science.thomsonreuters.com/orcid/media/pdf/ORCID_Announcement.pdf) in early December. This blog post tries to summarize some of the problems that have to be solved to develop a unique identifier for scientists.

## 1. Identify the problem

The [Researcher Identification Primer](https://web.archive.org/web/20151003022831/http://www.gen2phen.org/researcher-identification-primer) by the Gen2Phen Knowledge Center lists some of the problems that a unique identifier for scientists tries to solve, including

- Disambiguation of author names in the scientific literature and establishing/validating relationships between authors and publications.
- A solid foundation for permitting and tracking online scientific contributions, such as database submissions, scientific blogging, and community curation efforts.
- Knowledge discovery applications using some or all of the above components.

The Gen2Phen [workshop](https://web.archive.org/web/20151003022831/http://www.gen2phen.org/event/irbw2009-workshop-may-13-14-toronto) co-organized by [Gudmundur Thorisson](https://web.archive.org/web/20151003022831/http://network.nature.com/people/U7739E111/profile) in May 2009 discussed these issues in much more detail. One of several articles talking about the problem of disambiguation of author names (especially Asian author names) appeared in Nature News in [February 2008](https://web.archive.org/web/20151003022831/http://dx.doi.org/10.1038/451766a). A December 2009 Nature [editorial](https://web.archive.org/web/20151003022831/http://dx.doi.org/10.1038/462825a) emphasized that a unique identifier for researchers will be especially valuable to track scientific contributions that are not related to authoring a paper. Phil Bourne and J. Lynne Fink also wrote about this in PLoS Computational Biology in December 2008: [I Am Not a Scientist, I Am a Number](https://web.archive.org/web/20151003022831/http://dx.doi.org/10.1371/journal.pcbi.1000247). A number of tools have tried to solve this problem, but it is not possible to link the researcher identities in the many systems.

## 2. Define what you want to accomplish

[Geoff Bilder](https://web.archive.org/web/20151003022831/http://network.nature.com/people/gbilder/profile) gave a very good introduction to the problem at [Science Online London](https://web.archive.org/web/20151003022831/http://www.scienceonlinelondon.org/) in August and [STM Innovations](https://web.archive.org/web/20151003022831/http://www.stm-assoc.org/event_presentations.php?event_id=19) in December. Both talks were similar, but the latter is available as [video](https://web.archive.org/web/20151003022831/http://river-valley.tv/crossref-contributor-id/) and [PDF](https://web.archive.org/web/20151003022831/http://www.stm-assoc.org/2009_12_04_Innovations_Bilder_CrossRef_Contributor_ID.pdf). He emphasized that ORCID is about Knowledge Discovery and not Access Control, and explained the terminology for subject, identifier, profile, persona and credential. Access Control is a related problem that is sometimes mixed in, but there is no requirement that a unique researcher identifier also has to provide secure access via whatever mechanism ([Open ID](https://web.archive.org/web/20151003022831/http://openid.net/) is one solution to that problem).

## 3. Win support of stakeholders

Founding members of the ORCID initiative can be [found on the ORCID homepage](https://web.archive.org/web/20151003022831/http://science.thomsonreuters.com/orcid/gallery.html) and include publishers, funders, universities, organizations and software companies. A number of important stakeholders are already part of the initiative, support by more funders (besides the Wellcome Trust) and software companies (particularly those that build reference managers or social networking sites for scientists) would be great. Probably the biggest name not on the list is the U.S. National Library of Medicine that runs the PubMed database of biomedical literature (the ORCID members Wellcome Trust and British Library are involved in UK PubMed Central).

## 4. Make decisions about the general design of the system

Some of the design decisions obviously are not set in stone at this stage. One continuing discussion is centralized vs. federated, and it looks like ORCID will be a centralized system similar to the DOI. Geoff Bilder has some [good arguments](https://web.archive.org/web/20151003022831/http://network.nature.com/people/mfenner/blog/2009/02/17/interview-with-geoffrey-bilder) for a centralized system. Another recurring theme is how much control an individual researcher has over his ORCID record. Although external assertion from publishers or funders will certainly be part of ORCID, the individual researcher will have an important role, not only because of privacy concerns, but also because this is the easiest way to fix errors that even the best automated algorithms for author assignment will produce. And it looks as if ORCID will be an extensible system that will for example allow publishers or social networking sites to add functionality they require. The discussion at the STM Innovations meeting in early December touches some of these issues and is [recorded as video](https://web.archive.org/web/20151003022831/http://river-valley.tv/how-researcherid-will-resolve-name-ambiguity-in-the-scholarly-ecosystem/) (after the talk by David Kochalko).

## 5. Pick a name

The name Open Researcher and Contributor ID (ORCID) is obviously a combination of [ResearcherID](https://web.archive.org/web/20151003022831/http://www.researcherid.com/) (Thomson Reuters) and [Contributor ID](https://web.archive.org/web/20151003022831/http://www.stm-assoc.org/2009_12_04_Innovations_Bilder_CrossRef_Contributor_ID.pdf) (CrossRef). I would have preferred a simpler name, but I guess we have to get used to ORCID.

## 6. Build on available tools

ORCID will be based on the ResearcherID software from Thomson Reuters. From what I've seen, the [Open ID](https://web.archive.org/web/20151003022831/http://openid.net/) system will not be a central part of ORCID. But ORCID certainly will be designed to work together with Open ID and other authentication mechanisms. I don't know what Elsevier and the [Scopus Author ID](https://web.archive.org/web/20151003022831/http://www.stm-assoc.org/2009_12_04_Innovations_Weertman_Taking_the_guesswork_out_of_author_searching.pdf) will contribute to ORCID.

## 7. Form an independent organization

In order to be adopted widely, ORCID must be run by an independent organization, and not by a single publisher, software company, research organization or funder. With the experience of [running the DOI system](https://web.archive.org/web/20151003022831/http://network.nature.com/people/mfenner/blog/2009/02/17/interview-with-geoffrey-bilder) to identify digital objects such as scientific papers, CrossRef would be one obvious candidate, but the ORCID founding members have yet to decide on that.

## 8. Secure financing

Starting and maintaining ORCID will obviously cost money. In my little [survey about author identifiers back in April 2009](https://web.archive.org/web/20151003022831/http://network.nature.com/people/mfenner/blog/2009/04/26/a-few-questions-about-author-identifiers-the-answers), the opinions were split about who should pay for this. Journal publishers and database maintainers (referring to such databases as PubMed, Scopus or Web of Science) were the two most common answers. ORCID will make it easier for funding agencies to evaluate scientists and they might therefore also contribute to the system. Individual researchers hopefully will not have to pay for any of this, but their input in time is obviously required.

## 9. Promote ORCID

A Nature [editorial](https://web.archive.org/web/20151003022831/http://dx.doi.org/10.1038/462825a) in December was a good start to promote ORCID to a wider audience. A unique identifier for scientists will only become accepted if widely used. That's why it is important that publishers and funders quickly adopt this service. Software companies that build interesting tools around ORCID are also critical, e.g. integration of ORCID into manuscript submission systems (including the use of ORCID for the peer reviewers) and social networking sites (including of course Nature Network). My experience with the DOI for papers (e.g. the [limited support in PubMed](https://web.archive.org/web/20151003022831/http://network.nature.com/people/mfenner/blog/2009/10/11/thoughts-on-the-pubmed-redesign)) tells me that adoption of ORCID will be a long process.

## 10. Involve individual researchers

Individual researchers currently have no way to get directly involved in ORCID. But some level of involvement is critical for an author identifier to work. The best place is currently probably the [LinkedIn Group](https://web.archive.org/web/20151003022831/http://www.linkedin.com/groups?gid=1807278) Unique Identifiers for Researchers started by [Cameron Neylon](https://web.archive.org/web/20151003022831/http://network.nature.com/people/U42E63119/profile). But I hope we soon see ORCID discussions on Nature Network and other social networking sitess. The best place on Nature Network to discuss ORCID is currently probably the [Scientific Researchers and Web 2.0: Social Not Working?](https://web.archive.org/web/20151003022831/http://network.nature.com/groups/socialnotworking/forum/topics) Forum.
