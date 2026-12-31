---
title: "Tripal"
date: 2016-06-29
aliases:
  - "/wiki/Tripal.1"
  - "/wiki/Tripal_Tutorial_v2.0"
  - "/wiki/Tripal/tool_data"
---

<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/0/06/TripalLogo.png" width="400" height="120" alt="Tripal logo" />

**Status when last edited:** Mature release; Development: active; Support: active

**Licence:** GPLv2

Tripal is a web front end for [Chado](/wiki/Chado/) databases, based on the [Drupal](http://www.drupal.org) content management system. Tripal leverages many of the features of Drupal--ability to search and edit content, detail pages for different types of content, customizable page layouts, and so on--to provide users with an intuitive, flexible interface to a database.

Features and advantages of Tripal:

- Allows rapid development of an online genomic database.
- Site administrators can add non-biological content to their sites and allow editing of content by non-technical users.
- Integrates directly with GMOD [Chado](/wiki/Chado/).
- Provides visualizations for Chado "modules" such as [features](/wiki/Chado_Sequence_Module/), [analyses](/wiki/Chado_Companalysis_Module/), [libraries](/wiki/Chado_Library_Module/), [stocks](/wiki/Chado_Stock_Module/), [and others](/wiki/Chado_Modules/).
- Provides an interface for easy editing/updating of data in Chado.
- Provides full text and categorical search capabilities for Chado content.
- Can integrate GMOD tools such as [CMap](/wiki/CMap/) and [GBrowse](/wiki/GBrowse/).
- Integrates with powerful Drupal features like [Drupal views](http://drupal.org/project/views) and [panels](http://drupal.org/project/panels)
- Provides fully customizable PHP-based templates to allow users to change the look and feel of their installation
- Web-based management of Chado (i.e. installation of Chado v1.11 and loading of ontologies)
- Loaders for GFF3 and FASTA format files.
- Provides an API to allow for creation of custom extensions by anyone.

What is tripal capable of? Checkout out the [Demo](http://tripal.gmod.oicr.on.ca/1.1/) instance

Home page: <http://tripal.info/>

## Downloads

- Download: <http://tripal.info/download>

## Getting started

Full documentation on installing, configuring, and using Tripal is available from the [Tripal website](http://tripal.info/documentation).

## Documentation

### For Developers

Tripal provides an API to help developers who wish to create new Tripal extension modules. The API provides common functions for interacting with Chado, Tripal, and for constructing or editing custom templates for a custom look-and-feel. For more information, see the following links:
