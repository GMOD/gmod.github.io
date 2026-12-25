---
title: "Chado - Getting Started"
date: 2014-02-13
aliases:
  - "/wiki/Chado_-_Getting_Started"
---

**Status when last edited:** Mature release; Active development; Active support

**Resources**

- [Introduction](/wiki/Introduction_to_Chado/)
- [Manual](/wiki/Chado_Manual/)
- [Tutorial](/wiki/Chado_Tutorial/)
- [Modules](/wiki/Chado_Modules/)
- [Mailing List](https://lists.sourceforge.net/lists/listinfo/gmod-schema)
- [2008 Survey](/extras/2008GMODCommunitySurvey.html#Chado)

Chado is a [relational database schema](/wiki/Glossary/#database-schema) that underlies [many GMOD installations](/wiki/GMOD_Users/). It is capable of representing many of the general classes of data frequently encountered in modern biology such as sequence, sequence comparisons, phenotypes, genotypes, ontologies, publications, and phylogeny. It has been designed to handle complex representations of biological knowledge and should be considered one of the most sophisticated relational schemas currently available in molecular biology. The price of this capability is that the new user must spend some time becoming familiar with its fundamentals.

## Documentation

- [Introduction to Chado](/wiki/Introduction_to_Chado/)
- [Chado paper in Bioinformatics](http://bioinformatics.oxfordjournals.org/cgi/content/abstract/23/13/i337?ijkey=QYeUct9uLSzefgk&keytype=ref)
- [Chado Tutorial](/wiki/Chado_Tutorial/)
- [Chado Manual](/wiki/Chado_Manual/)
- [FAQ for Chado](/wiki/Chado_FAQ/)
- [Chado Tables](/wiki/Chado_Tables/)
- [Chado Best Practices](/wiki/Chado_Best_Practices/)
- [Sample Chado SQL](/wiki/Sample_Chado_SQL/)
- [PostgreSQL Performance Tips](/wiki/PostgreSQL_Performance_Tips/)

## Modules

Chado is a modular schema, designed in such a way as to allow the addition of new modules for new data types. The existing modules are:

- [Audit](/wiki/Chado_Audit_Module/) - for database audit trails
- [Companalysis](/wiki/Chado_Companalysis_Module/) - for data from computational analysis
- [Contact](/wiki/Chado_Contact_Module/) - for people, groups, and organizations
- [Controlled Vocabulary (cv)](/wiki/Chado_CV_Module/) - for controlled vocabularies and ontologies
- [Expression](/wiki/Chado_Expression_Module/) - for summaries of RNA and protein expression
- [General](/wiki/Chado_General_Module/) - for identifiers
- [Genetic](/wiki/Chado_Genetic_Module/) - for genetic data and genotypes
- [Library](/wiki/Chado_Library_Module/) - for descriptions of molecular libraries
- [Mage](/wiki/Chado_Mage_Module/) - for microarray data
- [Map](/wiki/Chado_Map_Module/) - for maps without sequence
- [Natural Diversity (ND)](/wiki/Chado_Natural_Diversity_Module/) - for multiple experiments, such as phenotyping and genotyping
- [Organism](/wiki/Chado_Organism_Module/) - for taxonomic data
- [Phenotype](/wiki/Chado_Phenotype_Module/) - for phenotypic data
- [Phylogeny](/wiki/Chado_Phylogeny_Module/) - for organisms and phylogenetic trees
- [Publication (pub)](/wiki/Chado_Publication_Module/) - for publications and references
- [Sequence](/wiki/Chado_Sequence_Module/) - for sequences and sequence features
- [Stock](/wiki/Chado_Stock_Module/) - for specimens and biological collections
- [WWW](/wiki/Chado_WWW_Module/) -

## Installation

First you will need database software, or Relational Database Management System (RDBMS). The recommended RDBMS for Chado currently is [Postgres](http://www.postgresql.org/). Postgres is free software, usually used on a Unix operating system such as Linux or Mac OS X. You can also install Postgres, and Chado, on Windows but most Chado installations are found on some version of Unix - you'll probably get the best support by choosing Unix. (See [Databases and GMOD](/wiki/Databases_and_GMOD/) for more discussion.) Once you've installed your RDBMS you can install Chado.

### Download a Stable Release of Chado

See [Downloads](/wiki/Downloads/)

### Chado From SVN

You can get the most up-to-date, not even released yet, version of Chado from [Subversion](/wiki/Source_Code_Repositories/). To get a copy of the latest Chado source, enter this at the command line:

    svn co https://svn.code.sf.net/p/gmod/svn/schema/trunk

Once the package has been downloaded `cd` to the `trunk/chado` directory.

Follow the instructions in the `INSTALL.Chado` file, including the installation of the prerequisites. Or read [`INSTALL.Chado`](http://gmod.svn.sourceforge.net/viewvc/gmod/schema/trunk/chado/INSTALL.Chado) online.

## Loading Data

After completing these steps, you can load your chado schema with data in a number of ways:

- [Load RefSeq into Chado HOWTO](/wiki/Load_RefSeq_Into_Chado/)
- [Load GFF into Chado HOWTO](/wiki/Load_GFF_Into_Chado/)
- Using [XORT](/wiki/XORT/)

You can also use the application [Apollo](/wiki/Apollo/) to curate data in Chado.

## Mailing Lists

|  |  |  |  |
|----|----|----|----|
|  | Mailing List Link | Description | Archive(s) |
| Chado | [gmod-schema](https://lists.sourceforge.net/lists/listinfo/gmod-schema) | All issues regarding Chado, [Chado::AutoDBI](/wiki/Chado_AutoDBI/), and [Bio::Chado::Schema](/wiki/Bio_Chado_Schema/) | [Gmane](http://dir.gmane.org/gmane.science.biology.gmod.schema), [Nabble (2010/05+)](http://gmod.827538.n3.nabble.com/Chado-f815597.html), [Sourceforge](http://sourceforge.net/mailarchive/forum.php?forum_name=gmod-schema) |
|  | [gmod-schema-cmts](https://lists.sourceforge.net/lists/listinfo/gmod-schema-cmts) | Chado code updates. | [Sourceforge](http://sourceforge.net/mailarchive/forum.php?forum_name=gmod-schema-cmts) |

## Pronunciation

*Chado* is usually pronounced [like this](https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/e/e4/Chado.mp3).
