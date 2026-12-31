---
title: "GO Graphic Viewer"
date: 2013-12-03
aliases:
  - "/wiki/GO_Graphic_Viewer.1"
  - "/wiki/GO_Graphic_Viewer/tool_data"
---

**Status when last edited:** Mature release; Development: inactive; Support: active

The GO Graphic Viewer module (Bio::GMOD::GO::View) generates a graphic that displays the parent and child relationships of a selected GO term. It also provides the visualization for the results from the [GO::TermFinder](http://search.cpan.org/perldoc?GO::TermFinder) Perl module created by the Stanford Microarray Database (SMD). This module is useful when analyzing experimental or computational results that produce a set of gene products that may have common function or process annotations. This distribution also includes two examples of its use in Web-based user interfaces (goView.pl and goTermFinder.pl).

Home page: <http://www.yeastgenome.org/cgi-bin/GO/goTermFinder.pl>

## Public servers

<http://www.yeastgenome.org/cgi-bin/GO/goTermFinder.pl>

## Downloads

- Download: <http://sourceforge.net/projects/gmod/files/GOView/>

### Requirements

- The [Apache web server](http://www.apache.org)
- Perl 5.005 or higher
- [GD](http://search.cpan.org/perldoc?GD)
- [CGI](http://search.cpan.org/perldoc?CGI)
- [GraphViz](http://www.graphviz.org/)
- [GO::TermFinder](http://search.cpan.org/perldoc?GO::TermFinder)
- [Bioperl](http://bioperl.org)

## Documentation

Documentation is provided in the README file in the [GO Graphic Viewer download package](http://sourceforge.net/projects/gmod/files/GOView/).

## Contact

[Shuai Weng](mailto:sweng@stanford.edu)

## Development team

Gavin Sherlock, Stanford University
