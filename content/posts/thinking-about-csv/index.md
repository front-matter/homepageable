---
title: Thinking about CSV
description: This week some of us from DataCite are attending CSVconf in Berlin, and we are a conference sponsor and co-organizer.
date: '2016-05-04T00:00:00Z'
lastmod: '2023-08-06T12:58:05Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: DataCite
    ror: https://ror.org/04wxnsj81
tags:
- Feature
doi: 10.53731/r79xbr1-97aq74v-ag5ar
license: CC-BY-4.0
image: garden_gnome_berlin.png
---

This week some of us from DataCite are attending [CSVconf](http://csvconf.com/) in Berlin, and we are a conference sponsor and co-organizer.

> csv,conf is a non-profit community conference run by some folks who really love data and sharing knowledge. If you are as passionate about data and the application it has to society as us then you should join us in Berlin!

One important reason we are at CSVconf is that providing persistent identifiers and starndard metadata for research data, which in most cases are stored in tabular data formats such as CSV, is central to what DataCite is doing. And while DataCite provides a searchable index of metadata for these datasets, getting the metadata into the index is not as frictionless as one would hope.

The presentations and informal discussions at the conference have been very valuable and entertaining so far, and we still have most of the second day ahead. My personal highlight from the first day: [Richard Smith-Unna](https://twitter.com/blahah404) talking about ****Easy, massive-scale reuse of scientific outputs****.

One topic that I have been thinking about the past two days is how to add metadata to CSV files while keeping the simplicity of the format. This is important for DataCite, as we want to make the process of registering datasets with metadata painless, and for individual researchers and small research groups the process should be as simple as possible. Two groups have done great work in this area and Jeni Tennison and Dan Fowler gave presentations about their work at CSVconf:

- ****Jeni Tennison****: Making CSV part of the web, describing the work of the [CSV on the Web](https://www.w3.org/2013/csvw/wiki/Main_Page) W3C working group
- ****Dan Fowler****: Data Packages and Frictionless Data for Research, talking about the work Open Knowledge has done on defining [data packages](https://frictionlessdata.io/data-packages/)

Both groups use a JSON file to describe the metadata of an associated CSV file. While it is a straightforward process, it still feels as if we are leaving the simplicity of the CSV format. And when we generate a JSON file to describe the metadata, we might as well convert the CSV into JSON and put the metadata into the same file.

Back in September [@fennerUsingYAMLFrontmatter2015b] I wrote about a different approach: adding the metadata directly to the CSV file. The following slides summarize this work:

<div class="iframe">

<div id="player" class="slides" data-referer="" data-host="">

<div class="sd-player state-initial js-sd-player" data-start-slide="0" data-url="https://speakerdeck.com/mfenner/csvy-csv-reimagined" data-title="CSVY –  CSV reimagined" data-ratio="1.3333333333333333">

<div class="sd-player-title">

<div class="sd-player-avatar">

<a href="https://speakerdeck.com/mfenner" target="_parent" aria-label="SpeakerDeck profile page for Martin Fenner"><img src="https://secure.gravatar.com/avatar/8adea77ad740876f5cb832f92d49f08d?s=47" class="avatar" loading="eager" width="47" height="47" alt="Avatar for Martin Fenner" /></a>

</div>

<div class="sd-player-title-name">

<a href="https://speakerdeck.com/mfenner/csvy-csv-reimagined" class="sd-player-title-link" target="_parent">CSVY – CSV reimagined</a>

</div>

<div class="sd-player-title-author">

by <a href="https://speakerdeck.com/mfenner" class="sd-player-title-link" target="_parent">Martin Fenner</a>

</div>

<div class="sd-player-title-mark">

<a href="https://speakerdeck.com/" target="_parent" aria-label="SpeakerDeck Homepage"><img src="https://d1eu30co0ohy4w.cloudfront.net/assets/mark-white-41700310452736da9ce324afd4ddcd67a6ac735a3dbf86f6a16778567b0fce75.svg" alt="Speaker Deck" /></a>

</div>

</div>

<div id="sd-player-links" class="sd-player-links">

</div>

<div class="sd-player-link-badge-container">

<span class="sd-player-link-badge-icon"> <img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiBpY29uLWxpbmstNDVkZWcgaWNvbi1iYWRnZSI+PHVzZSB4bGluazpocmVmPSIvaWNvbnMvaWNvbnMuc3ZnP3Y9MjAyNi0xMS0wNSNpY29uLWxpbmstNDVkZWciIC8+PC9zdmc+" class="icon icon-link-45deg icon-badge" /> </span> <span class="sd-player-link-badge-count js-sd-player-link-badge-count position-absolute top-0 start-100 translate-middle badge rounded-pill bg-danger"></span>

</div>

<div class="sd-player-link-modal js-sd-player-link-modal" hidden="">

<div class="sd-player-link-modal-overlay js-sd-player-link-modal-overlay">

</div>

<div class="sd-player-link-modal-content">

×

<div class="sd-player-link-modal-input-group">

</div>

<div class="sd-player-link-modal-buttons">

Copy

Open

</div>

</div>

</div>

<div class="sd-player-controls">

<div class="sd-player-controls-wrapper">

<img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiBpY29uLWNoZXZyb24tbGVmdCBpY29uLXBsYXllciI+PHVzZSB4bGluazpocmVmPSIvaWNvbnMvaWNvbnMuc3ZnP3Y9MjAyNi0xMS0wNSNpY29uLWNoZXZyb24tbGVmdCIgLz48L3N2Zz4=" class="icon icon-chevron-left icon-player" />

<img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiBpY29uLWNoZXZyb24tcmlnaHQgaWNvbi1wbGF5ZXIiPjx1c2UgeGxpbms6aHJlZj0iL2ljb25zL2ljb25zLnN2Zz92PTIwMjYtMTEtMDUjaWNvbi1jaGV2cm9uLXJpZ2h0IiAvPjwvc3ZnPg==" class="icon icon-chevron-right icon-player" />

</div>

<div class="sd-player-spacer">

</div>

<div class="sd-player-controls-wrapper">

<img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiBpY29uLXNoYXJlLWZvcndhcmQgaWNvbi1wbGF5ZXIiPjx1c2UgeGxpbms6aHJlZj0iL2ljb25zL2ljb25zLnN2Zz92PTIwMjYtMTEtMDUjaWNvbi1zaGFyZS1mb3J3YXJkIiAvPjwvc3ZnPg==" class="icon icon-share-forward icon-player" />

<img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiBpY29uLWZ1bGxzY3JlZW4gaWNvbi1wbGF5ZXIgc2QtcGxheWVyLWVuYWJsZS1mdWxsc2NyZWVuIj48dXNlIHhsaW5rOmhyZWY9Ii9pY29ucy9pY29ucy5zdmc/dj0yMDI2LTExLTA1I2ljb24tZnVsbHNjcmVlbiIgLz48L3N2Zz4=" class="icon icon-fullscreen icon-player sd-player-enable-fullscreen" /> <img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiBpY29uLWZ1bGxzY3JlZW4gaWNvbi1wbGF5ZXIgc2QtcGxheWVyLWRpc2FibGUtZnVsbHNjcmVlbiI+PHVzZSB4bGluazpocmVmPSIvaWNvbnMvaWNvbnMuc3ZnP3Y9MjAyNi0xMS0wNSNpY29uLWZ1bGxzY3JlZW4iIC8+PC9zdmc+" class="icon icon-fullscreen icon-player sd-player-disable-fullscreen" />

</div>

</div>

<div class="current-slide-note" hidden="">

</div>

<div class="sd-player-scrubber js-sd-player-scrubber">

<div class="sd-player-scrubber-bar">

<div class="sd-player-scrubber-progress js-sd-player-scrubber-progress">

</div>

</div>

</div>

<div class="sd-player-preview js-sd-player-preview">

</div>

<div class="sd-player-share-menu" hidden="">

<div class="sd-player-share-menu-overlay js-sd-player-share-close">

</div>

<div class="sd-player-share-menu-container">

<div class="sd-player-share-menu-header">

Share

<img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiBpY29uLXggIj48dXNlIHhsaW5rOmhyZWY9Ii9pY29ucy9pY29ucy5zdmc/dj0yMDI2LTExLTA1I2ljb24teCIgLz48L3N2Zz4=" class="icon icon-x" />

</div>

<div class="sd-player-share-menu-section js-sd-player-share-social-section">

<div class="sd-player-share-menu-social" data-talk-title="CSVY –  CSV reimagined" data-facebook-app-id="1428152667543587">

<img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiBpY29uLXR3aXR0ZXIteCAiPjx1c2UgeGxpbms6aHJlZj0iL2ljb25zL2ljb25zLnN2Zz92PTIwMjYtMTEtMDUjaWNvbi10d2l0dGVyLXgiIC8+PC9zdmc+" class="icon icon-twitter-x" />

<img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiBpY29uLWxpbmtlZGluICI+PHVzZSB4bGluazpocmVmPSIvaWNvbnMvaWNvbnMuc3ZnP3Y9MjAyNi0xMS0wNSNpY29uLWxpbmtlZGluIiAvPjwvc3ZnPg==" class="icon icon-linkedin" />

<img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiBpY29uLWZhY2Vib29rICI+PHVzZSB4bGluazpocmVmPSIvaWNvbnMvaWNvbnMuc3ZnP3Y9MjAyNi0xMS0wNSNpY29uLWZhY2Vib29rIiAvPjwvc3ZnPg==" class="icon icon-facebook" />

<img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiBpY29uLWJsdWVza3kgIj48dXNlIHhsaW5rOmhyZWY9Ii9pY29ucy9pY29ucy5zdmc/dj0yMDI2LTExLTA1I2ljb24tYmx1ZXNreSIgLz48L3N2Zz4=" class="icon icon-bluesky" />

<img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiBpY29uLXJlZGRpdCAiPjx1c2UgeGxpbms6aHJlZj0iL2ljb25zL2ljb25zLnN2Zz92PTIwMjYtMTEtMDUjaWNvbi1yZWRkaXQiIC8+PC9zdmc+" class="icon icon-reddit" />

<img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiBpY29uLXdoYXRzYXBwICI+PHVzZSB4bGluazpocmVmPSIvaWNvbnMvaWNvbnMuc3ZnP3Y9MjAyNi0xMS0wNSNpY29uLXdoYXRzYXBwIiAvPjwvc3ZnPg==" class="icon icon-whatsapp" />

<img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiBpY29uLWxpbmUgIj48dXNlIHhsaW5rOmhyZWY9Ii9pY29ucy9pY29ucy5zdmc/dj0yMDI2LTExLTA1I2ljb24tbGluZSIgLz48L3N2Zz4=" class="icon icon-line" />

<img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiBpY29uLWVudmVsb3BlICI+PHVzZSB4bGluazpocmVmPSIvaWNvbnMvaWNvbnMuc3ZnP3Y9MjAyNi0xMS0wNSNpY29uLWVudmVsb3BlIiAvPjwvc3ZnPg==" class="icon icon-envelope" />

<img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiBpY29uLWJveC1hcnJvdy11cCAiPjx1c2UgeGxpbms6aHJlZj0iL2ljb25zL2ljb25zLnN2Zz92PTIwMjYtMTEtMDUjaWNvbi1ib3gtYXJyb3ctdXAiIC8+PC9zdmc+" class="icon icon-box-arrow-up" />

</div>

</div>

<div class="sd-player-share-menu-section">

<div class="sd-player-share-menu-embed-label">

Embed

</div>

<div class="sd-player-share-menu-embed-buttons">

Copy iframe code

Copy JS code

</div>

</div>

<div class="sd-player-share-menu-section">

<div class="sd-player-share-menu-url-row sd-player-share-menu-copy-link-lower">

Copy link

</div>

Start on current slide

</div>

</div>

</div>

<div class="sd-player-presenter">

<div class="sd-player-presenter-container js-sd-player-presenter">

<div class="sd-player-slide sd-player-presenter-previous js-sd-player-previous-slide">

</div>

<div class="sd-player-slide sd-player-presenter-current js-sd-player-current-slide">

</div>

<div class="sd-player-slide sd-player-presenter-next js-sd-player-next-slide">

</div>

</div>

</div>

<div class="sd-player-slides js-sd-player-slides">

<div class="sd-player-slide js-sd-slide" data-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/slide_0.jpg?6232802" data-preview-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/preview_slide_0.jpg?6232802" data-slide-note="" data-links="[]">

<div class="sd-player-slides--content visually-hidden">

# Slide 1

## Slide 1 text

<div class="sd-player-slides--text">

CSVY – CSV reimagined Martin Fenner DataCite Technical Director http://orcid.org/0000-0003-1419-2405 

</div>

</div>

</div>

<div class="sd-player-slide js-sd-slide" data-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/slide_1.jpg?6232803" data-preview-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/preview_slide_1.jpg?6232803" data-slide-note="" data-links="[]">

<div class="sd-player-slides--content visually-hidden">

# Slide 2

## Slide 2 text

<div class="sd-player-slides--text">

What we like about CSV simple ubiquitous human-readable machine-readable 

</div>

</div>

</div>

<div class="sd-player-slide js-sd-slide" data-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/slide_2.jpg?6232804" data-preview-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/preview_slide_2.jpg?6232804" data-slide-note="" data-links="[]">

<div class="sd-player-slides--content visually-hidden">

# Slide 3

## Slide 3 text

<div class="sd-player-slides--text">

What we don’t like about CSV ambiguous incomplete simple 

</div>

</div>

</div>

<div class="sd-player-slide js-sd-slide" data-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/slide_3.jpg?6232805" data-preview-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/preview_slide_3.jpg?6232805" data-slide-note="" data-links="[]">

<div class="sd-player-slides--content visually-hidden">

# Slide 4

## Slide 4 text

<div class="sd-player-slides--text">

CSV is ambiguous RFC 4180 closest to ofﬁcial standard, but in practice different usage of charset header delimiter quoting comments skip lines 

</div>

</div>

</div>

<div class="sd-player-slide js-sd-slide" data-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/slide_4.jpg?6232806" data-preview-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/preview_slide_4.jpg?6232806" data-slide-note="" data-links="[]">

<div class="sd-player-slides--content visually-hidden">

# Slide 5

## Slide 5 text

<div class="sd-player-slides--text">

Given the widespread use ambiguous CSV, any attempt of deﬁning CSV might come to late It might be easier to give that clearly deﬁned CSV a different name 

</div>

</div>

</div>

<div class="sd-player-slide js-sd-slide" data-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/slide_5.jpg?6232807" data-preview-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/preview_slide_5.jpg?6232807" data-slide-note="" data-links="[]">

<div class="sd-player-slides--content visually-hidden">

# Slide 6

## Slide 6 text

<div class="sd-player-slides--text">

CSV is incomplete day,high,low Monday,19,6 Tuesday,17,7 Wednesday,14,5 Thursday,18,7 Friday,22,10 Saturday,22,10 Sunday,22,13 

</div>

</div>

</div>

<div class="sd-player-slide js-sd-slide" data-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/slide_6.jpg?6232808" data-preview-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/preview_slide_6.jpg?6232808" data-slide-note="" data-links="[]">

<div class="sd-player-slides--content visually-hidden">

# Slide 7

## Slide 7 text

<div class="sd-player-slides--text">

Adding metadata to CSV comments skip lines YAML header 

</div>

</div>

</div>

<div class="sd-player-slide js-sd-slide" data-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/slide_7.jpg?6232809" data-preview-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/preview_slide_7.jpg?6232809" data-slide-note="" data-links="[]">

<div class="sd-player-slides--content visually-hidden">

# Slide 8

## Slide 8 text

<div class="sd-player-slides--text">

Even minimal metadata would help --- title: High and low temperatures in Berlin the week starting May 2nd, 2016 --- day,high,low Monday,19,6 Tuesday,17,7 Wednesday,14,5 Thursday,18,7 

</div>

</div>

</div>

<div class="sd-player-slide js-sd-slide" data-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/slide_8.jpg?6232810" data-preview-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/preview_slide_8.jpg?6232810" data-slide-note="" data-links="[]">

<div class="sd-player-slides--content visually-hidden">

# Slide 9

## Slide 9 text

<div class="sd-player-slides--text">

Also deﬁne columns --- title: High and low temperatures in Berlin the week starting May 2nd, 2016 fields: - name: high title: High temperature in °C type: integer --- day,high,low Monday,19,6 Tuesday,17,7 Wednesday,14,5 

</div>

</div>

</div>

<div class="sd-player-slide js-sd-slide" data-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/slide_9.jpg?6232811" data-preview-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/preview_slide_9.jpg?6232811" data-slide-note="" data-links="[]">

<div class="sd-player-slides--content visually-hidden">

# Slide 10

## Slide 10 text

<div class="sd-player-slides--text">

Another example 2016-02-01,10.1016/0024-3205(78)90267-9,Brazil,Ivaí,-25.007219,-50.8575274 2016-02-01,10.1016/j.microc.2010.09.010,India,Ahmedabad ,23.022505,72.5713621 2016-02-01,10.1016/S0304-3932(96)01281-0,France,Paris,48.856614,2.3522219 2016-02-01,10.1039/C4PY01449A,United States,Dallas,32.7766642,-96.7969879 2016-02-01,10.1002/ejlt.200800064,Brazil,Aracaju,-10.9472468,-37.0730823 2016-02-01,10.1053/j.ackd.2011.09.003,Greece,Athina ,37.983917,23.7293599 2016-02-01,10.1016/j.jhazmat.2010.04.061,Algeria,N/A,24.0982893,3.743509 2016-02-01,10.1109/PowerEng.2015.7266364,Iran,Tiran, 32.7014728,51.1559259 2016-02-01,10.1039/C3TA15373H,Turkey,N/A,38.4336547,27.19191 2016-02-01,10.1016/j.jclepro.2012.01.003,Tunisia,Tunis,36.7997069,10.1675245 

</div>

</div>

</div>

<div class="sd-player-slide js-sd-slide" data-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/slide_10.jpg?6232812" data-preview-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/preview_slide_10.jpg?6232812" data-slide-note="" data-links="[]">

<div class="sd-player-slides--content visually-hidden">

# Slide 11

## Slide 11 text

<div class="sd-player-slides--text">

Another example --- id: http://doi.org/10.5061/dryad.q447c/1 title: Sci-Hub download data date: 2016-04-28 author: - Alexandra Elbaklan - John Bohannon publisher: Dryad Digital Repository fields: - name: city type: string required: false --- date,doi,country,city,lat,lon 2016-02-01,10.1016/0024-3205(78)90267-9,Brazil,Ivaí,-25.007219,-50.8575274 2016-02-01,10.1016/j.microc.2010.09.010,India,Ahmedabad ,23.022505,72.5713621 2016-02-01,10.1016/S0304-3932(96)01281-0,France,Paris,48.856614,2.3522219 2016-02-01,10.1039/C4PY01449A,United States,Dallas,32.7766642,-96.7969879 2016-02-01,10.1002/ejlt.200800064,Brazil,Aracaju,-10.9472468,-37.0730823 2016-02-01,10.1053/j.ackd.2011.09.003,Greece,Athina ,37.983917,23.7293599 2016-02-01,10.1016/j.jhazmat.2010.04.061,Algeria,N/A,24.0982893,3.743509 2016-02-01,10.1109/PowerEng.2015.7266364,Iran,Tiran,32.7014728,51.1559259 2016-02-01,10.1039/C3TA15373H,Turkey,N/A,38.4336547,27.19191 2016-02-01,10.1016/j.jclepro.2012.01.003,Tunisia,Tunis,36.7997069,10.1675245 

</div>

</div>

</div>

<div class="sd-player-slide js-sd-slide" data-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/slide_11.jpg?6232813" data-preview-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/preview_slide_11.jpg?6232813" data-slide-note="" data-links="[]">

<div class="sd-player-slides--content visually-hidden">

# Slide 12

## Slide 12 text

<div class="sd-player-slides--text">

Convert to Data Package { "id": "http://doi.org/10.5061/dryad.q447c/1", "title": "Sci-Hub download data", "author": \[ { "name": "Alexandra Elbaklan" }, { "name": "John Bohannon" } \], "date": "2016-04-28", "publisher": "Dryad Digital Repository", "resources": { "schema": { "fields": { "name": "city", "type": "string", "required": false } } } } 

</div>

</div>

</div>

<div class="sd-player-slide js-sd-slide" data-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/slide_12.jpg?6232814" data-preview-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/preview_slide_12.jpg?6232814" data-slide-note="" data-links="[]">

<div class="sd-player-slides--content visually-hidden">

# Slide 13

## Slide 13 text

<div class="sd-player-slides--text">

Convert to csvw HTTP/1.1 200 OK Content-Type: text/tab-separated-values ... Link: ; rel="describedBy"; type="application/ csvm+json" 

</div>

</div>

</div>

<div class="sd-player-slide js-sd-slide" data-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/slide_13.jpg?6232815" data-preview-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/preview_slide_13.jpg?6232815" data-slide-note="" data-links="[]">

<div class="sd-player-slides--content visually-hidden">

# Slide 14

## Slide 14 text

<div class="sd-player-slides--text">

Does this pattern look familiar? CommonMark 

</div>

</div>

</div>

<div class="sd-player-slide js-sd-slide" data-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/slide_14.jpg?6232816" data-preview-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/preview_slide_14.jpg?6232816" data-slide-note="" data-links="[]">

<div class="sd-player-slides--content visually-hidden">

# Slide 15

## Slide 15 text

<div class="sd-player-slides--text">

Tables in CommonMark could use CSVY csv,conf is a non-profit community conference run by some folks who really love data and sharing knowledge. ,,, id,name,title rsmithunna,Richard Smith-Unna,"Easy, massive-scale reuse of scientific outputs" amoser,Aurelia Moser,"This is Not a Map: Building Interactive Maps with CSVs, Creative Themes, and Curious Geometries" tdoehman,Till Doehmen,There and back again - Automatic detection and conversion of logical table structures ,,, \### Big and small 

</div>

</div>

</div>

<div class="sd-player-slide js-sd-slide" data-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/slide_15.jpg?6232817" data-preview-url="https://files.speakerdeck.com/presentations/0485d6ed325144bcb155f771e6bfd842/preview_slide_15.jpg?6232817" data-slide-note="" data-links="[]">

<div class="sd-player-slides--content visually-hidden">

# Slide 16

## Slide 16 text

<div class="sd-player-slides--text">

CSV is simple Sometimes CSV is not the best format CSVY will not work for all CSV ﬁles 

</div>

</div>

</div>

</div>

</div>

</div>

</div>

CSVY uses a [YAML header](https://jekyllrb.com/docs/frontmatter/) for the metadata. This keeps the CSV file human readable, and is extensible to add even complex metadata. The downside is of course that it breaks the CSV format, but many CSV parsers support comments and can skip lines at the beginning of a file. Implementing CSVY support would thus only be a small step, and should be backwards compatible in many cases. You can for example use Excel to open these files, of course not parsing the metadata in the YAML header.

The beauty of this approach from a DataCite perspective is that we can now build a workflow where sending a single CSVY file to an appropriate API is all that is needed to deposit a CSV file into a data repository, and register a DOI with metadata for it.

There are obviously synergies with [CommonMark](http://commonmark.org/), *a strongly defined, highly compatible specification of Markdown*. Markdown is a lightweight markup format for text documents, similar to CSV being a lightweight format for data. Tables is one of the things in markdown that are not really lightweight, and CommonMark doesn't (yet) include a syntax for table formatting. We could use CSVY to make tables really simple in markdown. The metadata for the table can be added to the YAML header (something that is commonly used for markdown documents), and the CSV can be added directly to the markdown file. I use `,,,` to indicate that this is a table.

    ,,,CSVconf Speakers
    id,name,title
    rsmithunna,Richard Smith-Unna,"Easy, massive-scale reuse of scientific outputs"
    amoser,Aurelia Moser,"This is Not a Map: Building Interactive Maps with CSVs, Creative Themes, and Curious Geometries"
    tdoehman,Till Doehmen,There and back again - Automatic detection and conversion of logical table structures
    ,,,

Alternatively we might want to read in the CSV from an external file, using a tag that could look like this:

    ,[CSVconf Speakers](/_data/speakers.csvy)

CSVY is compatible with [CSV on the Web](https://www.w3.org/2013/csvw/wiki/Main_Page) and [data packages](https://frictionlessdata.io/specs/data-package/) described above as it should be easy to convert the CSVY file with YAML header into a CSV file and JSON file with the metadata, and then host the two files on the web using the CSV on the Web recommendations.

CSVY is not meant to cover all use cases for CSV files, but should be useful to many people working with CSV. The critical factor is of course tool support in languages that commonly are used to work with CSV files, e.g. Python, R, and Javascript. I learned today that the [rio package for R](https://cran.r-project.org/web/packages/rio/index.html) is supporting CSVY, so that is a great start. For more information about CSVY go to [http://csvy.org](http://csvy.org/).

*This blog post was originally published [@fennerThinkingCSV2016b] on the DataCite Blog.*

## References

Fenner M. Using YAML Frontmatter with CSV. Published online September 3, 2015. doi:10.53731/r79tfth-97aq74v-ag53f [@fennerUsingYAMLFrontmatter2015b]
