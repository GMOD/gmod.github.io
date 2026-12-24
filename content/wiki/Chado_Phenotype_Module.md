---
title: "Chado Phenotype Module"
date: 2008-02-06
---

# Introduction

Chris Mungall's 2006 [Chado for evolutionary science](https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/6/6b/02-chado-for-nescent-2006.pdf) presentation discusses the Phenotype module.

# Tables

## Table: feature_phenotype

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | feature_phenotype_id | serial | *PRIMARY KEY* |
| [feature](/wiki/Chado_Tables/#table-feature) | feature_id | integer | *UNIQUE#1 NOT NULL* |
| [phenotype](/wiki/Chado_Tables/#table-phenotype) | phenotype_id | integer | *UNIQUE#1 NOT NULL* |

feature_phenotype Structure

------------------------------------------------------------------------

## Table: phenotype

A phenotypic statement, or a single atomic phenotypic observation, is a controlled sentence describing observable effects of non-wild type function. E.g. Obs=eye, attribute=color, cvalue=red.

<table>
<caption>phenotype Structure</caption>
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
<td>phenotype_id</td>
<td>serial</td>
<td><em>PRIMARY KEY</em></td>
</tr>
<tr>
<td></td>
<td>uniquename</td>
<td>text</td>
<td><em>UNIQUE NOT NULL</em></td>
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
Evidence type</td>
</tr>
</tbody>
</table>

phenotype Structure

Tables referencing this one via Foreign Key Constraints:

- [feature_phenotype](/wiki/Chado_Tables/#table-feature_phenotype)

<!-- -->

- [phenotype_comparison](/wiki/Chado_Tables/#table-phenotype_comparison)

<!-- -->

- [phenotype_cvterm](/wiki/Chado_Tables/#table-phenotype_cvterm)

<!-- -->

- [phenstatement](/wiki/Chado_Tables/#table-phenstatement)

<!-- -->

- [wwwuser_phenotype](/wiki/Chado_Tables/#table-wwwuser_phenotype)

------------------------------------------------------------------------

## Table: phenotype_cvterm

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | phenotype_cvterm_id | serial | *PRIMARY KEY* |
| [phenotype](/wiki/Chado_Tables/#table-phenotype) | phenotype_id | integer | *UNIQUE#1 NOT NULL* |
| [cvterm](/wiki/Chado_Tables/#table-cvterm) | cvterm_id | integer | *UNIQUE#1 NOT NULL* |

phenotype_cvterm Structure

------------------------------------------------------------------------
