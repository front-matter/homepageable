---
title: Announcing Commonmeta
description: This week I launched Commonmeta, a new scholarly metadata standard described at https://commonmeta.org. Commonmeta is the result of working on conversion tools for scholarly metadata for many years. One conclusion early on was that these conversions are many-to-many, so it becomes much easier to have an internal format that is the intermediate step for these conversions.
date: '2023-03-09T00:00:00Z'
lastmod: '2025-01-09T22:09:30Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Metadata
- Commonmeta
keywords:
- Information Systems
doi: 10.53731/cp7apdj-jk5f471
rogueScholarId: mbps3-mv665
license: CC-BY-4.0
image: standards_2x.png
---

This week I launched **Commonmeta**, a new scholarly metadata standard described at [https://commonmeta.org](https://commonmeta.org/). Commonmeta is the result of working on conversion tools for scholarly metadata for many years. One conclusion early on was that these conversions are many-to-many, so it becomes much easier to have an internal format that is the intermediate step for these conversions.

Commonmeta is inspired by two initiatives: [Codemeta](https://codemeta.github.io/) and [Commonmark](https://commonmark.org). CodeMeta contributors are creating a minimal metadata schema for science software and code, in JSON and XML. The goal of CodeMeta is to create a concept vocabulary that can be used to standardize the exchange of software metadata across repositories and organizations. Commonmark is a strongly defined, highly compatible specification of Markdown, along with a suite of comprehensive tests to validate Markdown implementations against this specification.

These two specifications not only inspired the name but also the principles of how I want to see Commonmeta operate:

- driven by real-world implementations and not committees
- features that focus on what is common in existing implementations/formats
- a testable specification

The website goes into a little bit more detail about why I didn't pick any the existing standards but instead came up with a new metadata standard. This is a familiar pattern made famous by the XKCD comic shown above.

As I want this to be driven by real-world implementations and not committees, I also in the last few weeks launched [commonmeta-py](https://github.com/front-matter/commonmeta-py), a Python implementation of the standard available on [PyPi](https://pypi.org/project/commonmeta-py/). And in a few months, I hope to have tweaked the [Ruby Gem](https://github.com/front-matter/briard) that I originally wrote a few years ago to support Commonmeta as the internal format.

With testable specification, I mean both a JSON Schema to describe Commonmeta and many, many tests that validate the conversions with real-world data. The JSON Schema is available [here](https://commonmeta.org/schema), and will become stable once it reaches version 1.0. commonmeta-py comes with lots of tests, but I hope to further improve the test coverage.

Please reach out to me if you want to help with Commonmeta, in particular, work on implementations in other languages, such as Javascript, PHP, or Java.
