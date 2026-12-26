---
title: {{ replace .Name "-" " " | title }}
description:
date: {{ .Date }}
authors:
  # As in Quarto: url is the author's page, orcid the bare ORCID.
  - name: Martin Fenner
    url: https://front-matter.de/mfenner/
    orcid: 0000-0003-1419-2405
    affiliations:
      - name: Front Matter
tags: []
# image: cover.png # in this directory
# bibliography: bibliography/{{ .Name }}.json # CSL-JSON, in assets/
draft: true
---
