---
title: "Modware"
date: 2013-08-15
---

[<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/thumb/e/e3/ModwareLogo.png/300px-ModwareLogo.png" width="300" height="158" alt="Modware" />](http://gmod-ware.sourceforge.net/)

[Modware](http://gmod-ware.sourceforge.net/) is an object-oriented Perl API for [Chado](/wiki/Chado/). It allows object-oriented querying and loading of a [Chado](/wiki/Chado/) database and returns data structures that a programmer can readily use without knowing the details of how the object is stored in the relational schema.

Many bioinformatics programmers are familiar with the [Bio::SeqFeature](http://search.cpan.org/perldoc?Bio::SeqFeature) object system for representing biological features in BioPerl. Modware utilizes this framework for easy programmatic access and manipulation of biological features directly from Chado.

Please use our bug tracker on [SourceForge](http://sourceforge.net/tracker/?group_id=94245) to report bugs and feature requests.

- For a wiki-ized version of a presentation done at the GMOD meeting in January 2007: [Modware Presentation](/wiki/Modware_Presentation/)
- For a VERY quick tour of the kinds of things you can do with Modware, check out the [Examples Page](http://gmod-ware.sourceforge.net/some_use_cases.html)
- For detailed documentation on the API, check out the [API docs](http://gmod-ware.sourceforge.net/doc/).
- To download Modware and [CVS](/wiki/Glossary/#cvs) access, go to the [Project page](http://sourceforge.net/projects/gmod-ware).
- For a general discussion of GMOD Middleware: [GMOD Middleware](/wiki/GMOD_Middleware/)

## Status

Good news and update on the current status of Modware development. Modware is getting back on track and is currently being actively developed at [dictyBase](http://dictybase.org) since last few months. It is being written using [Moose](http://search.cpan.org/perldoc?Moose) and [DBIx::Class](http://search.cpan.org/perldoc?DBIx::Class) (more precisely [Bio::Chado::Schema](/wiki/Bio_Chado_Schema/) or BCS) [ORM](/wiki/Glossary/#orm). This part of development is done in sync with dictyBase's major data migration project which includes literature and gene ontology annotations. So, the first release of this new version is expected to deal with publication and ontology datasets in [Chado](/wiki/Chado/). Handling of feature module will be added after the first release gets settled down. Like any other standard Perl module Modware's public release will be available from CPAN and the bleeding edge can be grabbed from [github](http://github.com/cybersiddhu/Modware).

Relevant documentations and guidelines will also be added to this wiki. The first CPAN release is expected to be early next year.

*Siddhartha Basu, Modware developer, dictyBase, 2010/10/28*

## Getting Started

- Install [Chado](/wiki/Chado/)
- Install Modware, and there is an option to `make install_sample` that will install the Dictyostelium Genome
- Explore the API documentation and ask questions to <gmod-ware-users@lists.sourceforge.net>.

## Feedback Wanted

Recently, a VMware Virtual Machine was released to make download and testing of a fully configured and installed version of Modware available. Modware developers continue to add new features, including representation of BLAST hits (currently on CVS HEAD).

One critical piece of the project that is missing is feedback from the community. If you are interested in a Chado API, please download the Modware Virtual Machine found on the [Modware home page](http://gmod-ware.sourceforge.net) and give it a try. Email all feature requests, questions, and comments to <gmod-ware-users@sourceforge.net>.

## Acknowledgments

This software was developed for dictyBase at the Center for Genetic Medicine at Northwestern University, which is funded by NIH Grants GM64426 and HG0022.

## Support

|  |  |  |  |
|----|----|----|----|
|  | Mailing List Link | Description | Archive(s) |
| **Modware** | [gmod-ware-users](https://lists.sourceforge.net/lists/listinfo/gmod-ware-users) | **Modware** support and developer mailing list. | [Nabble](http://gmod.827538.n3.nabble.com/Modware-f887754.html) (2010/05+), [Sourceforge](https://sourceforge.net/mailarchive/forum.php?forum_name=gmod-ware-users) |
