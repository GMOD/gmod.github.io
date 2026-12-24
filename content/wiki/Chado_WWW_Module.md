---
title: "Chado WWW Module"
date: 2015-02-18
---

# Introduction

# Tables

## Table: wwwuser

Keep track of WWW users. This may also be useful in an audit module at some point.

| F-Key | Name       | Type                   | Description       |
|-------|------------|------------------------|-------------------|
|       | wwwuser_id | serial                 | *PRIMARY KEY*     |
|       | username   | character varying(32)  | *UNIQUE NOT NULL* |
|       | password   | character varying(32)  | *NOT NULL*        |
|       | email      | character varying(128) | *NOT NULL*        |
|       | profile    | text                   |                   |

wwwuser Structure

Tables referencing this one via Foreign Key Constraints:

- [wwwuser_cvterm](/wiki/Chado_Tables/#table-wwwuser_cvterm)

<!-- -->

- [wwwuser_expression](/wiki/Chado_Tables/#table-wwwuser_expression)

<!-- -->

- [wwwuser_feature](/wiki/Chado_Tables/#table-wwwuser_feature)

<!-- -->

- [wwwuser_genotype](/wiki/Chado_Tables/#table-wwwuser_genotype)

<!-- -->

- [wwwuser_organism](/wiki/Chado_Tables/#table-wwwuser_organism)

<!-- -->

- [wwwuser_phenotype](/wiki/Chado_Tables/#table-wwwuser_phenotype)

<!-- -->

- [wwwuser_project](/wiki/Chado_Tables/#table-wwwuser_project)

<!-- -->

- [wwwuser_pub](/wiki/Chado_Tables/#table-wwwuser_pub)

<!-- -->

- [wwwuserrelationship](/wiki/Chado_Tables/#table-wwwuserrelationship)

------------------------------------------------------------------------

## Table: wwwuser_cvterm

Track wwwuser interest in cvterms.

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | wwwuser_cvterm_id | serial | *PRIMARY KEY* |
| [wwwuser](/wiki/Chado_Tables/#table-wwwuser) | wwwuser_id | integer | *UNIQUE#1 NOT NULL* |
| [cvterm](/wiki/Chado_Tables/#table-cvterm) | cvterm_id | integer | *UNIQUE#1 NOT NULL* |
|  | world_read | smallint | *NOT NULL DEFAULT 1* |

wwwuser_cvterm Structure

------------------------------------------------------------------------

## Table: wwwuser_expression

Track wwwuser interest in expressions.

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | wwwuser_expression_id | serial | *PRIMARY KEY* |
| [wwwuser](/wiki/Chado_Tables/#table-wwwuser) | wwwuser_id | integer | *UNIQUE#1 NOT NULL* |
| [expression](/wiki/Chado_Tables/#table-expression) | expression_id | integer | *UNIQUE#1 NOT NULL* |
|  | world_read | smallint | *NOT NULL DEFAULT 1* |

wwwuser_expression Structure

------------------------------------------------------------------------

## Table: wwwuser_feature

Track wwwuser interest in features.

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | wwwuser_feature_id | serial | *PRIMARY KEY* |
| [wwwuser](/wiki/Chado_Tables/#table-wwwuser) | wwwuser_id | integer | *UNIQUE#1 NOT NULL* |
| [feature](/wiki/Chado_Tables/#table-feature) | feature_id | integer | *UNIQUE#1 NOT NULL* |
|  | world_read | smallint | *NOT NULL DEFAULT 1* |

wwwuser_feature Structure

------------------------------------------------------------------------

## Table: wwwuser_genotype

Track wwwuser interest in genotypes.

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | wwwuser_genotype_id | serial | *PRIMARY KEY* |
| [wwwuser](/wiki/Chado_Tables/#table-wwwuser) | wwwuser_id | integer | *UNIQUE#1 NOT NULL* |
| [genotype](/wiki/Chado_Tables/#table-genotype) | genotype_id | integer | *UNIQUE#1 NOT NULL* |
|  | world_read | smallint | *NOT NULL DEFAULT 1* |

wwwuser_genotype Structure

------------------------------------------------------------------------

## Table: wwwuser_organism

Track wwwuser interest in organisms.

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | wwwuser_organism_id | serial | *PRIMARY KEY* |
| [wwwuser](/wiki/Chado_Tables/#table-wwwuser) | wwwuser_id | integer | *UNIQUE#1 NOT NULL* |
| [organism](/wiki/Chado_Tables/#table-organism) | organism_id | integer | *UNIQUE#1 NOT NULL* |
|  | world_read | smallint | *NOT NULL DEFAULT 1* |

wwwuser_organism Structure

------------------------------------------------------------------------

## Table: wwwuser_phenotype

Track wwwuser interest in phenotypes.

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | wwwuser_phenotype_id | serial | *PRIMARY KEY* |
| [wwwuser](/wiki/Chado_Tables/#table-wwwuser) | wwwuser_id | integer | *UNIQUE#1 NOT NULL* |
| [phenotype](/wiki/Chado_Tables/#table-phenotype) | phenotype_id | integer | *UNIQUE#1 NOT NULL* |
|  | world_read | smallint | *NOT NULL DEFAULT 1* |

wwwuser_phenotype Structure

------------------------------------------------------------------------

## Table: wwwuser_project

Link wwwuser accounts to projects

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | wwwuser_project_id | serial | *PRIMARY KEY* |
| [wwwuser](/wiki/Chado_Tables/#table-wwwuser) | wwwuser_id | integer | *UNIQUE#1 NOT NULL* |
| [project](/wiki/Chado_Tables/#table-project) | project_id | integer | *UNIQUE#1 NOT NULL* |
|  | world_read | smallint | *NOT NULL DEFAULT 1* |

wwwuser_project Structure

------------------------------------------------------------------------

## Table: wwwuser_pub

Track wwwuser interest in publications.

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | wwwuser_pub_id | serial | *PRIMARY KEY* |
| [wwwuser](/wiki/Chado_Tables/#table-wwwuser) | wwwuser_id | integer | *UNIQUE#1 NOT NULL* |
| [pub](/wiki/Chado_Tables/#table-pub) | pub_id | integer | *UNIQUE#1 NOT NULL* |
|  | world_read | smallint | *NOT NULL DEFAULT 1* |

wwwuser_pub Structure

------------------------------------------------------------------------

## Table: wwwuserrelationship

Track wwwuser interest in other wwwusers.

| F-Key | Name | Type | Description |
|----|----|----|----|
|  | wwwuserrelationship_id | serial | *PRIMARY KEY* |
| [wwwuser](/wiki/Chado_Tables/#table-wwwuser) | objwwwuser_id | integer | *UNIQUE#1 NOT NULL* |
| [wwwuser](/wiki/Chado_Tables/#table-wwwuser) | subjwwwuser_id | integer | *UNIQUE#1 NOT NULL* |
|  | world_read | smallint | *NOT NULL DEFAULT 1* |

wwwuserrelationship Structure
