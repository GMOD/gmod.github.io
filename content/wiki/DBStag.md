---
title: "DBStag"
date: 2009-09-15
---

DBStag is a generic [SQL](/wiki/Glossary/#sql) to [XML](/wiki/Glossary/#xml) mapping tool

## Download

- [CPAN](http://search.cpan.org/~cmungall/DBIx-DBStag/)

## Use

### Loading data

The most common use in the context of Chado is to load [Chado XML](/wiki/Chado_XML/). No configuration is necessary, just install and run

     stag-storenode.pl -d Pg:mychadoinst@myserver gene_ontology.chado

### Querying

A secondary use is a means of data retrieval. DBStag can be used to query [Chado](/wiki/Chado/) using multi-table joins with the results automatically nested.

Chado [comes with some templates](http://gmod.svn.sourceforge.net/viewvc/gmod/schema/trunk/chado/stag-templates/) that can be used with Stag.

Example:

     selectall_xml.pl -d Pg:mychadoinst@myserver /chado-cvterm dbname=GO accession=0008150
