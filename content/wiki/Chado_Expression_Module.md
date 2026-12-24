---
title: "Chado Expression Module"
date: 2015-02-18
---

# Introduction

This module is for how curated expression data is stored in Chado. This module is totally dependent on the [sequence module](/wiki/Chado_Sequence_Module/). Objects in the [genetic module](/wiki/Chado_Genetic_Module/) cannot connect to expression data except by going *via* the sequence module. We assume that we'll **always** have a controlled vocabulary for expression data.

Here is an example of a simple case of the sort of data that [FlyBase](http://flybase.org) curates. The *dpp* transcript is expressed in embryonic stage 13-15 in the cephalic segment as reported in a [paper by Blackman *et al.* in 1991](http://flybase.bio.indiana.edu/reports/FBrf0053806.html). This would be implemented in the expression module by linking the *dpp* transcript feature to expression via [feature_expression](/wiki/Chado_Tables/#table-feature_expression) (we would add a *pub_id* column to [feature_expression](/wiki/Chado_Tables/#table-feature_expression) to link to the publication in the [pub table](/wiki/Chado_Tables/#table-pub)). We would then link the following cvterms to the expression using [expression_cvterm](#table-expression_cvterm):

- *embryonic stage 13* where the cvterm_type would be stage and the rank=0
- *embryonic stage 14* where the cvterm_type would be stage and the rank=1
- *embryonic stage 15* where the cvterm_type would be stage and the rank=1
- *cephalic segment* where the cvterm_type would be anatomy and the rank=0
- *in situ hybridization* where the cvterm_type would be assay and the rank=0

Note that we would change the *cvterm_type* column to *cvterm_type_id* and use a *cvterm_id* for a particular expression slot (i.e. stage, anatomy, assay, 'subcellular location' and that cvterms from different [OBO](http://www.obofoundry.org) ontologies can share the same *cvterm_type*.

### Mage and Expression

The [Mage module](/wiki/Chado_Mage_Module/) and the Expression module can be considered overlapping but complementary. The Mage module can store data taken directly from the experimental results whereas the Expression module is typically used to store summary data taken from the biological literature, or extracted from the microarray data stored in Mage. The Mage module handles details about experiments that the Expression module does not whereas the Expression module can be thought of a simpler set of tables designed to tie ontologies concerned with expression to sequence features.

# Tables

## Table: eimage

<table>
<caption>eimage Structure</caption>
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
<td>eimage_id</td>
<td>serial</td>
<td><em>PRIMARY KEY</em></td>
</tr>
<tr>
<td></td>
<td>eimage_data</td>
<td>text</td>
<td><em></em><br />
<br />
We expect images in eimage_data (e.g. JPEGs) to be uuencoded.</td>
</tr>
<tr>
<td></td>
<td>eimage_type</td>
<td>character varying(255)</td>
<td><em>NOT NULL</em><br />
<br />
Describes the type of data in eimage_data.</td>
</tr>
<tr>
<td></td>
<td>image_uri</td>
<td>character varying(255)</td>
<td><em></em></td>
</tr>
</tbody>
</table>

eimage Structure

Tables referencing this one via Foreign Key Constraints:

- [expression_image](/wiki/Chado_Tables/#table-expression_image)

------------------------------------------------------------------------

## Table: expression

The expression table is essentially a bridge table.

| F-Key | Name          | Type          | Description       |
|-------|---------------|---------------|-------------------|
|       | expression_id | serial        | *PRIMARY KEY*     |
|       | uniquename    | text          | *UNIQUE NOT NULL* |
|       | md5checksum   | character(32) |                   |
|       | description   | text          |                   |

expression Structure

Tables referencing this one via Foreign Key Constraints:

- [expression_cvterm](/wiki/Chado_Tables/#table-expression_cvterm)

<!-- -->

- [expression_image](/wiki/Chado_Tables/#table-expression_image)

<!-- -->

- [expression_pub](/wiki/Chado_Tables/#table-expression_pub)

<!-- -->

- [expressionprop](/wiki/Chado_Tables/)

<!-- -->

- [feature_expression](/wiki/Chado_Tables/#table-feature_expression)

<!-- -->

- [wwwuser_expression](/wiki/Chado_Tables/#table-wwwuser_expression)

------------------------------------------------------------------------

## Table: expression_cvterm

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | expression_cvterm_id | serial | *PRIMARY KEY* |
| [expression](/wiki/Chado_Tables/#table-expression) | expression_id | integer | *UNIQUE#1 NOT NULL* |
| [cvterm](/wiki/Chado_Tables/#table-cvterm) | cvterm_id | integer | *UNIQUE#1 NOT NULL* |
|  | rank | integer | *NOT NULL* |
| [cvterm](/wiki/Chado_Tables/#table-cvterm) | cvterm_type_id | integer | *UNIQUE#1 NOT NULL* |

expression_cvterm Structure

Tables referencing this one via Foreign Key Constraints:

- [expression_cvtermprop](/wiki/Chado_Tables/)

------------------------------------------------------------------------

## Table: expression_image

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | expression_image_id | serial | *PRIMARY KEY* |
| [expression](/wiki/Chado_Tables/#table-expression) | expression_id | integer | *UNIQUE#1 NOT NULL* |
| [eimage](/wiki/Chado_Tables/#table-eimage) | eimage_id | integer | *UNIQUE#1 NOT NULL* |

expression_image Structure

------------------------------------------------------------------------

## Table: expression_pub

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | expression_pub_id | serial | *PRIMARY KEY* |
| [expression](/wiki/Chado_Tables/#table-expression) | expression_id | integer | *UNIQUE#1 NOT NULL* |
| [pub](/wiki/Chado_Tables/#table-pub) | pub_id | integer | *UNIQUE#1 NOT NULL* |

expression_pub Structure

------------------------------------------------------------------------

## Table: feature_expression

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | feature_expression_id | serial | *PRIMARY KEY* |
| [expression](/wiki/Chado_Tables/#table-expression) | expression_id | integer | *UNIQUE#1 NOT NULL* |
| [feature](/wiki/Chado_Tables/#table-feature) | feature_id | integer | *UNIQUE#1 NOT NULL* |
| [pub](/wiki/Chado_Tables/#table-pub) | pub_id | integer | *UNIQUE#1 NOT NULL* |

feature_expression Structure

Tables referencing this one via Foreign Key Constraints:

- [feature_expressionprop](/wiki/Chado_Tables/)

------------------------------------------------------------------------
