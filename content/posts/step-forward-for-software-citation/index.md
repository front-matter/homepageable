---
title: 'A step forward for software citation: GitHub''s enhanced software citation support'
description: On August 19, GitHub announced software citation support in GitHub repositories. Citation information provided by users (using a CITATION.cff YAML file in the root directory of the default branch) is parsed and made available as bibtex file or formatted citation, currently supporting the APA citation style.
date: '2021-08-24T00:00:00Z'
lastmod: '2025-01-09T23:21:16Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Metadata
keywords:
- Information Systems
- Information Systems and Management
- Scientific Computing and Data Management
doi: 10.53731/r9531p1-97aq74v-ag78v
rogueScholarId: xf29h-62k87
license: CC-BY-4.0
image: github-citation-screenshot.png
---

On August 19, [GitHub announced](https://github.blog/2021-08-19-enhanced-support-citations-github/) software citation support in GitHub repositories. Citation information provided by users (using a CITATION.cff YAML file in the root directory of the default branch) is parsed and made available as bibtex file or formatted citation, currently supporting the APA citation style. The APA style is a good start as it is the only popular citation style that labels software with the string `[Computer software]` but we hope to see support for more citation styles – including those popular in computer science – going forward. Going forward we also hope to see support for biblatex and potentially `@software` as the bibtex entry type.

<figure>
<img src="Bildschirmfoto-2021-08-24-um-18.16.55.png" />
<figcaption>Cite this repository GitHub example</figcaption>
</figure>

    \@misc{Haines_Ruby_CFF_Library_2021,
      author = {Haines, Robert and {The Ruby Citation File
      Format Developers}},
      doi = {10.5281/zenodo.1184077},
      month = {8},
      title = {{Ruby CFF Library}},
      url = {https://github.com/citation-file-format/ruby-cff},
      year = {2021}
    }

This is an important step forward for wider software citation adoption, as it allows software authors to provide the required information necessary for citing software directly in a GitHub code repository, and for tools and workflows to integrate with this information. Within days of the initial GitHub announcement via a tweet by GitHub CEO Nat Friedman, we saw support for this new workflow by the scholarly repository [Zenodo](https://twitter.com/ZENODO_ORG/status/1420357001490706442) and the reference manager [Zotero](https://twitter.com/zotero/status/1420515377390530560) (see below). The [swh-indexer](https://docs.softwareheritage.org/devel/swh-indexer/metadata-workflow.html) by [Software Heritage](https://www.softwareheritage.org/) (SWH) already indexed and supported searching over the CITATION.cff files available on the HEAD/master branch of a repository archived in SWH.

<figure>
<blockquote>
<p>We've added support for GitHub's new citation feature. When saving GitHub repos to your library, Zotero can now use the enhanced metadata provided by developers.<br />
<br />
If there's no citation file, Zotero will continue to use the existing repo metadata (Company, Prog. Language, etc.). <a href="https://t.co/Q34zPBRGFj">https://t.co/Q34zPBRGFj</a></p>
<p>— Zotero (\@zotero) <a href="https://twitter.com/zotero/status/1420515377390530560?ref_src=twsrc%5Etfw">July 28, 2021</a></p>
</blockquote>
</figure>

We also see hundreds of repositories adding CITATION.cff files every week since the initial announcement – you can track the adoption via [this](https://github.com/search?o=desc&p=1&q=CITATION.cff&s=committer-date&type=Commits) GitHub query.

<figure>
<img src="Bildschirmfoto-2021-08-24-um-18.24.19.png" />
<figcaption>Tracking Citation.CFF files via GitHub query</figcaption>
</figure>

While a citation pointing to the GitHub code repository is a great start, ideally the software author wants to perform an important additional step: archive the source code in a long-term archive either via the Software Heritage universal software archive (detailed instructions [here](https://www.softwareheritage.org/save-and-reference-research-software/), and automatable from the GitHub repository with a [GitHub Action](https://github.com/marketplace/actions/save-to-software-heritage)), and/or the scholarly repository Zenodo via the the *Making Your Code Citable* workflow described [here](https://guides.github.com/activities/citable-code/), which will use the metadata provided in a CITATION.cff file.

One particular challenge with citing software is versioning, where there are multiple use cases to be supported, including the need to cite a specific version, and to aggregate the citations of all versions in a single place. There is more work needed to link [GitHub releases](https://docs.github.com/en/github/administering-a-repository/releasing-projects-on-github/managing-releases-in-a-repository) to the version information provided in this new GitHub feature, and to support the generic citation without a specific version – what Zenodo calls a *concept DOI*, and the Functional Requirements for Bibliographic Records (FRBR) call an [*expression*](https://en.wikipedia.org/wiki/Functional_Requirements_for_Bibliographic_Records)*.*

Many software authors also want to link to a publication describing their software from the GitHub repository, and the [Citation File Format](https://citation-file-format.github.io/) (CFF) supports this via a '[preferred-citation](https://github.com/citation-file-format/citation-file-format/blob/main/schema-guide.md#credit-redirection)' field. Additionally, authors can cite the software (and other works) their software builds on in a '[references](https://github.com/citation-file-format/citation-file-format/blob/main/schema-guide.md#referencing-other-work)' section in CFF files. Software authors are expected to provide the relevant information in a CITATION.cff file in [YAML](https://en.wikipedia.org/wiki/YAML) format that follows the [Citation File Format](https://citation-file-format.github.io/) specification. An example CITATION.cff file can be found [here](https://github.com/citation-file-format/ruby-cff/blob/main/CITATION.cff).

Some software authors might want to use tools to help generate the CITATION.cff file. A starting point is the CFF Initializer available [here](https://citation-file-format.github.io/cff-initializer-javascript/), and a list of available tools for working with CFF files [here](https://github.com/citation-file-format/citation-file-format/blob/main/README.md#tools-to-work-with-citationcff-files-wrench); we expect more tools to appear over time. There are many standards for describing software (we already mentioned bibtex and DOI metadata), and [CodeMeta](https://codemeta.github.io/) also plays a particularly important role by providing [crosswalks](https://codemeta.github.io/crosswalk/) and tools for converting between the various metadata standards for software. Going forward we expect to see more metadata conversion workflows, in particular via [GitHub Actions](https://docs.github.com/en/actions), adding to the already existing [cffconvert](https://github.com/marketplace/actions/cffconvert) and [CodeMeta2CFF](https://github.com/marketplace/actions/codemeta2cff) GitHub Actions. We also hope to see similar software citation support appear in the GitLab platform.

*[Cross-posted](https://www.force11.org/blog/step-forward-software-citation-githubs-enhanced-software-citation-support) from the FORCE11 blog. Authors: Martin Fenner, Stephan Druskat, Neil Chue Hong, Daniel S. Katz, Morane Gruenpeter, Arfon Smith, Tom Morell and Robert Haines*\
