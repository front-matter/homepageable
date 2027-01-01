---
title: Improved PDF-formatted Rogue Scholar blog posts
description: On Monday the Rogue Scholar science blog archive launched the export of blog posts in PDF and other formats. Over the last few days I have been busy improving the PDF output, and today I am releasing a new version, available for all the more than 13K science blog posts archived by Rogue Scholar.
date: '2024-01-12T00:00:00Z'
lastmod: '2025-01-23T16:57:11Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Feature
- Rogue Scholar
keywords:
- Information Systems
doi: 10.53731/mndd9-1d509
rogueScholarId: tbma1-dh779
license: CC-BY-4.0
image: Bildschirmfoto-2024-01-12-um-16.53.20.png
---

On Monday the Rogue Scholar science blog archive launched the export of blog posts in PDF and other formats [@fennerEveryRogueScholar2024c]. Over the last few days I have been busy improving the PDF output, and today I am releasing a new version, available for all the more than 13K science blog posts archived by Rogue Scholar.

The PDF is generated using the open source Pandoc universal document converter in combination with the [Weasyprint](https://weasyprint.org/) library. There are many other options for automatic PDF generation, but Weasyprint is a nice option for the flexible generation of beautiful PDF. The PDF files are generated on demand by the Rogue Scholar API based on the metadata and content stored in the Rogue Scholar search index, using the markdown format. The first page of the PDF shows the main metadata, including the abstract and feature image, just what you expect from a typical scholarly article.

![](Bildschirmfoto-2024-01-12-um-17.07.11.png)

Links in the PDF are clickable, including the author ORCID ID(s), DOI of the citation (formatted in APA style), and references in the fulltext:

![](Bildschirmfoto-2024-01-12-um-17.13.55.png)

Because the PDF generation is fully automated, it doesn't handle all possible edge cases and some metadata (e.g. funding information) aren't included yet. But the Rogue Scholar PDF is fully functional, nice looking, and will only get better over time. Please let me know (e.g. in the comments) if you discover issues with the PDF or have a feature request.
