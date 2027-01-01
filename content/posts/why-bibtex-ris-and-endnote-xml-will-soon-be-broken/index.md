---
title: Why BibTeX, RIS and Endnote XML will soon be broken
description: BibTeX is one of the most popular file formats for bibliographies, and is therefore commonly used to transfer bibliographies from one reference manager to another, or to other applications that handle bibliographic references. RIS and Endnote XML are probably the other two bibliographic file formats most commonly used. Most reference managers support all three formats, making it easy to move references around.
date: '2011-11-08T00:00:00Z'
lastmod: '2022-08-14T14:33:17Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Medizinische Hochschule Hannover
    ror: https://ror.org/00f2yqf98
tags:
- Feature
keywords:
- Information Systems
doi: 10.53731/fhnh1qv-v9ga47e
rogueScholarId: 08xry-rq198
license: CC-BY-4.0
---

[BibTeX](https://web.archive.org/web/20120610135415/http://www.bibtex.org/) is one of the most popular file formats for bibliographies, and is therefore commonly used to transfer bibliographies from one reference manager to another, or to other applications that handle bibliographic references. [RIS](https://web.archive.org/web/20120610135415/http://www.refman.com/support/risformat_intro.asp) and [Endnote XML](https://web.archive.org/web/20120610135415/http://www.endnote.com/support/helpdocs/endnote.zip) are probably the other two bibliographic file formats most commonly used. Most reference managers support all three formats, making it easy to move references around.

All three formats have been around for a while, BibTeX for example since 1985. Reference management has of course gone through many changes during this time, and an important change will happen next year: [unique identifiers for scholarly authors](https://web.archive.org/web/20120610135415/http://blogs.plos.org/mfenner/tag/orcid/). In 2012 the Open Researcher & Contributor ID ([ORCID](https://web.archive.org/web/20120610135415/http://www.orcid.org/)) initiative will start issuing unique identifiers for researchers, and researchers, universities, funding organizations, publishers and hopefully everyone else will start using them. But ORCID will only be successful if as many bibliographic tools as possible can handle ORCID identifiers, and if these tools can exchange these author identifiers.

None of the three bibliographic file formats mentioned above can handle unique author identifiers. If we take for example [this paper](https://web.archive.org/web/20120610135415/http://sciencecard.org/articles/d6n) from ScienceCard, then the authors would look like this in BibTeX:

    author = {Kirstein, Janine and Dougan, David and Gerth, Ulf and Hecker, Michael and Turgay, Kürşad}

And like this in RIS:

    AU  - Kirstein, Janine 
    AU  - Dougan, David 
    AU  - Gerth, Ulf 
    AU  - Hecker, Michael 
    AU  - Turgay, Kürşad

I suggest we extend the BibTeX format to understand author identifiers like this:

    orcid = {1274643, 8474644, 847412, 9183414, 7461414}

And RIS:

    AI  - 1274643 
    AI  - 8474644 
    AI  - 847412 
    AI  - 9183414 
    AI  - 7461414

This would look similar in Endnote XML. Will we see these changes to BibTeX, RIS and Endnote XML in 2012? I don't know, but I very much hope so. Imagine what your Zotero, Mendeley or Endnote could do if the application knew about unique author identifiers, e.g. find all papers by a particular author, alert me when a particular author publishes something new, or organize your reference library by author.
