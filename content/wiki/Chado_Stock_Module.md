---
title: "Chado Stock Module"
date: 2015-02-18
---

# Introduction

The stock module was designed to store information about stock collections in a laboratory. What is called a *stock* could also be called a *strain* or an *accession*. There is a lot in common between a *Drosophila* stock and a Saccharomyces *strain* and an *Arabidopsis* line. They all come from some taxon, have genotypes, physical locations in the lab, some conceivable relationship with a publication, some conceivable relationship with a sequence feature (such as a transgene), and could be described by some ontology term.

It may be that not all critical details about your collection are accommodated, if this is the case it should not be difficult to extend for your own purposes.

# Tables

## Table: stock

Any stock can be globally identified by the combination of organism, uniquename and stock type. A stock is the physical entities, either living or preserved, held by collections. Stocks belong to a collection; they have IDs, type, organism, description and may have a genotype.

<table>
<caption>stock Structure</caption>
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
<td>stock_id</td>
<td>serial</td>
<td><em>PRIMARY KEY</em></td>
</tr>
<tr>
<td><p><a href="/wiki/Chado_Tables/#table-dbxref">dbxref</a></p></td>
<td>dbxref_id</td>
<td>integer</td>
<td><em></em><br />
<br />
The dbxref_id is an optional primary stable identifier for this stock. Secondary identifiers and external dbxrefs go in table: stock_dbxref.</td>
</tr>
<tr>
<td><p><a href="/wiki/Chado_Tables/#table-organism">organism</a></p></td>
<td>organism_id</td>
<td>integer</td>
<td><em>UNIQUE#1 NOT NULL</em><br />
<br />
The organism_id is the organism to which the stock belongs. This column is mandatory.</td>
</tr>
<tr>
<td></td>
<td>name</td>
<td>character varying(255)</td>
<td><em></em><br />
<br />
The name is a human-readable local name for a stock.</td>
</tr>
<tr>
<td></td>
<td>uniquename</td>
<td>text</td>
<td><em>UNIQUE#1 NOT NULL</em></td>
</tr>
<tr>
<td></td>
<td>description</td>
<td>text</td>
<td><em></em><br />
<br />
The description is the genetic description provided in the stock list.</td>
</tr>
<tr>
<td><p><a href="/wiki/Chado_Tables/#table-cvterm">cvterm</a></p></td>
<td>type_id</td>
<td>integer</td>
<td><em>UNIQUE#1 NOT NULL</em><br />
<br />
The type_id foreign key links to a controlled vocabulary of stock types. The would include living stock, genomic DNA, preserved specimen. Secondary cvterms for stocks would go in stock_cvterm.</td>
</tr>
<tr>
<td></td>
<td>is_obsolete</td>
<td>boolean</td>
<td><em>NOT NULL DEFAULT false</em></td>
</tr>
</tbody>
</table>

stock Structure

Tables referencing this one via Foreign Key Constraints:

