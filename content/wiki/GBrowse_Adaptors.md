---
title: "GBrowse Adaptors"
date: 2012-08-07
---

[GBrowse](/wiki/GBrowse/) has a flexible adaptor (yes, it is spelled that way and is not "adapter") system for running off various types of databases/sources. A common question is "which adaptor should I be using?" This attempts to answer that question.

| Adaptor | Other required software | Roughly how many users | Pros | Cons |
|----|----|----|----|----|
| [Bio::DB::SeqFeature::Store](http://bioperl.org/wiki/Module:Bio::DB::SeqFeature::Store) (use bp_seqfeature_load.pl) | [MySQL](/wiki/MySQL/), [PostgreSQL](/wiki/PostgreSQL/), SQLite, BerkeleyDB | Many and growing fast. | Roughly 4X faster than Bio::DB::GFF for the same data; designed to work with [GFF3](/wiki/GFF3/) | Developed for use with [GFF3](/wiki/GFF3/); about 2X slower than Bio::DB::GFF to load a database |
| [Bio::DB::GFF](http://bioperl.org/wiki/Module:Bio::DB::GFF) (use bp_load_gff.pl, bp_bulk_load_gff.pl, bp_fast_load_gff.pl) | A [relational database server](/wiki/Glossary/#database-management-system): [MySQL](/wiki/MySQL/), [PostgreSQL](/wiki/PostgreSQL/), Oracle, or BerkeleyDB | Lots! (Especially [MySQL](/wiki/MySQL/)) | Quite fast; large user base; Have to use this if your data is in the (now deprecated) [GFF2](/wiki/GFF2/) format. | Does not work well with [GFF3](/wiki/GFF3/) formatted data |
| [Bio::DB::Sam](http://search.cpan.org/perldoc?Bio::DB::Sam) (available from CPAN) | [SAMtools](http://samtools.sourceforge.net/) | Growing (particularly with GBrowse2) | Very fast access to NextGen sequencing data | Difficult to use with GBrowse 1.70 |
| [Bio::DB::BigWig](http://search.cpan.org/perldoc?Bio::DB::BigWig) and [Bio::DB::BigWigSet](http://search.cpan.org/perldoc?Bio::DB::BigWigSet) (available from CPAN) | [UCSC Formats](http://genome.ucsc.edu/FAQ/FAQformat.html) | Growing (particularly with GBrowse2) | Very fast access to data in [bigWig](http://genome.ucsc.edu/FAQ/FAQformat.html#format6.1#format6.1) format | Difficult to use with GBrowse 1.70 |
| [Bio::DB::BigBed](http://search.cpan.org/perldoc?Bio::DB::BigBed) (available from CPAN) | [UCSC Formats](http://genome.ucsc.edu/FAQ/FAQformat.html) | Growing (particularly with GBrowse2) | Very fast access to data in [bigBed](http://genome.ucsc.edu/FAQ/FAQformat.html#format1.5#format1.5) format | Difficult to use with GBrowse 1.70 |
| [Bio::DB::Das::Chado](http://search.cpan.org/perldoc?Bio::DB::Das::Chado) (available from CPAN) | [PostgreSQL](/wiki/PostgreSQL/) and a [Chado](/wiki/Chado/) [schema](/wiki/Glossary/#database-schema) | Relatively few due to the specialized nature of Chado | Allows 'live' viewing of the features in a Chado database | Slow compared to Bio::DB::GFF |
| [Bio::DB::Das::BioSQL](http://search.cpan.org/perldoc?Bio::DB::Das::BioSQL) (available from CPAN) | [MySQL](/wiki/MySQL/) and a [BioSQL](/wiki/BioSQL/) schema | Relatively few due to the small number of BioSQL users | Allows 'live' viewing of the features in a BioSQL database | Slow compared to Bio::DB::GFF |
| Memory (ie, flat file database using either Bio::DB::GFF or SeqFeature::Store) | None | For real servers, none | Easy for rapid development and testing | Very slow for more than a few thousand features |
| [LuceGene](/wiki/LuceGene/) | Lucene (searches indexed flat files) | Relatively few |  |  |

## Email Threads

There have been some useful email threads on adaptor choices and tradeoffs.

- [Memory Database](http://gmod.827538.n3.nabble.com/Memory-Database-td862590.html), 2010/06
