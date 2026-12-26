---
title: Human-readable and machine-readable Persistent Identifiers
description: 'Yesterday Julie McMurry and co-authors published a preprint <strong> <strong> 10 Simple rules for design, provision, and reuse of persistent identifiers for life science data </strong> </strong> . This is an important paper trying to address a fundamental problem: how can we make persistent identifiers both human-readable and machine-readable?'
date: '2015-05-27T00:00:00Z'
lastmod: '2025-01-09T23:05:41Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Public Library of Science
    ror: https://ror.org/008zgvp64
tags:
- Metadata
doi: 10.53731/r294649-6f79289-8cvzs
license: CC-BY-4.0
---

Yesterday Julie McMurry and co-authors published a preprint [@mcmurry10SimpleRules2015] ****10 Simple rules for design, provision, and reuse of persistent identifiers for life science data****. This is an important paper trying to address a fundamental problem: how can we make persistent identifiers both human-readable and machine-readable?

Don't be fooled by the title (used frequently by [PLOS Computational Biology](https://collections.plos.org/collection/ten-simple-rules/)) - the paper doesn't describe simple rules that help the average life sciences researcher. Rather, the paper deals with rather complex issues, and has 36 authors.

There is general agreement that we need persistent identifiers for scholarly communication, and that also includes life sciences datasets, the focus of the paper. What is less clear is how to express these persistent identifiers. An identifier such as ****AB020317**** - for the mouse p53 gene - is ambiguous. It is not clear without additional information that this is an identifier for the GenBank nucleotide database, rather than [something completely different](https://www.flickr.com/photos/alexcycu/8936663973/). One common approach to make this identifier unambiguous is to use URIs (Uniform Resource Identifiers), e.g. <http://www.ncbi.nlm.nih.gov/nuccore/AB020317> in this case.

The paper doesn't like this approach, and even states that "URIs are still among the most commonly used and most problematic identifiers in the bio-data ecosystem". The text also states that "their length makes them unwieldy for humans working with the data or for referencing in publications or other text", but doesn't go into any detail why URIs are "problematic identifiers", or why length is an issue in an online environment.

This is an important weakness of the paper, because the authors propose an alternative: CURIEs or ****compact URIs****. CURIEs were [proposed](http://www.w3.org/TR/curie/) by the W3C a few years ago, as a way to make URIs [more human-readable](https://www.crossref.org/blog/curies-a-cure-for-uris/). The idea is simple, we use a namespace in addition to the local identifier, separated by a colon, e.g. ****[Genbank:AB020317](http://www.ebi.ac.uk/ena/data/view/AB020317)****.

This approach has of course been common practice in the life sciences before CURIEs or even the WWW existed, and is still the most common approach how identifiers for life sciences data are referenced in the scholarly literature. Unfortunately there are important problems with CURIEs, most of them mentioned in the paper:

- Persistent identifiers need to be resolvable, without additional information we don't know what to do with ****[Genbank:AB020317](http://www.ebi.ac.uk/ena/data/view/AB020317)****. Most life sciences researchers understand this CURIE, but that might not necessarily be true for less commonly used namespaces
- Namespaces are not necessarily unique, the paper uses ****GEO**** (which could mean Gene Expression Omnibus or GeoNames Ontology) as an example
- Rule 3 in the paper goes into great detail what characters and patterns should be avoided in local identifiers that are part of a CURIE. It is not clear whether these recommendations will always be followed or how to check them
- CURIEs should follow a pattern (regular expression) so that they can be extracted from a text. We know [@kafkasDatabaseCitationFull2013] that extracting identifiers from journal articles is possible, but difficult.

URIs don't have the problems listed above: they resolve, are unique, and there is good understanding (and available tools) of how a valid URI should look like and how to extract URIs from text documents. That is why URIs are good representations of persistent identifiers.

Another problem I have with CURIEs: the idea doesn't seem to have caught on from the initial work more than five years ago (background reading [here](http://manu.sporny.org/2011/case-for-curies/)). I'm not even sure what percentage of persistent identifier experts know about CURIEs.

My recommendation for life sciences data: express persistent identifiers as URIs. Now that can go into 10 simple rules for the average life sciences researcher.

*P.S. This blog uses a tool [I wrote two years ago](https://blog.front-matter.de/posts/auto-generating-links-to-data-and-resources/) that automatically turns CURIEs in the text into links.*

## References

McMurry, J., Blomberg, N., Burdett, T., Conte, N., Dumontier, M., Fellows, D. K., Gonzalez-Beltran, A., Gormanns, P., Hastings, J., Haendel, M. A., Hermjakob, H., Hériché, J.-K., Ison, J. C., Jimenez, R. C., Jupp, S., Juty, N., Laibe, C., Le Novère, N., Malone, J., … Parkinson, H. (2015). *10 Simple Rules For Design, Provision, And Reuse Of Persistent Identifiers For Life Science Data*. <https://doi.org/10.5281/ZENODO.18003>