- [stock_cvterm](/wiki/Chado_Tables/#table-stock_cvterm)

<!-- -->

- [stock_dbxref](/wiki/Chado_Tables/#table-stock_dbxref)

<!-- -->

- [stock_genotype](/wiki/Chado_Tables/#table-stock_genotype)

<!-- -->

- [stock_pub](/wiki/Chado_Tables/#table-stock_pub)

<!-- -->

- [stock_relationship](/wiki/Chado_Tables/#table-stock_relationship)

<!-- -->

- [stockcollection_stock](/wiki/Chado_Tables/#table-stockcollection_stock)

<!-- -->

- [stockprop](/wiki/Chado_Tables/#table-stockprop)

------------------------------------------------------------------------

## Table: stock_cvterm

stock_cvterm links a stock to cvterms. This is for secondary cvterms; primary cvterms should use stock.type_id.

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | stock_cvterm_id | serial | *PRIMARY KEY* |
| [stock](/wiki/Chado_Tables/#table-stock) | stock_id | integer | *UNIQUE#1 NOT NULL* |
| [cvterm](/wiki/Chado_Tables/#table-cvterm) | cvterm_id | integer | *UNIQUE#1 NOT NULL* |
| [pub](/wiki/Chado_Tables/#table-pub) | pub_id | integer | *UNIQUE#1 NOT NULL* |

stock_cvterm Structure

------------------------------------------------------------------------

## Table: stock_dbxref

stock_dbxref links a stock to dbxrefs. This is for secondary identifiers; primary identifiers should use stock.dbxref_id.

<table>
<caption>stock_dbxref Structure</caption>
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
<td>stock_dbxref_id</td>
<td>serial</td>
<td><em>PRIMARY KEY</em></td>
</tr>
<tr>
<td><p><a href="/wiki/Chado_Tables/#table-stock">stock</a></p></td>
<td>stock_id</td>
<td>integer</td>
<td><em>UNIQUE#1 NOT NULL</em></td>
</tr>
<tr>
<td><p><a href="/wiki/Chado_Tables/#table-dbxref">dbxref</a></p></td>
<td>dbxref_id</td>
<td>integer</td>
<td><em>UNIQUE#1 NOT NULL</em></td>
</tr>
<tr>
<td></td>
<td>is_current</td>
<td>boolean</td>
<td><em>NOT NULL DEFAULT true</em><br />
<br />
The is_current boolean indicates whether the linked dbxref is the current -official- dbxref for the linked stock.</td>
</tr>
</tbody>
</table>

stock_dbxref Structure

------------------------------------------------------------------------

## Table: stock_genotype

Simple table linking a stock to a genotype. Features with genotypes can be linked to stocks thru feature_genotype -\> genotype -\> stock_genotype -\> stock.

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | stock_genotype_id | serial | *PRIMARY KEY* |
| [stock](/wiki/Chado_Tables/#table-stock) | stock_id | integer | *UNIQUE#1 NOT NULL* |
| [genotype](/wiki/Chado_Tables/#table-genotype) | genotype_id | integer | *UNIQUE#1 NOT NULL* |

stock_genotype Structure

------------------------------------------------------------------------

## Table: stock_pub

Provenance. Linking table between stocks and, for example, a stocklist computer file.

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | stock_pub_id | serial | *PRIMARY KEY* |
| [stock](/wiki/Chado_Tables/#table-stock) | stock_id | integer | *UNIQUE#1 NOT NULL* |
| [pub](/wiki/Chado_Tables/#table-pub) | pub_id | integer | *UNIQUE#1 NOT NULL* |

stock_pub Structure

------------------------------------------------------------------------

## Table: stock_relationship

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | stock_relationship_id | serial | *PRIMARY KEY* |
| [stock](/wiki/Chado_Tables/#table-stock) | subject_id | integer | *UNIQUE#1 NOT NULL* |
| [stock](/wiki/Chado_Tables/#table-stock) | object_id | integer | *UNIQUE#1 NOT NULL* |
| [cvterm](/wiki/Chado_Tables/#table-cvterm) | type_id | integer | *UNIQUE#1 NOT NULL* |
|  | value | text |  |
|  | rank | integer | *UNIQUE#1 NOT NULL* |

stock_relationship Structure

Tables referencing this one via Foreign Key Constraints:

- [stock_relationship_pub](/wiki/Chado_Tables/#table-stock_relationship_pub)

------------------------------------------------------------------------

## Table: stock_relationship_pub

Provenance. Attach optional evidence to a stock_relationship in the form of a publication.

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | stock_relationship_pub_id | serial | *PRIMARY KEY* |
| [stock_relationship](/wiki/Chado_Tables/#table-stock_relationship) | stock_relationship_id | integer | *UNIQUE#1 NOT NULL* |
| [pub](/wiki/Chado_Tables/#table-pub) | pub_id | integer | *UNIQUE#1 NOT NULL* |

stock_relationship_pub Structure

------------------------------------------------------------------------

## Table: stockcollection

The lab or stock center distributing the stocks in their collection.

<table>
<caption>stockcollection Structure</caption>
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
<td>stockcollection_id</td>
<td>serial</td>
<td><em>PRIMARY KEY</em></td>
</tr>
<tr>
<td><p><a href="/wiki/Chado_Tables/#table-cvterm">cvterm</a></p></td>
<td>type_id</td>
<td>integer</td>
<td><em>UNIQUE#1 NOT NULL</em><br />
<br />
type_id is the collection type cv.</td>
</tr>
<tr>
<td><p><a href="/wiki/Chado_Tables/#table-contact">contact</a></p></td>
<td>contact_id</td>
<td>integer</td>
<td><em></em><br />
<br />
contact_id links to the contact information for the collection.</td>
</tr>
<tr>
<td></td>
<td>name</td>
<td>character varying(255)</td>
<td><em></em><br />
<br />
name is the collection.</td>
</tr>
<tr>
<td></td>
<td>uniquename</td>
<td>text</td>
<td><em>UNIQUE#1 NOT NULL</em><br />
<br />
uniqename is the value of the collection cv.</td>
</tr>
</tbody>
</table>

stockcollection Structure

Tables referencing this one via Foreign Key Constraints:

- [stockcollection_stock](/wiki/Chado_Tables/#table-stockcollection_stock)

<!-- -->

- [stockcollectionprop](/wiki/Chado_Tables/#table-stockcollectionprop)

------------------------------------------------------------------------

## Table: stockcollection_stock

stockcollection_stock links a stock collection to the stocks which are contained in the collection.

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | stockcollection_stock_id | serial | *PRIMARY KEY* |
| [stockcollection](/wiki/Chado_Tables/#table-stockcollection) | stockcollection_id | integer | *UNIQUE#1 NOT NULL* |
| [stock](/wiki/Chado_Tables/#table-stock) | stock_id | integer | *UNIQUE#1 NOT NULL* |

stockcollection_stock Structure

------------------------------------------------------------------------

## Table: stockcollectionprop

The table stockcollectionprop contains the value of the stock collection such as website/email URLs; the value of the stock collection order URLs.

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | stockcollectionprop_id | serial | *PRIMARY KEY* |
| [stockcollection](/wiki/Chado_Tables/#table-stockcollection) | stockcollection_id | integer | *UNIQUE#1 NOT NULL* |
| [cvterm](/wiki/Chado_Tables/#table-cvterm) | type_id | integer | *UNIQUE#1 NOT NULL* |
|  | value | text |  |
|  | rank | integer | *UNIQUE#1 NOT NULL* |

stockcollectionprop Structure

------------------------------------------------------------------------

## Table: stockprop

A stock can have any number of slot-value property tags attached to it. This is an alternative to hardcoding a list of columns in the relational schema, and is completely extensible. There is a unique constraint, stockprop_c1, for the combination of stock_id, rank, and type_id. Multivalued property-value pairs must be differentiated by rank.

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | stockprop_id | serial | *PRIMARY KEY* |
| [stock](/wiki/Chado_Tables/#table-stock) | stock_id | integer | *UNIQUE#1 NOT NULL* |
| [cvterm](/wiki/Chado_Tables/#table-cvterm) | type_id | integer | *UNIQUE#1 NOT NULL* |
|  | value | text |  |
|  | rank | integer | *UNIQUE#1 NOT NULL* |

stockprop Structure

Tables referencing this one via Foreign Key Constraints:

- [stockprop_pub](/wiki/Chado_Tables/#table-stockprop_pub)

------------------------------------------------------------------------

## Table: stockprop_pub

Provenance. Any stockprop assignment can optionally be supported by a publication.

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | stockprop_pub_id | serial | *PRIMARY KEY* |
| [stockprop](/wiki/Chado_Tables/#table-stockprop) | stockprop_id | integer | *UNIQUE#1 NOT NULL* |
| [pub](/wiki/Chado_Tables/#table-pub) | pub_id | integer | *UNIQUE#1 NOT NULL* |

stockprop_pub Structure

------------------------------------------------------------------------
