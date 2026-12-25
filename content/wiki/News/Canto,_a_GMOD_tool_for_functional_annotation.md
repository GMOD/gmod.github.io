---
title: "News/Canto, a GMOD tool for functional annotation"
date: 2013-12-02
url: "/wiki/News/Canto,_a_GMOD_tool_for_functional_annotation/"
outputs: [html]
---

[<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/thumb/7/7e/CantoTextLogo.png/300px-CantoTextLogo.png" width="300" height="74" alt="CantoTextLogo.png" />](/wiki/Canto/)

We are pleased to announce that [Canto](/wiki/Canto/), the [PomBase](http://pombase.org) community curation tool, is now a GMOD component.

Canto is an online tool that supports functional gene annotation by community researchers as well as by professional curators. It provides a simple interface to gather genetic and molecular data from publications for inclusion in public biological databases.

Curation in Canto uses OBO ontologies, and the specific set of ontologies is configurable upon setup. The PomBase Canto instance currently uses GO, PSI-MOD and FYPO.

Genetic and physical interaction annotation is also supported. Canto captures all necessary information about each interaction for submission to BioGRID.

Canto currently supports annotation export in JSON format, either by individual paper or in bulk (see some [example data](https://github.com/pombase/pombase-chado/blob/master/data/canto_dump.json) from PomBase Chado loading tests).

The JSON data from Canto can be loaded into a relational database using the Chado schema (as at PomBase) or alternative schemas.

Basic gene association file (GAF) export is also supported for GO annotations.

More information about Canto:

- [GMOD wiki page on Canto](/wiki/Canto/) -- includes downloads and mailing list
