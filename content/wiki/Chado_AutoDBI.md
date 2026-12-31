---
title: "Chado::AutoDBI"
date: 2013-08-15
---

## Description

Chado::AutoDBI is a middleware package based on Class::DBI and maps Perl objects directly to tables in the Chado schema. It provides a very easy Perl interface for access to the database. It is currently used as a bulk loader for the Chado database, and as the underlying Object-Relational Mapping (ORM) tool in [Modware](/wiki/Modware/). Chado::AutoDBI is automatically generated from the Chado database schema which makes it very easy to update when changes are made. This code autogeneration process was adapted from the [Turnkey](/wiki/Turnkey/) project which is a generic ORM/website code generation tool.

## Requirements

- Chado. See [Chado - Getting Started](/wiki/Chado/)
- [Class::DBI](http://search.cpan.org/perldoc?Class::DBI)

## Documentation

- [Chado::AutoDBI Presentation](/wiki/Chado_AutoDBI_Presentation/)
- [GMOD Middleware](/wiki/GMOD_Middleware/) - discusses different packages, contains section on Chado::AutoDBI

## Contact

[Scott Cain](mailto:cain.cshl@gmail.com) <cain.cshl@gmail.com>

## Downloads

Chado::AutoDBI is part of the Chado package. You can download the latest stable Chado at <http://sourceforge.net/project/showfiles.php?group_id=27707>, the name of the package is **gmod**.
