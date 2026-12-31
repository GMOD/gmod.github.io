---
title: "Chado Phenotype Module - Staging"
date: 2010-12-10
---

<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/6/6b/WorkInProgressTools.gif" width="48" height="48" alt="Under Construction" />

This page or section is under construction.

This page is a working area for updating the revised phenotype module that came out of the [GMOD Evo Hackathon](/wiki/GMOD_Evo_Hackathon/). Please edit the table and column descriptions below. These updates will be added to the PostgreSQL comments before the next Chado release.

# Introduction

Chris Mungall's 2006 [Chado for evolutionary science](https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/6/6b/02-chado-for-nescent-2006.pdf) presentation discusses the Phenotype module.

The phenotype tables are spread across the Phenotype and [Genetic](/wiki/Chado_Genetic_Module/) modules. Both modules originated at FlyBase. There were actually two versions of the Phenotype module that came out of FlyBase: An early one that included the [**`feature_phenotype`**](/wiki/Chado_Phenotype_Module/#table-feature_phenotype) table; and a later one that included several new phenotype tables in the Genetic module, but did not make use of the **`feature_phenotype`** at all. The later release does not tie phenotypes to a single feature, but rather to a [**`genotype`**](/wiki/Chado_Genetic_Module/#table-genotype), which is a collection of features.

## Phenotypes at FlyBase

To try and understand the existing phenotype module during the [GMOD Evo Hackathon](/wiki/GMOD_Evo_Hackathon/), participants spent some time exploring the phenotype tables at FlyBase. The notes from that exploration are on the [Chado Phenotype Module at FlyBase](/wiki/Chado_Phenotype_Module_at_FlyBase/) page.

# Tables

## Table: feature_phenotype

| FK | Name | Type | Description |
|----|----|----|----|
|  | feature_phenotype_id | serial | *PRIMARY KEY* |
| [feature](/wiki/Chado_Tables/#table-feature) | feature_id | integer | *UNIQUE#1 NOT NULL* |
| [phenotype](/wiki/Chado_Tables/#table-phenotype) | phenotype_id | integer | *UNIQUE#1 NOT NULL* |

public.feature_phenotype Structure

------------------------------------------------------------------------

## Table: phenotype

A phenotypic statement, or a single atomic phenotypic observation, is a controlled sentence describing observable effects of non-wild type function. E.g. Obs=eye, attribute=color, cvalue=red.

<table>
<caption>public.phenotype Structure</caption>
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
<td>phenotype_id</td>
<td>serial</td>
<td><em>PRIMARY KEY</em></td>
</tr>
<tr>
<td></td>
<td>uniquename</td>
<td>text</td>
<td><em></em></td>
</tr>
<tr>
<td><p><a href="/wiki/Chado_Tables/#table-cvterm">cvterm</a></p></td>
<td>observable_id</td>
<td>integer</td>
<td><em></em><br />
<br />
The entity: e.g. anatomy_part, biological_process.</td>
</tr>
<tr>
<td><p><a href="/wiki/Chado_Tables/#table-cvterm">cvterm</a></p></td>
<td>attr_id</td>
<td>integer</td>
<td><em></em><br />
<br />
Phenotypic attribute (quality, property, attribute, character) - drawn from PATO.</td>
</tr>
<tr>
<td></td>
<td>value</td>
<td>text</td>
<td><em></em><br />
<br />
Value of attribute - unconstrained free text. Used only if cvalue_id is not appropriate.</td>
</tr>
<tr>
<td><p><a href="/wiki/Chado_Tables/#table-cvterm">cvterm</a></p></td>
<td>units_id</td>
<td>integer</td>
<td><em></em><br />
<br />
Phenotype value units of measurement.</td>
</tr>
<tr>
<td><p><a href="/wiki/Chado_Tables/#table-cvterm">cvterm</a></p></td>
<td>cvalue_id</td>
<td>integer</td>
<td><em></em><br />
<br />
Phenotype attribute value (state).</td>
</tr>
<tr>
<td><p><a href="/wiki/Chado_Tables/#table-cvterm">cvterm</a></p></td>
<td>assay_id</td>
<td>integer</td>
<td><em></em><br />
<br />
Evidence type.</td>
</tr>
</tbody>
</table>

public.phenotype Structure

Tables referencing this one via Foreign Key Constraints:

- [feature_phenotype](/wiki/Chado_Tables/#table-feature_phenotype)

<!-- -->

- [nd_experiment_phenotype](/wiki/Chado_Tables/)

<!-- -->

- [phenotype_comparison](/wiki/Chado_Tables/#table-phenotype_comparison)

<!-- -->

- [phenotype_cvterm](/wiki/Chado_Tables/#table-phenotype_cvterm)

<!-- -->

- [phenotypeprop](/wiki/Chado_Tables/)

<!-- -->

- [phenstatement](/wiki/Chado_Tables/#table-phenstatement)

------------------------------------------------------------------------

## Table: phenotype_cvterm

Deprecated and superseded by phenotypeprop.

| FK | Name | Type | Description |
|----|----|----|----|
|  | phenotype_cvterm_id | serial | *PRIMARY KEY* |
| [phenotype](/wiki/Chado_Tables/#table-phenotype) | phenotype_id | integer | *UNIQUE#1 NOT NULL* |
| [cvterm](/wiki/Chado_Tables/#table-cvterm) | cvterm_id | integer | *UNIQUE#1 NOT NULL* |
|  | rank | integer | *UNIQUE#1 NOT NULL* |

public.phenotype_cvterm Structure

------------------------------------------------------------------------

## Table: phenotypeprop

A phenotype property should either have a value defined in phenotypeprop.value or in phenotypeprop.cvalue_id but not in both fields.

<table>
<caption>public.phenotypeprop Structure</caption>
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
<td>phenotypeprop_id</td>
<td>serial</td>
<td><em>PRIMARY KEY</em></td>
</tr>
<tr>
<td><p><a href="/wiki/Chado_Tables/#table-phenotype">phenotype</a></p></td>
<td>phenotype_id</td>
<td>integer</td>
<td><em>UNIQUE#1 NOT NULL</em></td>
</tr>
<tr>
<td><p><a href="/wiki/Chado_Tables/#table-cvterm">cvterm</a></p></td>
<td>type_id</td>
<td>integer</td>
<td><em>UNIQUE#1 NOT NULL</em></td>
</tr>
<tr>
<td></td>
<td>value</td>
<td>text</td>
<td><em></em><br />
<br />
Property value is free text.</td>
</tr>
<tr>
<td><p><a href="/wiki/Chado_Tables/#table-cvterm">cvterm</a></p></td>
<td>cvalue_id</td>
<td>integer</td>
<td><em></em><br />
<br />
Property value is a cvterm.</td>
</tr>
<tr>
<td></td>
<td>rank</td>
<td>integer</td>
<td><em>UNIQUE#1 NOT NULL</em></td>
</tr>
</tbody>
</table>

public.phenotypeprop Structure

------------------------------------------------------------------------
