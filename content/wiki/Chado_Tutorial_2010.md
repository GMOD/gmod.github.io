---
title: "Chado Tutorial 2010"
date: 2012-10-08
---

<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/thumb/3/31/Chado.jpg/250px-Chado.jpg" width="250" height="164" alt="Chado" />

This [Chado](/wiki/Chado/) tutorial was presented by Scott Cain, Dave Clements, Joshua Orvis (*in absentia*) at the 2010 GMOD Summer School - Americas, May 2010. The most recent Chado tutorial can be found at the [Chado Tutorial](/wiki/Chado_Tutorial/) page.

This tutorial walks you through how to install and configure a [Chado](/wiki/Chado/) database, Chado being the database [schema](/wiki/Glossary/#schema) of the GMOD project. This session introduces database concepts, provides an overview of Chado's design and architecture, and then goes into detail about how to use a Chado database.

# VMware

This tutorial was taught using a VMware system image as a starting point. If you want to start with the same system, download and install the start image (below). See VMware for what software you need to use a VMware system image and for directions on how to get the image up and running on your machine.

Download the [start image](ftp://ftp.gmod.org/pub/gmod/Courses/2010/SummerSchoolAmericas/GMODCourse2010Day2.vmwarevm.tar.gz) and the [end image](ftp://ftp.gmod.org/pub/gmod/Courses/2010/SummerSchoolAmericas/GMODCourse2010Day3.vmwarevm.tar.gz).

**Logins**:

| Purpose | Username | Password         |
|---------|----------|------------------|
| Shell   | gmod     | gmodamericas2010 |
| MySQL   | root     | gmodamericas2010 |

# Caveats

**Important Note**

This tutorial describes the world as it existed on the day the tutorial was given. Please be aware that things like CPAN modules, Java libraries, and Linux packages change over time, and that the instructions in the tutorial will slowly drift over time. Newer versions of tutorials will be posted as they become available.

# Theory

## Introduction

### Database Terminology

Or, *Six years of school in 15 minutes or less.*

- [Tables, Rows, and Columns](/wiki/Databases__Tables,_Rows,_and_Columns/)
- [Primary, Foreign and Alternate Keys](/wiki/Databases__Primary,_Foreign_and_Alternate_Keys/)
- [Chado Tables](/wiki/Chado_Tables/)

#### What's a [database](/wiki/Databases_and_GMOD/)?

- Chado is a [schema](/wiki/Glossary/#schema), a database design - a blueprint for a database containing genomic data
- Distinct from
  - [Database Management System (DBMS)](/wiki/Glossary/#database-management-system)
    - Software system for storing databases
    - *e.g.,* Oracle, [PostgreSQL](/wiki/PostgreSQL/), [MySQL](/wiki/MySQL/)
  - Database, a very loose term
    - Any set of organized data that is readable by a computer
    - A web site with database driven content, e.g., FlyBase
    - Schema + DBMS + Data

#### SQL

SQL is a standardized query language for defining and manipulating databases. Chado uses it. SQL is supported by all major DBMSs.

[FlyBase Field Mapping Tables](/wiki/FlyBase_Field_Mapping_Tables/) shows some example SQL that queries the FlyBase Chado database. (Caveat: FlyBase sometimes uses Chado in ways that no other organizations do.)

**Will SQL be on the test?**

No, we aren't going to teach in-depth SQL in this course but we will use it in examples and show how to write queries in Chado.

You *can* do basics with Chado without knowing SQL. Many common tasks already have scripts written for them. However, as you get more into using Chado, you will find that a working knowledge of SQL is necessary.

## Why Chado?

- **Integration**
  - Supports many types of data, integrates with many tools
- **Modular**
  - Use only what you need, ignore the rest
- **Extensible**
  - Write your own modules and properties
- **Widely used**
  - FlyBase - Chado started here, large diverse dataset and organization
  - [Xenbase](http://xenbase.org) - Smaller, but with several IT staff
  - [ParameciumDB](/wiki/ParameciumDB/) - Smaller still, complete GMOD shop, including Chado
  - [IGS](http://www.igs.umaryland.edu) - Large-scale annotation/comparative data in Chado, more than a dozen active developers
  - Plus AphidBase, BeeBase, BeetleBase, BovineBase, ...
- **Great Community of Support**
  - [Mailing List](/wiki/GMOD_Mailing_Lists/)

## Chado Architecture: Modules

The Chado schema is built with a set of *modules*. A Chado module is a set of database tables and relationships that stores information about a well-defined area of biology, such as sequence or attribution.

<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/c/cf/ChadoModules.png" width="519" height="408" alt="ChadoModules.png" />

(Also available as a [PowerPoint animation](https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/3/36/ChadoModules.ppt))

Arrows are dependencies between modules. Dependencies indicate one or more *foreign keys* linking modules.

- [General](/wiki/Chado_General_Module/) - Identifying things within the DB to the outside world, and identifying things from other databases.
- [Controlled Vocabulary (cv)](/wiki/Chado_CV_Module/) - Controlled vocabularies and ontologies
- [Publication (pub)](/wiki/Chado_Publication_Module/) - Publications and attribution
- [Organism](/wiki/Chado_Organism_Module/) - Describes species; pretty simple. Phylogeny module stores relationships.
- [Sequence](/wiki/Chado_Sequence_Module/) - Genomic features and things that can be tied to or descend from genomic features.
- [Map](/wiki/Chado_Map_Module/) - Maps without sequence
- [Genetic](/wiki/Chado_Genetic_Module/) - Genetic data and genotypes
- [Companalysis](/wiki/Chado_Companalysis_Module/) - Storage of Computational sequence analysis. The key concept is that the results of a computational analysis can be interpreted or described as a sequence feature.

### Extensible

These modules have been contributed to Chado by users who developed them.

- [Mage](/wiki/Chado_Mage_Module/) - Microarray data
- [Stock](/wiki/Chado_Stock_Module/) - Specimens and biological collections
- [Natural Diversity](/wiki/Chado_Natural_Diversity_Module_Working_Group/) - geolocation, phenotype, genotype (in development)
- Plus property tables in many modules.

### Plus

- [Audit](/wiki/Chado_Audit_Module/) - Database audit trail
- [Expression](/wiki/Chado_Expression_Module/) - Summaries of RNA and protein expression
- [Library](/wiki/Chado_Library_Module/) - Descriptions of molecular libraries
- [Phenotype](/wiki/Chado_Phenotype_Module/) - Phenotypic data
- [Phylogeny](/wiki/Chado_Phylogeny_Module/) - Organisms and phylogenetic trees

### Module Caveats

All modules are *blessed*, but some modules are *more blessed* than others.

The General, CV, Publication, Organism, Sequence and Companalysis modules are all widely used and cleanly designed. After that modules become less frequently used (Stock, Expression, Phenotype, Mage). Also several modules are not as cleanly separated as we would like them to be. Phenotypic data is spread over several modules. Organism and Phylogeny overlap. [CMap](/wiki/CMap/) is all about maps, but it does not use the Map module.

From Jeff Bowes, at XenBase:

As for Chado, we are more Chadoish than exactly Chado. We use the core modules with few changes - feature, cv, general, analysis. Although I prefer to add columns to tables when it is reasonable and limit the use of property tables (too many left outer joins). We use a slightly modified version of the phylogeny module. We have developed completely different modules for community, literature, anatomy and gene expression. If there is a PATO compatible Chado Phenotype solution we'd prefer to go with that. Although, it might cause problems that we have a separate anatomy module as opposed to using cvterm to store anatomy.

In other words the ideal is good, but implementation and usage is uneven. See the [2008 GMOD Community survey](/extras/2008GMODCommunitySurvey.html#Chado) for what gets used.

## Exploring the schema

Rather than simply listing out the modules and what is stored in them, we'll take a data-centric view and imagine what we want to store in our database, then learn the Chado way of storing it.

During this course you'll be working with genome annotation data from the [MAKER session](/wiki/MAKER_Tutorial/). We'll simplify this and start by considering that we have annotation on chromosomes that we want to store in our database. These are the sort of things we want to store:

- chromosomes
- genes
- gene predictions
- tRNAs
- BLAST matches

You may have worked with databases in the past where each type of thing you want to store is given its own table. That is, we'd have a table for genes, one for chromosomes, tRNAs, etc. The problem with this sort of design is that, as you encounter new types of things, you have to create new tables to store them. Also, many of these 'thing' tables are going to look very much alike.

Chado is what is a *generic* schema which, in effect, means that data are abstracted wherever possible to prevent duplication in both the design and data itself. So, instead of one table for each type of 'thing', we just have one table to hold 'things', regardless of their types. In the Chado world these are known as 'features'.

This brings us to the Sequence Module, which contains the central feature table.

### Sequence Module

[Sequence Module](/wiki/Chado_Sequence_Module/)

The sequence module is used to manage genomic features.

#### Features

Chado defines a *feature* to be a region of a biological polymer (typically a DNA, RNA, or a polypeptide molecule) or an aggregate of regions on this polymer. A region can be an entire chromosome, or a junction between two bases. Features are typed according to the [Sequence Ontology (SO)](http://www.sequenceontology.org/), they can be localized relative to other features, and they can form part-whole and other relationships with other features.

Features are stored in the [feature table](/wiki/Chado_Sequence_Module/#table-feature).

| Table: feature |      |            |         |             |     |
|----------------|------|------------|---------|-------------|-----|
| feature_id     | name | uniquename | type_id | is_analysis | ... |

Within this feature table we can store all types of features and keep track of their type with the type_id field. It's conceivable to store the named value of each type in this field, like 'gene', 'tRNA', etc. but this would be prone to things like spelling errors, not to mention disagreement of the definition of some of these terms.

So solve this, all features are linked to a specific type in a controlled vocabulary or ontology. These are stored in the cv module.

### CV (Controlled Vocabularies) Module

[Controlled Vocabulary Module Tables](http://gmod.org/Chado_CV_Module)

The CV module implements *controlled vocabularies* and their more complex cousins, *ontologies*.

#### Controlled Vocabularies

A *controlled vocabulary* (CV) is a list of terms from which a value must come. CVs are widely used in all databases, not just biological ones. Pull down menus are often used to present CVs to users in query or annotation interfaces.

\| [ZFIN's](http://zfin.org) Assay Type CV \| <img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/6/6d/ZfinAssayTypePullDown.png" width="231" height="260" alt="ZFIN&#39;s Assay Type CV" /> \|

#### Ontologies

Controlled vocabularies are simple lists of terms. *Ontologies* are terms plus rules and relationships between the terms. The Gene Ontology (GO) and Sequence Ontology (SO) are the two best known ontologies, but there are many more available from [OBO](http://www.obofoundry.org/).

Ontologies can be incredibly complex with many relationships between terms. Representing them and reasoning with them is non-trivial, but the CV module helps with both.

| [FlyBase](http://flybase.org) CV Term Viewer showing GO term "tissue regeneration" |
|----|
| <img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/d/d3/FlyBaseCVTermViewer.png" width="1067" height="604" alt="FlyBaseCVTermViewer.png" /> |

#### CVs and Ontologies in Chado

[Chado CV Module](/wiki/Chado_CV_Module/)

<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/b/b5/ChadoModulesCV.png" width="588" height="431" alt="ChadoModulesCV.png" />

(See the [CVTerm table](/wiki/Chado_CV_Module/#table-cvterm) referencing table list.)

Every other module depends on on the CV module. CVs and ontologies are central to Chado's design philosophy. Why?

##### Data Integrity

Using CVs (and enforcing their use as Chado does) ensures that your data stays consistent. For example, in the most simple case it prevents your database from using several different values all to mean the same thing (e.g., "unknown", "unspecified", "missing", "other", " ",...), and it prevents misspellings ("sagital" instead of "sagittal") and typos.

##### Data Portability and Standardization

If you are studying developmental processes and you use the Gene Ontology's *biological process* terms then your data can be easily shared *and integrated* with data from other researchers. If you create your set of terms or just enter free text (egads!), then it will require a lot of human intervention to convert your data to a standard nomenclature so it can be integrated with others.

Using an established ontology when one exists usually involves some compromises, but it greatly increases the usability of your data to others (and to yourself).

##### Complexity

Controlled vocabularies are not particularly complex - they are just lists of terms. Ontologies, however, can be very complex, as shown by the GO example above. This complexity could be ignored. You could, for example, convert GO to a controlled vocabulary - a very long list of terms. You would still have data integrity and portability, and it wouldn't be as complex.

It also would not be as powerful. Ontologies support reasoning about the terms in them and this can be very useful. With GO, for example, you can ask

Show me all genes involved in *anatomical structure development*

and get back genes directly tagged with *anatomical structure development*, plus any genes tagged with any of that term's sub-terms, from *organ development* to *regulation of skeletal muscle regeneration*. If you convert GO to just a list of terms, you can no longer answer that question.

The Chado CV Module supports such complex queries with ontologies by pre-calculating the *[transitive closure](/wiki/Chado_CV_Module/#transitive-closure)* of all terms in an ontology. There is a great explanation of transitive closure on the [Chado CV Module page](/wiki/Chado_CV_Module/#transitive-closure). Also see the description of these 3 tables:

- [cvterm](/wiki/Chado_CV_Module/#table-cvterm)
- [cvterm_relationship](/wiki/Chado_CV_Module/#table-cvterm_relationship)
- [cvtermpath](/wiki/Chado_CV_Module/#table-cvtermpath)

We won't go into any more detail on it here.

### Opening our sample database

    $ psql chado

### Our first example query

Up to this point we've seen how to store features using the feature table as well as rigidly define what types of things they are using the cv module tables. Here is an SQL example of how to query some very basic information about all gene features in our database:

``` de1
 SELECT gene.feature_id, gene.uniquename, gene.name
   FROM feature gene
        JOIN cvterm c ON gene.type_id = c.cvterm_id
  WHERE c.name = 'gene';
```

This should return something like:

     feature_id |                   uniquename                   |                      name
    ------------+------------------------------------------------+------------------------------------------------
            405 | maker-scf1117875582023-snap-gene-0.0           | maker-scf1117875582023-snap-gene-0.0
            409 | maker-scf1117875582023-snap-gene-0.3           | maker-scf1117875582023-snap-gene-0.3
            415 | genemark-scf1117875582023-abinit-gene-0.42     | genemark-scf1117875582023-abinit-gene-0.42
           1011 | maker-scf1117875582023-snap-gene-1.0           | maker-scf1117875582023-snap-gene-1.0
           1018 | maker-scf1117875582023-snap-gene-1.4           | maker-scf1117875582023-snap-gene-1.4
           1022 | maker-scf1117875582023-snap-gene-1.1           | maker-scf1117875582023-snap-gene-1.1
           1027 | maker-scf1117875582023-snap-gene-1.2           | maker-scf1117875582023-snap-gene-1.2
           1032 | maker-scf1117875582023-snap-gene-1.7           | maker-scf1117875582023-snap-gene-1.7
           1038 | maker-scf1117875582023-snap-gene-1.5           | maker-scf1117875582023-snap-gene-1.5
           1698 | snap_masked-scf1117875582023-abinit-gene-2.4   | snap_masked-scf1117875582023-abinit-gene-2.4
    ...

Type `q` to escape the listing.

Lists of things are great, but we're going to need to do a lot more with our genomic data than keep lists of features. First, we need to be able to identify them properly. This may seem straightforward, but creating one column per ID type in feature would be a bad idea, since any given feature could have dozens of different identifiers from different data sources. The General Module helps resolve this.

### General Module

The General module is about identifying things within this DB to the outside world, and identifying things from the outside world (i.e., other databases) within this database.

#### IDs

[General module tables](/wiki/Chado_General_Module/)

Biological databases have *public* and *private* IDs and they are usually different things.

##### Public IDs

These are shown on web pages and in publications. These are also known as *accession numbers*.

| GO + 0043565 = GO:0043565                 |
|-------------------------------------------|
| InterPro + IPR001356 = InterPro:IPR001356 |
| YourDB + whatever = YourDB:whatever       |

Public IDs tend to be *alternate keys* inside the database: they do uniquely identify objects in the database.

##### Private IDs

These are used inside the database and are not meant to be shown or published. Tend to be long integers. There are many more private IDs than public IDs.

Private IDs are used for *primary keys* and *foreign keys*.

Most DBMSs have built-in mechanisms for generating private IDs.

#### IDs in Chado

The [General module](/wiki/Chado_General_Module/) defines *public* IDs of

- items defined in this databases, and
- items defined in other databases, that are used or referenced in this database.

In fact, those two classes of IDs are defined in exactly the same way, in the [dbxref table](http://gmod.org/Chado_General_Module#Table:_dbxref).

In Chado every table (in every module) defines its own private IDs.

### Properties

So far we've only seen very basic information for each feature stored. Because the feature table was designed to be very generic and store all feature types, attributes specific to only some types can't be stored there. It wouldn't make sense, for example, to have a column called 'gene_product_name', since that column would be empty for all the features, like chromosomes, that aren't gene products.

These feature-specific attributes are known as 'properties' of a feature in Chado. They are stored in a table called [featureprop](/wiki/Chado_Sequence_Module/#table-featureprop).

| Table: featureprop |            |         |       |      |
|--------------------|------------|---------|-------|------|
| featureprop_id     | feature_id | type_id | value | rank |

You may have noticed that the featureprop table shares a 'type_id' column with the feature table. Properties of features are typed according to a controlled vocabulary just as the features themselves are. This helps to ensure that anyone using the same vocabularies are encoding their property assertions in the same way.

Using feature properties we can now describe our features as richly as needed, but our features are still independent of one another. Because many of the features we're storing have some sort of relationship to one another (such as genes and their polypeptide end-products), our schema needs to accommodate this.

#### Relationships

Relationships between features are stored in the [feature_relationship table](/wiki/Chado_Sequence_Module/#table-feature_relationship).

| Table: feature_relationship |            |           |         |      |     |
|-----------------------------|------------|-----------|---------|------|-----|
| feature_relationship_id     | subject_id | object_id | type_id | rank | ... |

Features can be arranged in graphs, e.g. "exon *part_of* transcript *part_of* gene"; If type is thought of as a verb, then each arc or edge makes a statement:

- Subject *verb* Object, or
- Child *verb* Parent, or
- Contained *verb* Container, or
- Subfeature *verb* Feature

Again, notice the use of controlled vocabularies (type_id) to define the relationship between features.

One might think of a relationship between a gene and chromosome as 'located_on', and store that as a feature_relationship entry between the two. If you did, pat yourself on the back for Chado-ish thinking, but there's a better way to handle locatable features, since a relationship entry alone wouldn't actually say WHERE the feature was located, only that it was.

#### Locations

Location describes where a feature is/comes from relative to another feature. Some features such as chromosomes are not localized in sequence coordinates, though contigs/assemblies which make up the chromosomes could be.

Locations are stored in the [featureloc table](/wiki/Chado_Sequence_Module/#table-featureloc), and a feature can have zero or more featureloc records. Features will have either

- one featureloc record, for localized features for which the location is known, or
- zero featureloc records, for unlocalized features such as chromosomes, or for features for which the location is not yet known, such as a gene discovered using classical genetics techniques.
- Features with multiple featurelocs are explained below.

(For a good explanation of how features are located in Chado see [Feature Locations](/wiki/Chado_Sequence_Module/#feature-locations). This explanation is excerpted from that.)

##### Interbase Coordinates

This is covered in more detail on the [GMOD web site](/wiki/Introduction_to_Chado/#interbase-coordinates).

<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/a/a0/Interbase.png" width="352" height="296" alt="Interbase.png" />

A featureloc record specifies an interval in *interbase sequence coordinates*, bounded by the fmin and fmax columns, each representing the lower and upper linear position of the *boundary* between bases or base pairs (with directionality indicated by the strand column).

Interbase coordinates were chosen over the base-oriented coordinate system because the math is easier, and it cleanly supports zero-length features such as splice sites and insertion points.

##### Location Chains

Chado supports *location chains*. For example, locating an exon relative to a contig that is itself localized relative to a chromosome. The majority of Chado instances will not require this flexibility; features are typically located relative to chromosomes or chromosomes arms.

The ability to store such localization networks or location graphs can be useful for unfinished genomes or parts of genomes such as heterochromatin, in which it is desirable to locate features relative to stable contigs or scaffolds, which are themselves localized in an unstable assembly to chromosomes or chromosome arms.

Localization chains do not necessarily only span assemblies - protein domains may be localized relative to polypeptide features, themselves localized to a transcript (or to the genome, as is more common). Chains may also span sequence alignments.

##### featureloc Table

Feature location information is stored in the [featureloc table](/wiki/Chado_Sequence_Module/#table-featureloc).

| Table: featureloc |            |               |      |      |     |
|-------------------|------------|---------------|------|------|-----|
| featureloc_id     | feature_id | srcfeature_id | fmin | rank | ... |

#### Example: Gene

**Note:** This example and some of the figures are extracted from *A Chado case study: an ontology-based modular schema for representing genome-associated biological information*, by Christopher J. Mungall, David B. Emmert, and the FlyBase Consortium (2007)

How is a "central dogma" gene represented in Chado?

<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/8/83/CentralDogma.png" width="347" height="370" alt="CentralDogma.png" />

How do we represent these exons, mRNAs, proteins, and there relationships between them?

<table>
<tbody>
<tr>
<td><table>
<thead>
<tr>
<th colspan="6">Table: feature</th>
</tr>
</thead>
<tbody>
<tr>
<th>feature _id</th>
<th>name</th>
<th>uniquename</th>
<th>type_id</th>
<th>is_ analysis</th>
<th></th>
</tr>
&#10;<tr>
<td>10456</td>
<td>exon 1</td>
<td>genex_exon1</td>
<td>(exon)</td>
<td>false</td>
<td></td>
</tr>
<tr>
<td>10457</td>
<td>exon 2</td>
<td>genex_exon2</td>
<td>(exon)</td>
<td>false</td>
<td></td>
</tr>
<tr>
<td>10458</td>
<td>exon 3</td>
<td>genex_exon3</td>
<td>(exon)</td>
<td>false</td>
<td></td>
</tr>
<tr>
<td>10459</td>
<td>exon 4</td>
<td>genex_exon4</td>
<td>(exon)</td>
<td>false</td>
<td></td>
</tr>
<tr>
<td>10460</td>
<td>exon 5</td>
<td>genex_exon5</td>
<td>(exon)</td>
<td>false</td>
<td></td>
</tr>
<tr>
<td>10461</td>
<td>exon 6</td>
<td>genex_exon6</td>
<td>(exon)</td>
<td>false</td>
<td></td>
</tr>
<tr>
<td>10462</td>
<td>exon 7</td>
<td>genex_exon7</td>
<td>(exon)</td>
<td>false</td>
<td></td>
</tr>
<tr>
<td>10463</td>
<td>mRNA-A</td>
<td>genex_mRNA-A</td>
<td>(mRNA)</td>
<td>false</td>
<td></td>
</tr>
<tr>
<td>10464</td>
<td>mRNA-B</td>
<td>genex_mRNA-B</td>
<td>(mRNA)</td>
<td>false</td>
<td></td>
</tr>
<tr>
<td>10465</td>
<td>protein-p2</td>
<td>genex_protein-p2</td>
<td>(polypeptide)</td>
<td>false</td>
<td></td>
</tr>
<tr>
<td>10466</td>
<td>protein-p1</td>
<td>genex_protein-p1</td>
<td>(polypeptide)</td>
<td>false</td>
<td></td>
</tr>
<tr>
<td>10467</td>
<td>gene X</td>
<td>genex</td>
<td>(gene)</td>
<td>false</td>
<td></td>
</tr>
</tbody>
</table></td>
<td><table>
<thead>
<tr>
<th colspan="6">Table: feature_relationship</th>
</tr>
</thead>
<tbody>
<tr>
<th>feature_ relationship _id</th>
<th>subject_id</th>
<th>object_id</th>
<th>type_id</th>
<th>rank</th>
<th></th>
</tr>
&#10;<tr>
<td>589</td>
<td>(exon 1)</td>
<td>(mRNA-A)</td>
<td>(part_of)</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>590</td>
<td>(exon 2)</td>
<td>(mRNA-A)</td>
<td>(part_of)</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>591</td>
<td>(exon 3)</td>
<td>(mRNA-A)</td>
<td>(part_of)</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>592</td>
<td>(exon 4)</td>
<td>(mRNA-A)</td>
<td>(part_of)</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>593</td>
<td>(exon 5)</td>
<td>(mRNA-A)</td>
<td>(part_of)</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>594</td>
<td>(exon 2)</td>
<td>(mRNA-B)</td>
<td>(part_of)</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>595</td>
<td>(exon 4)</td>
<td>(mRNA-B)</td>
<td>(part_of)</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>596</td>
<td>(exon 6)</td>
<td>(mRNA-B)</td>
<td>(part_of)</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>597</td>
<td>(exon 7)</td>
<td>(mRNA-B)</td>
<td>(part_of)</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>598</td>
<td>(protein-p2)</td>
<td>(mRNA-A)</td>
<td>(derives_from)</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>599</td>
<td>(protein-p1)</td>
<td>(mRNA-B)</td>
<td>(derives_from)</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>600</td>
<td>(mRNA-A)</td>
<td>(gene X)</td>
<td>(part_of)</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>601</td>
<td>(mRNA-B)</td>
<td>(gene X)</td>
<td>(part_of)</td>
<td>0</td>
<td></td>
</tr>
</tbody>
</table></td>
</tr>
</tbody>
</table>

#### Example: Computational Analysis

**Note:** This is example is based on an example by Scott Cain from an earlier Chado workshop.

You can store the results of computational analysis such as BLAST or BLAT runs in the sequence module. Here's an example of you could store a BLAST highest scoring pair (HSP) result.

With HSP results there are two reference sequences, which means two entries in the featureloc table. (The analysis and analysisfeature tables, in the Companalysis module, are used to store information about how the analysis was done and what scores resulted.)

<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/f/f6/CompAnalysisFeature.png" width="615" height="322" alt="CompAnalysisFeature.png" />

Every horizontal line becomes a record in the feature table, and every vertical line becomes a record in the feature_relationship table.

#### Other Feature Annotations

Link to any feature via [feature_id](/wiki/Chado_Sequence_Module/#table-feature):

- GO terms in [feature_cvterm](/wiki/Chado_Sequence_Module/#table-feature_cvterm)
- DB links in [feature_dbxref](/wiki/Chado_Sequence_Module/#table-feature_dbxref)
- Miscellaneous features in [featureprop](/wiki/Chado_Sequence_Module/#table-featureprop)
- Attribution in [feature_pub](/wiki/Chado_Sequence_Module/#table-feature_pub)

#### Extending Chado: Properties tables and new modules

Chado was built to be easily extensible. New functionality can be added by adding new modules. Both the Mage and the Stock modules were added after Chado had been out for a while. They both addressed needs that were either not addressed, or were inadequately addressed in the original release.

Chado can be tailored to an individual organization's needs by using *property tables*. Property tables are a means to virtually add new columns without having to modify the schema. Property tables are included in many modules.

Property tables are incredibly flexible, and they do make Chado extremely extensible, but they do so at a cost.

- The SQL to get attributes from property tables is much more complex, and
- It is more work to enforce constraints on data in properties tables then in regular columns.

# Practice

## Prerequisites

Using data from the [MAKER session](/wiki/MAKER_Tutorial/).

### PostgreSQL

Already installed PostgreSQL 8.4 via apt-get.

#### Edit config files

``` enter
  sudo bash
  cd /etc/postgresql/8.4/main/
  less pg_hba.conf
```

At the bottom of the file, we've already changed `ident sameuser` to `trust`. This means that anyone who is on the local machine is allowed to connect to any database. If you want to allow people to connect from other machines, their IP address or a combo of IP address and netmasks can be used to allow remote access.

Now (re)start the database server:

``` enter
  /etc/init.d/postgresql-8.4 restart
```

#### Create a gmod user

This has already been done on the image.

First, switch to the postgres user (it was created during the PostgreSQL package install):

``` dont
  su - postgres
  createuser gmod
    Shall the new role be a superuser? (y/n) y
  exit  # to leave postgres user shell
  exit  # to leave root shell
```

#### Installing [DBIx::DBStag](http://search.cpan.org/perldoc?DBIx::DBStag) by hand

In the previous course, this was installed by hand, but in this server it is installed already. It is moderately tricky, because it is difficult to install by CPAN but is easy to install "by hand."

### [BioPerl](/wiki/BioPerl/)

Version 1.6 already installed.

### Apache

Was installed during the OS install.

### Let's Go!

### Environment Variables

in `~/.profile` add:

``` enter
  GMOD_ROOT='/usr/local/gmod'
  export GMOD_ROOT
```

and source the profile:

``` enter
  source ~/.profile
```

## Installing GMOD

``` enter
  cd ~/Documents/Software/schema/chado/
  perl Makefile.PL
```

Trying again:

     perl Makefile.PL

     Use values in '/home/gmod/Documents/Software/schema/chado/build.conf'? [Y] n

This allows you to specify Pythium when you are asked for a default organism.

     > "Pythium" for the default organism

Just hit enter when it asks for a password for user gmod.

This `Makefile.PL` does quite a bit of stuff to get the installation ready. Among other things it:

- Sets up a variety of database user parameters
- Prepares the SQL files for installation
- Copies [GMODTools](/wiki/GMODTools/) programs from another part of the Subversion repository (this is done for you when you get a gmod release)
- It can rebuild [Class::DBI](http://search.cpan.org/perldoc?Class::DBI) api for [Chado](/wiki/Chado/), but isn't now (they are prebuilt for the default schema)
- All the 'normal' stuff that would happen when running `Makefile.PL`, like copying `lib` and `bin` files to be ready for installation
- Warn you if `GO_ROOT` is not set (it does this, but it probably scrolled off the screen, but it doesn't matter anyway, because `GO_ROOT` only needs to be set if go-perl is not installed in the normal perl library path).

<!-- -->

     make
     sudo make install
     make load_schema
     make prepdb
     rm -rf ./tmp
     make ontologies
     Available ontologies:
     [1] Relationship Ontology
     [2] Sequence Ontology
     [3] Gene Ontology
     [4] Chado Feature Properties
     [5] Cell Ontology
     [6] Plant Ontology

     Which ontologies would you like to load (Comma delimited)? [0]  1,2,4

You can pick any ontologies you want, but GO will take over an hour to install, and it doesn't matter to much what you pick, because we are going to be blowing this database away soon anyway.

### Saving your progress to this point

It is generally a good idea to save your progress when you are done loading ontologies before you've attempted to load any other data. That way, if something goes wrong, it is very easy to restore to this point. To make a db dump, do this:

     pg_dump chado | bzip2 -c --best > db_w_ontologies.bz2

The `-c` tells `bzip2` to take input on standard in and spit it out on `stdout`. To restore from a dump, drop and recreate the database and then uncompress the dump into it, like this:

``` dont
  dropdb chado
  createdb chado
  bzip2 -dc db_w_ontologies.bz2 | psql chado
```

But you don't need to do any of that, because I've provided you with a dump with only ontologies in it.

### A Note about installing GO

We think this problem is now fixed.

There is a bug in either the go-perl parser or more likely in `stag_storenode.pl` that shows itself when installing GO. The problem is that it changes the ownership of the 'part_of' relationship term from the relationship ontology to GO. The result is that both [Apollo](/wiki/Apollo/) (I think) and the [GFF3](/wiki/GFF3/) loader will fail when it can't find the part_of term. The easiest way to fix this is by issuing a SQL command in the `psql` shell:

``` de1
  UPDATE cvterm SET cv_id = (SELECT cv_id FROM cv WHERE name='relationship')
    WHERE name='part_of' AND cv_id IN (SELECT cv_id FROM cv WHERE name='gene_ontology');
```

But we don't have to do that now because we didn't load GO.

### A Note about Redos

If at some point you feel like you want to rebuild your database from scratch, you need to get rid of the temporary directory where ontology files are stored. You can either do this with `rm -rf ./tmp` **(be very careful about that `./` in front of `tmp`)** or with a make target that was designed for this: `make rm_locks`, which only gets rid of the lock files but leaves the ontology files in place.

### Reload a new copy of the DB with GO + other ontologies in it

``` enter
cd
dropdb chado
createdb chado
bzip2 -dc ontologies_only.bz2 | psql chado
```

## Preparing GFF data for loading

Issues:

- splitting 'annotations' from 'computational analysis'
- very large files
- fasta → gff
- utility scripts for various preparation activities

### Working with Large GFF files

Large files (more than 3-500,000 rows) can cause headaches for the [GFF3](/wiki/GFF3/) bulk loader, but genome annotation GFF3 files can frequently be millions of lines. What to do? The script `gmod_gff3_preprocessor.pl` will help with this, both by splitting the files in to reasonable size chunks and sorting the output so that it make sense.

Note that if your files are already sorted (and in this case, that means that all parent features come before their child features and lines that share IDs (like CDSes sometimes do) are together), then all you need to do is split your files. Frequently files are already sorted and avoiding sorting is good for two reasons:

1.  It takes a long time to do the sort compared to the split (it parses every line, loads it into temporary tables and pulls out lines via query to rebuild the GFF file)
2.  The sorting process makes it more difficult to read the resulting GFF, since the parent feature will no longer be near the child features in the GFF file. Chado doesn't care about that but you might.

### Minor Edit

This has already been done.

The [BioPerl](/wiki/BioPerl/) code that parses the GFF has a few problems with standard GFF3, so we'll fix the GFF file from the [MAKER session](/wiki/MAKER_Tutorial/) (`scf1117875582023.gff`) to make the loader happy. These two lines:

     ##genome-build maker genome::1.00
     ##sequence-region scf1117875582023 1 719819

need to be deleted. I'll work on fixing BioPerl to deal with this more gracefully.

### Loading GFF3

Working with the large number of files that come out of the preprocessor can be a bit of a headache, so I've 'developed' a few tricks. Basically, I make a bash script that will execute all of the loads at once. The easy way (for me) to do this is:

``` enter
  ls *.gff3 > load.sh
  vi load.sh
```

[A word on text editors such as vi](/wiki/Linux_Text_Editors/).

and then use vim regex goodness to write the loader commands into every line of the file:

     :% s/^/gmod_bulk_load_gff3.pl -a --skip_vacuum -g /

which puts the command at the beginning every line. The `skip_vacuum` option tells the loader not to do a `VACUUM ANALYZE` after it is done running. The `-a` tells the loader that it is working with analysis results, so the scores need to be store in the companalysis module. While the genes file are not really analysis results, I faked them to look like FgenesH results so that Apollo would have something to work with. Then I manually edit the file to add and remove the few modifications I need:

- Remove the `-a` from the `chromosome` line (it isn't an analysis result)
- Add `--noexon` to the genes file (since it contains both CDS and exon features, I don't want the loader to create exon features from CDS features).

Then I add `#!/bin/bash` at the top of the file (which isn't actually needed) and run

     bash load.sh

and it loads all of the files sequentially. I have done this with 60-70 files at a time, letting the loader run for a few days(!)

### Capturing the output to check for problems

If you are going to let a load run a very long time, you probably should capture the output to check for problems. There are two ways to do this:

- run inside the `screen` command:

  screen -S loader

which creates a new 'screen' separate from your login. Then execute the load command in the screen. To exit the screen but let your load command continue running in it, type `ctrl-a` followed by a `d` (to detach) and you get your original terminal back. To reconnect to the loader screen, type

     screen -R loader</tt>

- capture `stdout` and `stderr` to a file

When you run the load command, you can use redirection to collect the `stdout` and `stderr` to a file:

     bash load.sh >& load.output

### Really loading data

OK, let's put the data into chado:

``` enter
  cd ~/Documents/Data/maker/example2_pyu/finished.maker.output/finished_datastore/scf1117875582023
  cp scf1117875582023.gff ~
  cd
  gmod_bulk_load_gff3.pl -g scf1117875582023.gff
```

This should not work (yet!)

#### Adding our organism

We told the installer that we were going to use an organism named "Pythium", but Chado doesn't know about it. We need to add it to the database:

     psql chado
     chado> SELECT * FROM organism;
     chado> INSERT INTO organism ( abbreviation, genus, species, common_name) VALUES ('P.ultimum','Pythium','ultimum','Pythium');
     chado> \q

#### Try again

     gmod_bulk_load_gff3.pl -g scf1117875582023.gff

Oops. Forgot to edit the GFF file

     gedit scf1117875582023.gff

[A word on text editors such as gedit](/wiki/Linux_Text_Editors/).

Remove the `#` line from [MAKER](/wiki/MAKER/) that the loader can't cope with. **Remove** this line

    ##sequence-region scf1117875582023 1 719819</tt>

Keep slugging:

     gmod_bulk_load_gff3.pl -g scf1117875582023.gff

Doh! The loader is trying to tell us that this looks like analysis data (that is, data produced by computer rather than humans).

We need to tell the loader that it is in fact analysis results:

     gmod_bulk_load_gff3.pl -a -g scf1117875582023.gff

The name of the data file is `GMOD_sample_data.gff`, as distributed in the zipped sample data at the beginning.

Kill, *kill*, **kill!** (ctrl-c) the load as soon as you see this message:

    There are both CDS and exon features in this file, but
    you did not set the --noexon option, which you probably want.
    Please see `perldoc gmod_bulk_load_gff3.pl for more information.

Argh! Now the loader is pointing out that this GFF file has both exons and CDS features and Chado prefers something a little different. While the loader will load this data as written, it won't be "standard." Instead, we'll add the `--noexon` option (which tells the loader not to create exon features from the CDS features, since we already have them). One (at least) more time:

     gmod_bulk_load_gff3.pl -a -g scf1117875582023.gff --noexon

Success! (Probably.) If this failed, when rerun, we may need the `--recreate_cache` option, which recreates a "temporary" table that the loader uses to keep track of IDs.

## Loading other data

[Chado XML](/wiki/Chado_XML/) and [XORT](/wiki/XORT/)

# Chado for Expression, Genotype, Phenotype, and Natural Diversity

This section is about some of the lesser used Chado Modules.

## Expression

From an organism database point of view, expression is about turning this:

<table>
<tbody>
<tr>
<td><img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/thumb/8/80/ZfinGSC.jpg/200px-ZfinGSC.jpg" width="200" height="201" alt="ZfinGSC.jpg" /></td>
<td>Fig. S5 Synergistic effect of zdia2 sMO and profilin I tMO. Embryos were injected with 8 ng zdia2 sMO (A and B) or co-injected with 4 ng zdia2 sMO and 4 ng profilin I tMO (C and D). Embryos were incubated until tail bud stage (10 hpf), fixed and stained with ntl and gsc riboprobe. Photographs were taken for side view (A and C) and dorsal view (B and D) after WISH.
<p>From <a href="http://dx.doi.org/10.1371/journal.pone.0003439">Lai <em>et al.</em>, 2008 - Diaphanous-related formin 2 and profilin I are required for gastrulation cell movements. PLoS One 3(10):e3439</a></p></td>
</tr>
</tbody>
</table>

Into this:

| Gene | Fish                                    | Stage | Anatomy          | Assay |
|------|-----------------------------------------|-------|------------------|-------|
| gsc  | wild type (unspecified), MO:diaph2,pfn1 | Bud   | prechordal plate | ISH   |
| gsc  | wild type (unspecified), MO:diaph2      | Bud   | prechordal plate | ISH   |
| ntla | wild type (unspecified), MO:diaph2,pfn1 | Bud   | notochord        | ISH   |
| ntla | wild type (unspecified), MO:diaph2,pfn1 | Bud   | tail bud         | ISH   |
| ntla | wild type (unspecified), MO:diaph2      | Bud   | notochord        | ISH   |
| ntla | wild type (unspecified), MO:diaph2      | Bud   | tail bud         | ISH   |

\| From [ZFIN: Figure: *Lai et al.*, 2008, Fig. S5](http://zfin.org/cgi-bin/webdriver?MIval=aa-fxfigureview.apg&OID=ZDB-FIG-081103-25) \| \| \| \| \|

### What defines an expression pattern?

Expression could include a lot of different things, and what it includes depends on the community:

Gene, or Transcript, or Protein, or ...\
What are we measuring?

Stage\
Store single stages, or stage windows?

What do stage windows or adjacent stages mean: throughout window, or we aren't sure on the stage (high-throughput)

Strain / Genotype\
What geneotype did we see this on.

Anatomy\
Does "expressed in brain" mean expressed in all, most, or somewhere in brain?

Assay\
ISN, antibody, probe, ...

Source\
Publication, high-throughput screen, lab, project, ...

Genotype

Environment

Pattern\
Do you want to keep track of homogeneous, graded, spotty

Not Expressed\
Do you keep track of absence? If so, what does it mean? (not *detected*)

Image\
Is an image required or optional?

Strength\
What do strengths mean across different experiments?

### How does Chado deal with this variety?

*Post-composition*, which is a very Chadoish way of doing things.

- Embrace a minimal definition of what an expression pattern is. In Chado, all that is required is a *name*, e.g., *SLC21A in GMOD Summer School Participant kidney after 4 days in Durham in July 2009*, or just "GMOD0002347".
- You can also provide a description. If your name is "GMOD0002347", this may be a good idea
- Details are then hung off that.

### FlyBase Example

A specific example from FlyBase:

Here is an example of a simple case of the sort of data that [FlyBase](http://flybase.org) curates.

The *dpp* transcript is expressed in embryonic stage 13-15 in the cephalic segment as reported in a [paper by Blackman *et al.* in 1991](http://flybase.bio.indiana.edu/reports/FBrf0053806.html).

This would be implemented in the expression module by linking the *dpp* transcript feature to expression via [feature_expression](/wiki/Chado_Tables/#table-feature_expression). We would then link the following cvterms to the expression using [expression_cvterm](#table-expression_cvterm):

- *embryonic stage 13* where the cvterm_type would be stage and the rank=0
- *embryonic stage 14* where the cvterm_type would be stage and the rank=1
- *embryonic stage 15* where the cvterm_type would be stage and the rank=1
- *cephalic segment* where the cvterm_type would be anatomy and the rank=0
- *in situ hybridization* where the cvterm_type would be assay and the rank=0

Translation

In FlyBase, this would be a single expression record, with 5 Ontology/CV terms attached to it.

- 1 saying what anatomy the expression is for - *cephalic segment*
- 1 saying that the assay type was *in situ hybridization*
- 1 each for each of the 3 stages - *embryonic stages 13, 14, 15*

And

- 1 record saying this expression pattern is for *dpp*.
- 1 record saying this expression pattern is from [Blackman *et al.* in 1991](http://flybase.bio.indiana.edu/reports/FBrf0053806.html).

### Chado Allows

The Expression module table design allows each expression pattern to have

- 1 name
- 0, 1 or more
  - Publications / Sources
  - Features
  - Images
  - Anatomy terms
  - Stages
  - Assay types
  - Any other CV/Ontology term (e.g., detected, not detected)

Two Key Points

1.  **Chado can support whatever your community decides your definition of an expression pattern is.**
2.  **However, Chado will not enforce that definition for you.**

If you require an expression pattern to have

- 1 name
- 1 publication/source
- 1 Feature
- 1 anatomy term
- 1 stage
- 1 assay type
- 1 detected / not detected flag
- 0, 1 or more images

then you will have to write a script to check that.

### Table: expression

| F-Key | Name          | Type          | Description       |
|-------|---------------|---------------|-------------------|
|       | expression_id | serial        | *PRIMARY KEY*     |
|       | uniquename    | text          | *UNIQUE NOT NULL* |
|       | md5checksum   | character(32) |                   |
|       | description   | text          |                   |

expression Structure

Tables referencing this one via Foreign Key Constraints:

- [expression_cvterm](#table-expression_cvterm), [expression_image](/wiki/Chado_Tables/#table-expression_image), [expression_pub](/wiki/Chado_Tables/#table-expression_pub), [expressionprop](/wiki/Chado_Tables/), [feature_expression](/wiki/Chado_Tables/#table-feature_expression), [wwwuser_expression](/wiki/Chado_Tables/#table-wwwuser_expression)

### Table: expression_cvterm

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | expression_cvterm_id | serial | *PRIMARY KEY* |
| [expression](#table-expression) | expression_id | integer | *UNIQUE#1 NOT NULL* |
| [cvterm](/wiki/Chado_Tables/#table-cvterm) | cvterm_id | integer | *UNIQUE#1 NOT NULL* |
|  | rank | integer | *NOT NULL* |
| [cvterm](/wiki/Chado_Tables/#table-cvterm) | cvterm_type_id | integer | *UNIQUE#1 NOT NULL* |

expression_cvterm Structure

Tables referencing this one via Foreign Key Constraints:

- [expression_cvtermprop](/wiki/Chado_Tables/)

## Genotype

Defined in the [Chado Genetic Module](/wiki/Chado_Genetic_Module/).

A *genotype* in Chado is basically a *name*, with a pile of *features* associated to it.

This used to mean a set of alleles.

Not sure how strains have been handled

In the era of high-throughput sequencing, this may be much more detailed.

### Table: genotype

Genetic context. A genotype is defined by a collection of features, mutations, balancers, deficiencies, haplotype blocks, or engineered constructs.

<table>
<caption>genotype Structure</caption>
<thead>
<tr>
<th>F-Key</th>
<th>Name</th>
<th>Type</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td></td>
<td>genotype_id</td>
<td>serial</td>
<td><em>PRIMARY KEY</em></td>
</tr>
<tr>
<td></td>
<td>name</td>
<td>text</td>
<td><em></em><br />
<br />
Optional alternative name for a genotype, for display purposes.</td>
</tr>
<tr>
<td></td>
<td>uniquename</td>
<td>text</td>
<td><em>UNIQUE NOT NULL</em><br />
<br />
The unique name for a genotype; typically derived from the features making up the genotype.</td>
</tr>
<tr>
<td></td>
<td>description</td>
<td>character varying(255)</td>
<td><em></em></td>
</tr>
</tbody>
</table>

genotype Structure

Tables referencing this one via Foreign Key Constraints:

- [feature_genotype](/wiki/Chado_Tables/#table-feature_genotype), [phendesc](/wiki/Chado_Tables/#table-phendesc), [phenotype_comparison](/wiki/Chado_Tables/#table-phenotype_comparison), [phenstatement](/wiki/Chado_Tables/#table-phenstatement), [stock_genotype](/wiki/Chado_Tables/#table-stock_genotype), [wwwuser_genotype](/wiki/Chado_Tables/#table-wwwuser_genotype)

### Table: feature_genotype

<table>
<caption>feature_genotype Structure</caption>
<thead>
<tr>
<th>F-Key</th>
<th>Name</th>
<th>Type</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td></td>
<td>feature_genotype_id</td>
<td>serial</td>
<td><em>PRIMARY KEY</em></td>
</tr>
<tr>
<td><p><a href="/wiki/Chado_Tables/#table-feature">feature</a></p></td>
<td>feature_id</td>
<td>integer</td>
<td><em>UNIQUE#1 NOT NULL</em></td>
</tr>
<tr>
<td><p><a href="#table-genotype">genotype</a></p></td>
<td>genotype_id</td>
<td>integer</td>
<td><em>UNIQUE#1 NOT NULL</em></td>
</tr>
<tr>
<td><p><a href="/wiki/Chado_Tables/#table-feature">feature</a></p></td>
<td>chromosome_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
<br />
A feature of SO type "chromosome".</td>
</tr>
<tr>
<td></td>
<td>rank</td>
<td>integer</td>
<td><em>UNIQUE#1 NOT NULL</em><br />
<br />
rank can be used for n-ploid organisms or to preserve order.</td>
</tr>
<tr>
<td></td>
<td>cgroup</td>
<td>integer</td>
<td><em>UNIQUE#1 NOT NULL</em><br />
<br />
Spatially distinguishable group. group can be used for distinguishing the chromosomal groups, for example (RNAi products and so on can be treated as different groups, as they do not fall on a particular chromosome).</td>
</tr>
<tr>
<td><p><a href="/wiki/Chado_Tables/#table-cvterm">cvterm</a></p></td>
<td>cvterm_id</td>
<td>integer</td>
<td><em>UNIQUE#1 NOT NULL</em></td>
</tr>
</tbody>
</table>

feature_genotype Structure

## Environment

Also defined in the [Chado Genetic Module](/wiki/Chado_Genetic_Module/).

### Table: environment

The environmental component of a phenotype description.

| F-Key | Name           | Type   | Description       |
|-------|----------------|--------|-------------------|
|       | environment_id | serial | *PRIMARY KEY*     |
|       | uniquename     | text   | *UNIQUE NOT NULL* |
|       | description    | text   |                   |

environment Structure

Tables referencing this one via Foreign Key Constraints:

- [environment_cvterm](#table-environment_cvterm), [phendesc](/wiki/Chado_Tables/#table-phendesc), [phenotype_comparison](/wiki/Chado_Tables/#table-phenotype_comparison), [phenstatement](/wiki/Chado_Tables/#table-phenstatement)

### Table: environment_cvterm

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | environment_cvterm_id | serial | *PRIMARY KEY* |
| [environment](#table-environment) | environment_id | integer | *UNIQUE#1 NOT NULL* |
| [cvterm](/wiki/Chado_Tables/#table-cvterm) | cvterm_id | integer | *UNIQUE#1 NOT NULL* |

environment_cvterm Structure

## Phenotype, Natural Diversity and Atlas Support

Phenotypes, natural diversity, and atlas support are all areas of future work in Chado. Chado does have a phenotype module, but it has not aged as well as other modules. It's support for natural diversity is limited to what is implemented in the genotype, environment, and phenotype modules. This is not robust enough to deal with studie that are frequently done in the plant community, and are increasingly done in animal communities as well.

To address this there are several efforts currently underway. The [Aniseed project](http://aniseed-ibdm.univ-mrs.fr/) includes 4 dimensional anatomy, expression, and cell fate graphical atlases. Aniseed is currently in the process of reimplementing itself to use Chado. This work is likely to lead to contributions back to GMOD (both in Chado and a web interface) to better support these types of atlases.

Better natural diversity support will be added in the coming year. [NESCent](http://nescent.org) has developed a prototype natural diversity Chado module based on the [GDPDM](http://www.maizegenetics.net/gdpdm/), that will added robust support for natural diversity data.

# Resources

- [Chado](/wiki/Chado/)
- [GMOD-Schema Mailing list](/wiki/GMOD_Mailing_Lists/)
- *[A Chado case study: an ontology-based modular schema for representing genome-associated biological information](https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/5/59/A_Chado_Case_Study.pdf)*
