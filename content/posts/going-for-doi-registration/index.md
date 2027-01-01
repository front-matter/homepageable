---
title: Going for DOI registration
description: Starting this week, all DOIs for the Rogue Scholar blog posts are registered and updated using the new commonmeta Go library, replacing the commonmeta Python library. Authors and readers of blogs archived by Rogue Scholar shouldn't notice a difference, but going forward this change will make it easier to manage the DOIs (close to 16K DOIs for currently 93 blogs) registered for Rogue Scholar blog posts.
date: '2024-05-13T00:00:00Z'
lastmod: '2025-01-23T16:46:46Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
- Commonmeta
keywords:
- Information Systems
doi: 10.53731/43qt9-x6p52
rogueScholarId: ssmys-fjq98
license: CC-BY-4.0
image: photo-1566462944611-0b48d868f423.jpg
nocite: '@fennerCommonmetaGrows2024, @Commonmetapy2025'
---

Starting this week, all DOIs for the [Rogue Scholar](https://rogue-scholar.org/) blog posts are registered and updated using the new [commonmeta Go](https://github.com/front-matter/commonmeta) library, replacing the [commonmeta Python](https://pypi.org/project/commonmeta-py/) library. Authors and readers of blogs archived by Rogue Scholar shouldn't notice a difference, but going forward this change will make it easier to manage the DOIs (close to 16K DOIs for currently 93 blogs) registered for Rogue Scholar blog posts.

Since Rogue Scholar launched last year, DOIs and metadata have been registered automatically with Crossref within minutes after blog post publication using a [GitHub Actions](https://docs.github.com/actions) workflow using the [commonmeta](https://docs.commonmeta.org) metadata conversion library at its center. While this workflow has worked well for Rogue Scholar, two aspects could see improvements:

- registering lots of DOIs (e.g. with a new blog joining Rogue Scholar) is a challenge, as the GitHub Actions workflow currently only allows registration of one DOI every 10 min. Updates of existing DOI metadata scale better with currently up to 100 DOI records updated every 10 min,
- updating downstream services (e.g. participating blogs) is complicated, as the integration of GitHub Action outputs is not trivial, and the Crossref API mainly uses email for notifications.

I know for a while now that I have to implement background workers for Rogue Scholar to address these issues. The challenge is to build this without making Rogue Scholar overly complicated. [Celery](https://docs.celeryq.dev/en/stable/index.html) is a popular library for implementing background queues in Python and requires a Redis, RabbitMQ, or AmazonSQS backend. The migration of DOI registration to a Go package allows Rogue Scholar to use one of the available Go packages (e.g. [async](https://github.com/hibiken/asynq) or [faktory](https://contribsys.com/faktory/)) as I want to consolidate more of the Rogue Scholar infrastructure into a single Go package.

Some aspects of this need further exploration, in particular how to automatically updated blog posts when a DOI has been registered. Rogue Scholar offers a workflow for blogs providing an API (e.g. hosted by Wordpress or Ghost) but for blogs run by static site generators (e.g. Hugo, Jekyll, or Quarto) a different workflow is needed.

The commonmeta Go package is also a useful command-line tool for DOI registration. In contrast to Python, Ruby, or Javascript it is available as a [single binary](https://github.com/front-matter/commonmeta/releases) (for Mac, Windows, or Linux) with no external dependencies or the need for a virtual environment. Support for DOI registration with DataCite will be added in a future release. Please reach out to me if you are interested, including other content types besides blog posts, or if you are mainly interested in updating existing metadata.
