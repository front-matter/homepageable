---
title: On Readability
description: Readability is obviously important for any kind of scholarly communication, from writing papers to blog posts. I have written about scientific writing before (e.g. Scientific writers can help publish good papers, Books about Science Writing, Do you know the Flesch score of your papers?), and writing scholarly content that is understandable is something that can be taught and learned.
date: '2021-11-03T00:00:00Z'
lastmod: '2022-08-15T18:58:21Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Feature
keywords:
- Information Systems
- Artificial Intelligence
- Text Readability and Simplification
doi: 10.53731/rc2nchn-tzg61kj-7ztfa
rogueScholarId: z7v9h-3ce54
license: CC-BY-4.0
image: photo-1491309055486-24ae511c15c7.jpeg
---

> **Readability** is the ease with which a reader can understand a written text. – [Wikipedia](https://en.wikipedia.org/wiki/Readability)

Readability is obviously important for any kind of scholarly communication, from writing papers to blog posts. I have written about scientific writing before (e.g. Scientific writers can help publish good papers [@fennerScientificWritersCan2008], Books about Science Writing [@fennerBooksScientificWriting2007], Do you know the Flesch score of your papers? [@fennerYouKnowFlesch2007]), and writing scholarly content that is understandable is something that can be taught and learned.

Something simple that can help is providing feedback in the form of readability scores, generated automatically with formulas that for example use the average sentence length (*ASL*) and average number of syllables per word (*ASW*), as in the Flesch Reading Ease score first published in 1948:

> *206.835 - 1.015 x ASL - 84.6 x ASW*

The score can be anywhere between 0 and 100, with a higher scores meaning better readability.

| **Score** | **Notes** |
|----|----|
| 90-100 | very easy to read, easily understood by an average 11-year-old student |
| 80-90 | easy to read |
| 70-80 | fairly easy to read |
| 60-70 | easily understood by 13- to 15-year-old students |
| 50-60 | fairly difficult to read |
| 30-50 | difficult to read, best understood by college graduates |
| 0-30 | very difficult to read, best understood by university graduates |

The Flesch Reading Ease score has been researched extensively, with a particular influence on journalism, showing that higher scores can increase readership.

Many writing tools have the Flesch Reading Ease score built in, including [Microsoft Word](https://support.microsoft.com/en-us/office/get-your-document-s-readability-and-level-statistics-85b4969e-e80a-4777-8dd3-f7fc3c8b3fd2) and [Grammerly](https://www.grammarly.com/blog/readability-scores/). And there are open source libraries in a number of languages. This week the Front Matter blog started calculating and displaying the Flesch Reading Ease score (*readability score* for short) using the [readability-cyr](https://www.npmjs.com/package/readability-cyr) javascript library. You can see the score in the byline at the top of individual posts, or in listings of blog posts.

![](Bildschirmfoto-2021-11-03-um-17.25.18.png)

I will do a more systematic analysis at some point (the numbers are in our database index), for now I will highlight the Front Matter posts with the highest and lowest readability scores:

- Having an impact (factor) and other stories from Gregory Petsko [@fennerHavingImpactFactor2010] 72.3
- More Gobbledygook at PLoS Blogs [@fennerMoreGobbledygookPLoS2010] 71.3
- Researchers' reasons for publishing their work [@fennerResearchersReasonsPublishing2010] 70.5
- ...
- We need your feedback: Aligning the CodeMeta vocabulary for scientific software with schema.org [@fennerWeNeedYour2021a] 17.0
- German Genetics Society Meeting 2009: Session VI [@fennerGermanGeneticsSociety2009a] 14.6
- Neelie Kroes talks Open Science [@fennerNeelieKroesTalks2012] 12.3

Most posts have a score between 30 and 50, lower than most newspapers and novels, but higher than highly specialized scientific papers. Blog posts that have a score much higher or lower are particularly interesting, as we might learn something that can improve our writing. But take the readability score with a grain of salt, as other factors not really in our control might influence the score.

*P.S. This post has a readability score of 52.4.*
