---
title: The Rogue Scholar API now automatically indexes blog posts
description: 'The dedicated API for the Rogue Scholar science blog archive launched two weeks ago. The initial release supported fetching metadata and content from Rogue Scholar. Today this API was updated with important new functionality: parsing of science blog posts and storing the metadata and content in the Rogue Scholar.'
date: '2023-10-24T00:00:00Z'
lastmod: '2025-01-23T17:02:57Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
- Open Infrastructure
doi: 10.53731/qq4a5-6zc45
license: CC-BY-4.0
image: photo-1519358349916-caa235110a80.jpg
nocite: '@fennerRogueScholarHas2023a'
---

The dedicated API for the Rogue Scholar science blog archive [launched two weeks ago](Fenner,%20M.%20(2023).%20Rogue%20Scholar%20has%20an%20API.%20https://doi.org/10.53731/ar11b-5ea39). The initial release supported fetching metadata and content from Rogue Scholar. Today this API was updated with important new functionality: parsing of science blog posts and storing the metadata and content in the Rogue Scholar. This continues the transition from a Javascript [serverless](https://www.serverless.com/) API that is part of the frontend application to a dedicated Python API that can better support long-running and/or complex processes such as constantly (currently every 10 min) fetching new blog posts from 60+ participating blogs and parsing the metadata and content.

The updated API is again available as Open Source software via [PyPi](https://pypi.org/project/rogue-scholar-api/), [GitHub](https://github.com/front-matter/rogue-scholar-api), and Zenodo [@martinfennerFrontmatterRoguescholarapiV0712023]. Installing the API on your computer requires data from the database (Postgres) and search index (Typesense), which both also use Open Source software but need authentication for access. The API is documented via the [Swagger UI](https://api.rogue-scholar.org/docs), and is well-suited to be used in Jupyter notebooks that take advantage of the metadata and content hosted on Rogue Scholar, as of today [9,512](https://api.rogue-scholar.org/posts) science blog posts from [65](https://api.rogue-scholar.org/blogs) participating blogs.

One interesting idea is to write overlay blog posts [@fennerGeneratingOverlayBlog2023a], and [Heinz Pampel](https://orcid.org/0000-0003-3334-2771) did exactly that today when he published a blog post [@pampelOpenAccessWeek2023a] commemorating [Open Access Week 2023](https://www.openaccessweek.org/) (which started Monday with the motto *Community over Commercialization*), referencing several blog posts archived in Rogue Scholar.
