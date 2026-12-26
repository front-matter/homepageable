---
title: Announcing the DataCite Blog Relaunch
description: The DataCite blog has migrated to a new platform, from a hosted version at Ghost to a self-hosted version using Jekyll. The main reason for this change is that it gives us more control over the formatting of blog posts. The migration was easy as both Ghost and Jekyll use markdown to format blog posts, and the blog post URLs haven&#39;t changed.
date: '2015-12-28T00:00:00Z'
lastmod: '2023-09-07T08:29:33Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: DataCite
    ror: https://ror.org/04wxnsj81
tags:
- News
doi: 10.53731/r79szbh-97aq74v-ag4ze
license: CC-BY-4.0
image: typewriter-1.png
---

The DataCite blog has migrated to a new platform, from a hosted version at [Ghost](https://ghost.org/) to a self-hosted version using [Jekyll](https://jekyllrb.com/). The main reason for this change is that it gives us more control over the formatting of blog posts. The migration was easy as both Ghost and Jekyll use [markdown](http://support.ghost.org/markdown-guide/) to format blog posts, and the blog post URLs haven't changed.

Other than some layout changes that make the blog look and feel more consistent with other DataCite sites, the other main difference that users will see is that the blog now uses formal citations and reference lists for scholarly content. A September blog post (Fenner, [2015](https://blog.datacite.org/announcing-blog-relaunch/#ref-https://blog.datacite.org/adding-references-to-the-datacite-blog)) described the background for this, and a good example where you can see the change is the post summarizing the September persistent identifier workshop in Paris (Cruse, [2015](https://blog.datacite.org/announcing-blog-relaunch/#ref-https://blog.datacite.org/recap)).

Below are some tips if you also want to add formal references to your blog:

1.  Use markdown format and Jekyll with [Pandoc](http://pandoc.org/) to convert markdown to html. You can add Pandoc support to Jekyll by adding `gem 'jekyll-pandoc'` to the Jekyll Gemfile and the following into `_config.yml`:

<!-- -->

    pandoc:
      extensions:
        - normalize
        - smart
        - mathjax
        - csl: _styles/apa.csl
        - bibliography: bibliography/references.bib

The DataCite blog uses the [APA citation style](http://www.apastyle.org/) and stores the references in BibTex format. Pandoc uses the [Citation Style Language](http://citationstyles.org/), so it is easy to switch to any of the 5000+ available styles.

1.  You can use [Github Pages](https://pages.github.com/) to host the blog, but if you want to use `https`, and/or more flexibility with caching and domain names I recommend [Amazon S3](https://aws.amazon.com/s3/). Unless your blog sees a lot of traffic I doubt that the monthly cost is more than \$2-5. One other advantage is that you don't have to deal with multiple git branches – which is how Github Pages stores the deployed website – as this can be confusing.
2.  Jekyll is a static site generator, i.e. all blog pages are generated as HTML and no database backend is needed. You can build and deploy to S3 from your local computer, but I highly recommend to use a continuous integration tool for this. DataCite uses [Travis CI](https://travis-ci.com/), which is free to use for open source projects. Travis CI has nice support for deployment to Amazon S3, rebuilding all pages and deploying to Amazon S3 takes about three minutes, and is triggered when we commit new code (e.g. a new blog post) to the [blog](https://github.com/datacite/blog) git repository. For testing new features we deploy the `test` git branch to [https://blog.test.datacite.org](https://blog.test.datacite.org/).
3.  Since the `1.15.2` release in November Pandoc supports `://` in citation keys. This makes it easy to generate consistent citation keys using the `URL` field as the key, in particular when sharing references with others. One nice side effect is that we can use this key (which Pandoc puts into the `data-cites` attribute of the generated HTML) to generate a link from the in-text citation with a little bit of Javascript, e.g. this one: (Cruse, [2015](https://blog.datacite.org/announcing-blog-relaunch/#ref-https://blog.datacite.org/recap)).

This blog post is not only the last post on this blog in 2015 but also the 25th post since we launched this blog in August, a nice little milestone at the end of the year. We wish all readers a great start into the new year.

## Acknowledgments

This blog post was originally published [@fennerAnnouncingDataCiteBlog2015] on the DataCite Blog.

## References

Cruse P. Recap: Persistent Identifiers in Paris. Published online October 4, 2015. doi:10.5438/85SN-MX23 [@cruseRecapPersistentIdentifiers2015a]

Fenner M. Adding References to the DataCite Blog. Published online September 16, 2015. doi:10.53731/r796n5h-97aq74v-ag4fn [@fennerAddingReferencesDataCite2015]
