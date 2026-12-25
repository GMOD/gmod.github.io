---
title: "GO::TermFinder"
date: 2013-12-04
aliases:
  - "/wiki/GO_TermFinder.1"
  - "/wiki/GO_TermFinder/tool_data"
---

**Status when last edited:** Mature release; Development: maintenance; Support: active

GO::TermFinder takes a list of genes as input, and determines whether there are enriched GO terms for that list. These modules provide an object oriented set of libraries for dealing with files produced by the [Gene Ontology project](http://www.geneontology.org/). In particular, the GO::TermFinder object allows a client program to provide a list of genes, from which it will determine p-values for the annotation associated with that list of genes. It does this using the hypergeometric distribution. In addition, a corrected p-value is calculated, to correct for multiple hypothesis testing. This distribution also contains a version of Shuai Weng's GO::View module (and associated classes), such that you can graphically display the output of the GO::TermFinder. Some simple clients of these modules are provided in the examples directory of the download.

Home page: <http://search.cpan.org/dist/GO-TermFinder/>

## Public servers

<http://go.princeton.edu/cgi-bin/GOTermFinder/GOTermFinder>

## Demo servers

\|release date=2003

## Downloads

- Download: <http://search.cpan.org/dist/GO-TermFinder/>

## Publications

- GO::TermFinder--open source software for accessing Gene Ontology information and finding significantly enriched Gene Ontology terms associated with a list of genes. <sup>\[1\]</sup>

## Contact

[Gavin Sherlock](mailto:gsherloc@stanford.edu)

## Development team

Mike Cherry, David Botstein, John Matese
