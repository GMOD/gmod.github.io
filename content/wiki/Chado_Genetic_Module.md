---
title: "Chado Genetic Module"
date: 2016-04-20
---

# Introduction

See Dave Emmert's presentation [The new and improved chado genetics module](https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/5/5c/Emmert_040526.pdf) for explanations of parts of this module.

# Tables

## Table: environment

The environmental component of a phenotype description.

| F-Key | Name           | Type   | Description       |
|-------|----------------|--------|-------------------|
|       | environment_id | serial | *PRIMARY KEY*     |
|       | uniquename     | text   | *UNIQUE NOT NULL* |
|       | description    | text   |                   |

environment Structure

Tables referencing this one via Foreign Key Constraints:

- [environment_cvterm](/wiki/Chado_Tables/#table-environment_cvterm)

<!-- -->

- [phendesc](/wiki/Chado_Tables/#table-phendesc)

<!-- -->

- [phenotype_comparison](/wiki/Chado_Tables/#table-phenotype_comparison)

<!-- -->

- [phenstatement](/wiki/Chado_Tables/#table-phenstatement)

------------------------------------------------------------------------

## Table: environment_cvterm

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | environment_cvterm_id | serial | *PRIMARY KEY* |
| [environment](/wiki/Chado_Tables/#table-environment) | environment_id | integer | *UNIQUE#1 NOT NULL* |
| [cvterm](/wiki/Chado_Tables/#table-cvterm) | cvterm_id | integer | *UNIQUE#1 NOT NULL* |

environment_cvterm Structure

------------------------------------------------------------------------

## Table: feature_genotype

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
<td><p><a href="/wiki/Chado_Tables/#table-genotype">genotype</a></p></td>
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

------------------------------------------------------------------------

## Table: genotype

OPEN QUESTION: for multicopy transgenes, should we include a 'n_copies' column as well?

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

- [feature_genotype](/wiki/Chado_Tables/#table-feature_genotype)

<!-- -->

- [phendesc](/wiki/Chado_Tables/#table-phendesc)

<!-- -->

- [phenotype_comparison](/wiki/Chado_Tables/#table-phenotype_comparison)

<!-- -->

- [phenstatement](/wiki/Chado_Tables/#table-phenstatement)

<!-- -->

- [stock_genotype](/wiki/Chado_Tables/#table-stock_genotype)

<!-- -->

- [wwwuser_genotype](/wiki/Chado_Tables/#table-wwwuser_genotype)

------------------------------------------------------------------------

## Table: phendesc

A summary of a \_set\_ of phenotypic statements for any one gcontext made in any one publication.

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | phendesc_id | serial | *PRIMARY KEY* |
| [genotype](/wiki/Chado_Tables/#table-genotype) | genotype_id | integer | *UNIQUE#1 NOT NULL* |
| [environment](/wiki/Chado_Tables/#table-environment) | environment_id | integer | *UNIQUE#1 NOT NULL* |
|  | description | text | *NOT NULL* |
| [cvterm](/wiki/Chado_Tables/#table-cvterm) | type_id | integer | *UNIQUE#1 NOT NULL* |
| [pub](/wiki/Chado_Tables/#table-pub) | pub_id | integer | *UNIQUE#1 NOT NULL* |

phendesc Structure

------------------------------------------------------------------------

## Table: phenotype_comparison

Comparison of phenotypes e.g., genotype1/environment1/phenotype1 "non-suppressible" with respect to genotype2/environment2/phenotype2.

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | phenotype_comparison_id | serial | *PRIMARY KEY* |
| [genotype](/wiki/Chado_Tables/#table-genotype) | genotype1_id | integer | *UNIQUE#1 NOT NULL* |
| [environment](/wiki/Chado_Tables/#table-environment) | environment1_id | integer | *UNIQUE#1 NOT NULL* |
| [genotype](/wiki/Chado_Tables/#table-genotype) | genotype2_id | integer | *UNIQUE#1 NOT NULL* |
| [environment](/wiki/Chado_Tables/#table-environment) | environment2_id | integer | *UNIQUE#1 NOT NULL* |
| [phenotype](/wiki/Chado_Tables/#table-phenotype) | phenotype1_id | integer | *UNIQUE#1 NOT NULL* |
| [phenotype](/wiki/Chado_Tables/#table-phenotype) | phenotype2_id | integer |  |
| [cvterm](/wiki/Chado_Tables/#table-cvterm) | type_id | integer | *UNIQUE#1 NOT NULL* |
| [pub](/wiki/Chado_Tables/#table-pub) | pub_id | integer | *UNIQUE#1 NOT NULL* |

phenotype_comparison Structure

------------------------------------------------------------------------

## Table: phenstatement

Phenotypes are things like "larval lethal". Phenstatements are things like "dpp-1 is recessive larval lethal". So essentially phenstatement is a linking table expressing the relationship between genotype, environment, and phenotype.

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | phenstatement_id | serial | *PRIMARY KEY* |
| [genotype](/wiki/Chado_Tables/#table-genotype) | genotype_id | integer | *UNIQUE#1 NOT NULL* |
| [environment](/wiki/Chado_Tables/#table-environment) | environment_id | integer | *UNIQUE#1 NOT NULL* |
| [phenotype](/wiki/Chado_Tables/#table-phenotype) | phenotype_id | integer | *UNIQUE#1 NOT NULL* |
| [cvterm](/wiki/Chado_Tables/#table-cvterm) | type_id | integer | *UNIQUE#1 NOT NULL* |
| [pub](/wiki/Chado_Tables/#table-pub) | pub_id | integer | *UNIQUE#1 NOT NULL* |

phenstatement Structure

------------------------------------------------------------------------
