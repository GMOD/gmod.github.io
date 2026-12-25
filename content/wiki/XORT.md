---
title: "XORT"
date: 2013-10-16
aliases:
  - "/wiki/XORT.1"
  - "/wiki/XORT/tool_data"
---

**Status when last edited:** Mature release; Development: maintenance; Support: active

XORT is a utility written in Perl that can be used to read to and write from a [relational](/wiki/Glossary/#relational) [schema](/wiki/Glossary/#schema) using [XML](/wiki/Glossary/#xml) as an interchange format. In GMOD XORT is frequently used to transfer data to and from [Chado](/wiki/Chado/).

XORT’s three major elements are an XML-database schema mapping specification, an XORT language for both data retrieval and data construction, and a collection of tools that are based on the specification to facilitate the mapping and data exchange. The mapping specification specifies the schema requirement, mapping, operation, and object reference mechanism; the XORT language is used to construct the dump specification; the tool collections comprise the data validation, data input, data output and data debug system. Because it originates from the [Chado](/wiki/Chado/) database, we denote the corresponding XML "Chado XML."

Home page: http://gmod.org/wiki/XORT

## Downloads

- Download: <http://sourceforge.net/projects/gmod/files/OldFiles/>

### Requirements

- [XML::DOM](http://search.cpan.org/perldoc?XML::DOM)
- [XML::Parser::PerlSAX](http://search.cpan.org/perldoc?XML::Parser::PerlSAX)

## Documentation

- [README](http://gmod.svn.sourceforge.net/viewvc/gmod/XML-XORT/trunk/README)
- [Loading Chado Using XORT and Chado-XML](http://iubio.bio.indiana.edu:8081/docs/chadopg-oct03-notes.txt)
- [File:XORTSpecification 0.pdf](https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/1/12/XORTSpecification_0.pdf)

## Presentations

- [Presentation on XORT by Pinglei Zhou](/wiki/XORT_Presentation/)
- [Comparison of XORT and Hibernate for Chado reporting](/wiki/Comparison_of_XORT_and_Hibernate_for_Chado_reporting/)

## Contact

<zhou@morgan.harvard.edu>

There is no mailing list for XORT; please direct queries to the [GMOD helpdesk](mailto:help@gmod.org) or to the XORT developer [Pinglei Zhou](mailto:zhou@morgan.harvard.edu).

## Development team

[FlyBase at Harvard](http://flybase.org)

## See also

Note that [GMODTools](/wiki/GMODTools/) offers an alternative approach to bulk uploads and downloads from a Chado database.

### DBStag

The [DBStag](/wiki/DBStag/) XML\<-\>SQL API implements the XORT spec for bulkloading of data; it does not support the dump spec

### Chado-XML

[Chado XML](/wiki/Chado_XML/) is a direct mapping of the [Chado](/wiki/Chado/) relational schema into XML.

### Tools that read and write Chado-XML

#### go2chadoxml

Distributed as part of [go-perl](http://search.cpan.org/~cmungall/go-perl/). Takes any obo file and exports as Chado-XML. Can be loaded using XML::Xort or [DBStag](/wiki/DBStag/)

Status: Stable

The [OBO repository](http://www.berkeleybop.org/ontologies/) is pre-converted to Chado-XML on a nightly basis.

#### BioPerl

- [Bio::SeqIO::chadoxml](http://search.cpan.org/~cjfields/BioPerl-1.6.901/Bio/SeqIO/chadoxml.pm)

writes chadoXML

Status: ?

#### Bio-Chaos

The [bio-chaos](http://www.fruitfly.org/chaos-xml/) library reads and writes chaos-xml, which can be converted to and from chado

Status: no longer supported

### Macros

The basic chadoXMLl expansion can be extremely verbose - this is because chadoXML uses the unique keys from the chado db, yet it does not use database internal foreign keys. XORT can be configured with macros that can be used to capture repeated nodes in the XML and give them XML IDs that are valid within a particular document.
