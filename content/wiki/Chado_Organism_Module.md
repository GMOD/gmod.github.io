---
title: "Chado Organism Module"
date: 2015-02-18
---

# Introduction

The organism module is designed to hold information about a given species, as such it is fairly simple.

# More Information

See the page on the related [Phylogeny module](/wiki/Chado_Phylogeny_Module/). The phylogeny module is designed for phylogenetic trees and taxonomies.

# Tables

## Table: organism

The organismal taxonomic classification. Note that phylogenies are represented using the phylogeny module, and taxonomies can be represented using the cvterm module or the phylogeny module.

<table>
<caption>organism Structure</caption>
<thead>
<tr>
<th>FK</th>
<th>Name</th>
<th>Type</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td></td>
<td>organism_id</td>
<td>serial</td>
<td><em>PRIMARY KEY</em></td>
</tr>
<tr>
<td></td>
<td>abbreviation</td>
<td>character varying(255)</td>
<td><em></em></td>
</tr>
<tr>
<td></td>
<td>genus</td>
<td>character varying(255)</td>
<td><em>UNIQUE#1 NOT NULL</em></td>
</tr>
<tr>
<td></td>
<td>species</td>
<td>character varying(255)</td>
<td><em>UNIQUE#1 NOT NULL</em><br />
<br />
A type of organism is always uniquely identified by genus and species. When mapping from the NCBI taxonomy names.dmp file, this column must be used where it is present, as the common_name column is not always unique (e.g. environmental samples). If a particular strain or subspecies is to be represented, this is appended onto the species name. Follows standard NCBI taxonomy pattern.</td>
</tr>
<tr>
<td></td>
<td>common_name</td>
<td>character varying(255)</td>
<td><em></em></td>
</tr>
<tr>
<td></td>
<td>comment</td>
<td>text</td>
<td><em></em></td>
</tr>
</tbody>
</table>

organism Structure

Tables referencing this one via Foreign Key Constraints:

- [biomaterial](/wiki/Chado_Tables/#table-biomaterial)

<!-- -->

- [feature](/wiki/Chado_Tables/#table-feature)

<!-- -->

- [library](/wiki/Chado_Tables/#table-library)

<!-- -->

- [organism_dbxref](/wiki/Chado_Tables/#table-organism_dbxref)

<!-- -->

- [organismprop](/wiki/Chado_Tables/#table-organismprop)

<!-- -->

- [phylonode_organism](/wiki/Chado_Tables/#table-phylonode_organism)

<!-- -->

- [stock](/wiki/Chado_Tables/#table-stock)

<!-- -->

- [wwwuser_organism](/wiki/Chado_Tables/#table-wwwuser_organism)

------------------------------------------------------------------------

## Table: organism_dbxref

| FK | Name | Type | Description |
|----|----|----|----|
|  | organism_dbxref_id | serial | *PRIMARY KEY* |
| [organism](/wiki/Chado_Tables/#table-organism) | organism_id | integer | *UNIQUE#1 NOT NULL* |
| [dbxref](/wiki/Chado_Tables/#table-dbxref) | dbxref_id | integer | *UNIQUE#1 NOT NULL* |

organism_dbxref Structure

------------------------------------------------------------------------

## Table: organismprop

Tag-value properties - follows standard chado model.

| FK | Name | Type | Description |
|----|----|----|----|
|  | organismprop_id | serial | *PRIMARY KEY* |
| [organism](/wiki/Chado_Tables/#table-organism) | organism_id | integer | *UNIQUE#1 NOT NULL* |
| [cvterm](/wiki/Chado_Tables/#table-cvterm) | type_id | integer | *UNIQUE#1 NOT NULL* |
|  | value | text |  |
|  | rank | integer | *UNIQUE#1 NOT NULL* |

organismprop Structure

------------------------------------------------------------------------
