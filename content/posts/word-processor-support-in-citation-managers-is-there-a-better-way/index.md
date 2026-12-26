---
title: 'Word processor support in citation managers: Is there a better way?'
description: Citations of the relevant literature are an essential feature of scientific papers. Reference Manager software helps adding these citations and creating a bibliography. Are there differences in how reference managers work together with your word processor of choice?
date: '2009-03-21T00:00:00Z'
lastmod: '2022-08-17T07:35:22Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Hannover Medical School
    ror: https://ror.org/00f2yqf98
tags:
- Feature
doi: 10.53731/r294649-6f79289-8cw41
license: CC-BY-4.0
image: 3371450153_62cbe77494.jpeg
---

Citations of the relevant literature are an essential feature of scientific papers. Reference Manager software helps adding these citations and creating a bibliography. Are there differences in how reference managers work together with your word processor of choice?

## Support for your favorite word processor

Support for word processors other than Microsoft Word is spotty. The [Mendeley plugin](https://web.archive.org/web/20150906104449/http://www.mendeley.com/download_client) is only a few months old, and the latest Zotero release (1.5b) [broke the plugin for Word 2004](https://web.archive.org/web/20150906104449/http://www.zotero.org/support/word_processor_integration). I expect the Word for Macintosh support of both these tools to become better over time. Google Docs doesn't have any reference manager integration. This greatly limits its usefulness for writing scientific papers. The RefWorks plugin connects to an online database, so you can't add or edit references without an internet connection.

Most word processor plugins add an extra menu that allows to add and edit citations (allowing the user to search the reference manager database), and to add and edit bibliographies (allowing the user to pick a citation style, see below). Most reference managers also allow scanning for reference tags in documents produced by other word processors (e.g. in the .rtf format), but that process requires a few extra steps.

## Support for your favorite journal

I think it is very unfortunate that paper authors have to deal with a large number of different citation styles. All that we really need for paper references is the DOI (e.g. [doi:10.1038/455708a](https://web.archive.org/web/20150906104449/http://dx.doi.org/10.1038/455708a)) to make the reference automatically identifiable and some basic information (authors, title, journal, year, issue) to make the reference readable. But it is beyond my understanding why anybody would care about formatting details such as whether the pulication year appears before or after the journal name. There have been initiatives to standardize the formatting of references (e.g. [Citing Medicine](https://web.archive.org/web/20150906104449/http://www.nlm.nih.gov/citingmedicine/)), but for now paper authors have to format their bibliographies in the style required by the journal. Citation styles are an important asset for those that write reference manager software. Many people will recall that Thomson Reuters (who makes Endnote) [sued](https://web.archive.org/web/20150906104449/http://www.nature.com/nature/journal/v455/n7214/full/455708a.html) George Mason University (who makes Zotero) last year, because Zotero added a feature that could convert Endnote .ens citation style files into [Citation Style Language](https://web.archive.org/web/20150906104449/http://xbiblio.sourceforge.net/csl/) .csl files. Mendeley is also using .csl for citation styles.

## Is there a better way?

Word processor plugins are fragile and usually break when a new software version is released (see for example [this chart](https://web.archive.org/web/20150906104449/http://www.endnote.com/support/en_wpchart_mac.asp) for Endnote and Word for Macintosh). Native word processor support for references allows a much tighter integration into the word processor interface. Lastly, documents produced by different reference managers are not interchangeable, as each plugin uses a slightly different formatting approach. This means you can't write on a paper using Endnote and send it to your coauthor who uses Zotero.

The latest versions of Microsoft Word (2007 and 2008 Macintosh) have [built-In support for citations and bibliographies](https://web.archive.org/web/20150906104449/http://blogs.msdn.com/joe_friend/archive/2006/07/13/664960.aspx), but this feature is severely limited for the requirements of academic papers. Only a handful of citation styles are supported, adding more styles is possible but requires [some serious skills in XML editing](https://web.archive.org/web/20150906104449/http://blogs.msdn.com/microsoft_office_word/archive/2007/12/14/bibliography-citations-1011.aspx). References are stored in one flat file ([Sources.xml](https://web.archive.org/web/20150906104449/https://www.uwec.edu/help/Word07/bib-srcfile.htm)) and can't be searched. OpenOffice is also struggling with built-in [bibliographic support](https://web.archive.org/web/20150906104449/http://bibliographic.openoffice.org/).

LaTex has long included support for references using [BibTex](https://web.archive.org/web/20150906104449/http://www.bibtex.org/About) and shows how citation support should be done. Tools like [JabRef](https://web.archive.org/web/20150906104449/http://jabref.sourceforge.net/) or [BibDesk](https://web.archive.org/web/20150906104449/http://bibdesk.sourceforge.net/) extend this functionality, and most reference managers will import/export bibtex files.

Both Microsoft Word and OpenOffice should open up their citation APIs to third-party tools. This would create better citation tools, allows the easier exchange of documents between authors (journal submissions), and would it make easier for smaller tools such as Papers to integrate with word processors (a workaround is described [here](https://web.archive.org/web/20150906104449/http://vnoel.wordpress.com/2008/02/14/papers-word-2008-bibliography-heaven/)). If they wait too long, we will probably see the online word processors such as Google Docs, Zoho Writer start adding an API for citations and bibliographies and all of the sudden become very serious alternatives for writing scientific papers. [Lemon8-XML](https://web.archive.org/web/20150906104449/http://network.nature.com/people/mfenner/blog/2009/02/27/lemon8-xml-interview-with-mj-suhonos) already has very good bibliography support.

P.S. Bruce D'Arcus has recently come to similar conclusions ([The Babel of Citations](https://web.archive.org/web/20150906104449/http://community.muohio.edu/blogs/darcusb/archives/2009/03/01/the-babel-of-citations)).
