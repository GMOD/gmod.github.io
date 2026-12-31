---
title: "Chado Group Module"
date: 2014-09-23
---

This module will facilitate comparative methods and analyses in Chado. It mainly consists of the *grp* (group) table and supporting tables.

## Discussion

### Use cases

- Protein families
- Candidate genes (QTL)
- Coexpression analysis
- Ortholog groups
- Organisms used in a study
- Stocks used in a study
- Metabolic pathways
- Functional sets
- Gene sets (a la [MSigDB](http://www.broadinstitute.org/gsea/msigdb/index.jsp))
- Collections of genes/organisms (a la Entrez)

### Potential issues

You could potentially link an organism and a feature (and anything else with a grpmember linker table) to the same grpmember_id.

Current schema is incompatible with chado-xml.

Should grpmember have a type_id column?

## Integration with Chado

<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/thumb/c/c9/ChadoComparativeModule.png/1200px-ChadoComparativeModule.png" width="1200" height="670" alt="ChadoComparativeModule.png" />

Tables in blue would be part of the Comparative module proper, while tables in red would be part of submodules.

Not shown: grp_cvterm, analysisgrpmember

## SQL Implementation

[Source Code](https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/4/48/ChadoGroupModule.sql)

[GitHub](https://github.com/autochthe/Chado-group-module.git)

## Resources

Mailing list [discussion](http://generic-model-organism-system-database.450254.n5.nabble.com/Chado-Group-Module-td5712158.html)

Original [discussion](http://generic-model-organism-system-database.450254.n5.nabble.com/Chado-Comparative-Module-tp5712078.html)

[Video](http://youtu.be/Soam8O3g1jg) of original talk
