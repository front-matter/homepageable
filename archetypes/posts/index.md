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
# OpenAlex subfields and topics are added by `make openalex-tags` once archived
tags: []
{{- /* A new DOI, not registered yet. */}}
doi: {{ commonmeta.EncodeDOI "10.53731" | strings.TrimPrefix "https://doi.org/" }}
# rogueScholarId: is added by `make rogue-scholar-ids` once archived
license: CC-BY-4.0
# image: cover.png # in this directory
# imageAlt: What the image shows.
# imageCaption: "[Title](https://example.org/source). Creator, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)."
# bibliography: bibliography/{{ .Name }}.json # CSL-JSON, in assets/
# funding: # grants, see readme.md
#   - award:
#       title: Title of the grant
#       number: "12345"
#       uri: https://doi.org/10.1234/grant
#     funder:
#       name: Name of the funder
#       id: https://ror.org/04jsz6e67
# mastodon: false # not shared on Mastodon; or the text to share
draft: true
---
