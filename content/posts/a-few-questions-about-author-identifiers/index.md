---
title: A few questions about author identifiers
description: The scientific articles we write are uniquely identified by Digital Object Identifiers (DOI). Many people believe that we also need unique identifiers for the authors of those articles. Some of the arguments why author identifiers could be very helpful are found in this interview with Geoffrey Bilder, this Researcher Identification Primer, and this FriendFeed discussion.
date: '2009-04-13T00:00:00Z'
lastmod: '2022-07-31T07:51:37Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Hannover Medical School
    ror: https://ror.org/00f2yqf98
tags:
- Feature
doi: 10.53731/r294649-6f79289-8cw3y
license: CC-BY-4.0
---

The scientific articles we write are uniquely identified by [Digital Object Identifiers](https://web.archive.org/web/20151001190903/http://www.doi.org/) (DOI). Many people believe that we also need unique identifiers for the authors of those articles. Some of the arguments why author identifiers could be very helpful are found in this [interview with Geoffrey Bilder](https://web.archive.org/web/20151001190903/http://network.nature.com/people/mfenner/blog/2009/02/17/interview-with-geoffrey-bilder), this [Researcher Identification Primer](https://web.archive.org/web/20151001190903/http://www.gen2phen.org/researcher-identification/researcher-identification-primer), and this [FriendFeed discussion](https://web.archive.org/web/20151001190903/http://friendfeed.com/e/c1fd00ec-15f9-d894-4ea9-4ffeaac5ae28/A-specialist-OpenID-service-to-provide-unique/). There is also an increasing number of scientific papers on the topic, including:

- [Scientific publishing: Identity crisis](https://web.archive.org/web/20151001190903/http://dx.doi.org/10.1038/451766a) (Nature)
- [What's in a name?](https://web.archive.org/web/20151001190903/http://dx.doi.org/10.1038/embor.2008.217) (EMBO Reports)
- [I Am Not a Scientist, I Am a Number](https://web.archive.org/web/20151001190903/http://dx.doi.org/10.1371/journal.pcbi.1000247) (PLoS Computational Biology)
- [Are you ready to become a number?](https://web.archive.org/web/20151001190903/http://dx.doi.org/10.1126/science.323.5922.1662) (Science)
- [Metadata for the metaconsortium](https://web.archive.org/web/20151001190903/http://dx.doi.org/10.1038/ng0409-383) (Nature Genetics)

Although most people agree that we need author identifiers for scientists, many details of how this should be implemented are not clear. I've listed some of the issues below. If possible, please take a few minutes and answer the questions for yourself in [this poll](https://web.archive.org/web/20151001190903/http://www.polldaddy.com/s/FF71A13C726B335C/).

## 1. What is the purpose of an author identifier for scientists?

- Unique identifier
- Author profile
- Authentication
- Other:

An author identifier should obviously uniquely identify an author. Some people like to add other functions, namely the ability to add a profile (e.g. a web page listing all papers of an author) and authentication. I think that the latter two functions can better be provided by a combination of unique identifier and some of today's tools (see also question \#10).

## 2. What is the best name for an author identifier for scientists?

- [Author ID](https://web.archive.org/web/20151001190903/http://help.scopus.com/robo/projects/schelp/h_autsrch_intro.htm) (Scopus)
- [Researcher ID](https://web.archive.org/web/20151001190903/http://www.researcherid.com/) (Thomson Reuter)
- [Contributor ID](https://web.archive.org/web/20151001190903/http://www.crossref.org/CrossTech/2009/02/an_interview_about_author_ids.html) (CrossRef)
- Digital Author Identifier
- Other:

We need a name for author identifiers. Some of the names above are already associated with an existing (or planned) service. Just pick a name and stick with it.

## 3. The author identifier system should be used for:

- Authors
- Reviewers
- Editors
- Database submitters
- Bloggers
- Commenters
- Other:

I believe that the author identifier system should be applied to all of the above. But it doesn't have to be implemented for all these uses at the same time.

## 4. Who should pay for the author identifier system?

- Journal Publisher
- Blogger
- Database maintainer
- Author
- Other:

Those that gain the most from the author identifier system should pay for it. But because I think that quick adoption of the system is important, I wouldn't make authors pay.

## 5. Should author identifiers be managed by a central organization?

- Yes
- No

I think yes, and for the reasons that Geoffrey Bilder explained in [the interview with me](https://web.archive.org/web/20151001190903/http://network.nature.com/people/mfenner/blog/2009/02/17/interview-with-geoffrey-bilder). In my opinion a distributed system would create too many new problems.

## 6. Which organization should manage author identifiers?

- CrossRef
- U.S. National Library of Medicine
- Other:

The main reason that many people are reluctant to have author identifiers managed by a single institution is that they don't want a single publisher or other commercial entity to control this system. But both CrossRef and the National Library of Medicine have a good track record for implementing publishing standards. I would prefer Crossref, as the National Library of Medicine is only concerned with a subset of papers, i.e. the biomedical literature.

## 7. Should an author identifier system for scientists be based on OpenID?

- Yes
- No

I would say no. OpenID is a distributed system, which is not desirable as discussed in questions \#5 and \#10. And OpenID also handles authentication, something which isn't necessarily required (as discussed in question \#1).

## 8. Should there be one or several author identifier systems?

- One
- Several
- Several with one top system

Similar to the DOI, I want only one unique author identifier. But this one unique identifier can then be linked to several other systems, e.g. an OpenID for authentication or a Nature Network, LinkedIn or Mendeley profile to list all your papers and other contributions.

I hope that enough people also answer these questions in the [poll](https://web.archive.org/web/20151001190903/http://www.polldaddy.com/s/FF71A13C726B335C/) I posted.
