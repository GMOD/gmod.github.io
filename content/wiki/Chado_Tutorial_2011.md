---
title: "Chado Tutorial 2011"
date: 2013-08-27
---

This [Chado](/wiki/Chado/) tutorial was presented by Scott Cain as part of the [2011 GMOD Spring Training](/wiki/2011_GMOD_Spring_Training/).

Chado is the database schema of the GMOD project. This session introduces database concepts, and then provides an overview of Chado's design and architecture, and then goes into detail about how to use a Chado database.

# Theory

## Introduction

### Database Terminology

Or, *Six years of school in 15 minutes or less.*

- [A Brief Guide to Databases](/wiki/A_Brief_Guide_to_Databases/)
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

  - \- Chado started here, large diverse dataset and organization

- Chado

- 2011 Spring Training
